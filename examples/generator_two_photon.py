"""Two-photon fluorescence and second harmonic, deep in tissue.

One infrared laser, two signals. A dye absorbs two photons at once and fluoresces; collagen
joins two photons into one of exactly half the wavelength. The excitation says `photons=2`.
The two channels differ after the sample: fluorescence is collected back through the
objective, the second harmonic mostly goes on, into a condenser and its own detector.
Neither light goes back through the scanner.

Run:  python generator_two_photon.py [--dry-run]
"""

from __future__ import annotations

import numpy as np
import xarray as xr
from light_paths import (
    EMISSION,
    EXCITATION,
    MICROMETER,
    Study,
    bandpass,
    check,
    connected,
    counted,
    filaments,
    objective,
    passes,
    stage,
)
from scipy.ndimage import gaussian_filter

from mikro.api.schema import (
    BlockOrder,
    ColorMap,
    DetectorInput,
    FilterInput,
    HoldInput,
    LaserInput,
    LaserSettingsInput,
    LensInput,
    LensNominalInput,
    LightEdgeInput,
    LoopInput,
    ReadInput,
    RecordedWithInput,
    ScannerInput,
    SliceInput,
    SourceNominalInput,
)

RNG = np.random.default_rng(16)
SHAPE = (24, 128, 160)
VOXEL_UM = (5.0, 0.5, 0.5)
SCATTERING_UM = 150.0  # how deep the laser gets before 1/e of it is left


def tissue() -> tuple[np.ndarray, np.ndarray]:
    """Cell bodies, and collagen fibres."""
    cells = np.zeros(SHAPE)
    for _ in range(220):
        cells[tuple(RNG.integers(0, SHAPE))] = 1
    fibres = np.stack([filaments(SHAPE[1:], 5, RNG) for _ in range(SHAPE[0])])
    return gaussian_filter(cells, (0.8, 5, 5)), gaussian_filter(fibres, (0.5, 1, 1))


MICROSCOPE = RecordedWithInput(
    elements=[
        LaserInput(
            id="laser",
            nominal=SourceNominalInput(
                tunable=("680 nm", "1300 nm"), pulse_width="120 fs"
            ),
        ),
        ScannerInput(id="scanner"),
        objective(20, 1.0, "water"),
        *stage(),
        bandpass("500 nm", "550 nm"),
        DetectorInput(id="pmt"),
        LensInput(id="condenser", nominal=LensNominalInput(numerical_aperture=0.9)),
        FilterInput(id="forward-filter", nominal=passes("450 nm", "470 nm")),
        DetectorInput(id="forward-pmt"),
    ],
    edges=[
        ("laser", "scanner", "objective", EXCITATION),
        LightEdgeInput(
            source="objective", target="sample", roles=EXCITATION, photons=2
        ),
        ("sample", "objective", "filter", "pmt", EMISSION),
        ("sample", "condenser", "forward-filter", "forward-pmt", EMISSION),
    ],
)
# One scan, and both detectors listen: the dye's light comes back, the harmonic goes on.
RECORDING = HoldInput(
    settings=[
        LaserSettingsInput(
            part="laser", wavelength="920 nm", power="30 mW", repetition_rate="80 MHz"
        )
    ],
    do=[
        LoopInput(
            over=[SliceInput(axis="z"), SliceInput(axis="y"), SliceInput(axis="x")],
            how=BlockOrder.TOGETHER,
            do=[
                ReadInput(part="pmt", into=[SliceInput(axis="c", start=0, stop=1)]),
                ReadInput(
                    part="forward-pmt", into=[SliceInput(axis="c", start=1, stop=2)]
                ),
            ],
        )
    ],
)


if __name__ == "__main__":
    depth = np.arange(SHAPE[0]) * VOXEL_UM[0]
    # Two photons at once: the signal falls with the square of the light.
    reaches = np.exp(-2 * depth / SCATTERING_UM)[:, None, None]
    there = np.stack([t / t.max() for t in tissue()])
    expected = there * reaches
    recorded = xr.DataArray(counted(2 + 800 * expected, RNG), dims=("c", "z", "y", "x"))
    seen = (recorded.values[1].mean(axis=(1, 2)) - 2) / there[1].mean(axis=(1, 2))
    slope = np.polyfit(depth, np.log(seen), 1)[0]
    check(
        abs(-2 / slope - SCATTERING_UM) < 0.25 * SCATTERING_UM,
        f"the decay gives back a scattering length of {-2 / slope:.0f} um",
    )

    with connected() as mikro:
        study = Study(mikro, "Two-photon · synthetic", dict.fromkeys("zyx", MICROMETER))
        dataset = study.acquired(
            recorded,
            MICROSCOPE,
            RECORDING,
            scale=dict(zip("zyx", VOXEL_UM, strict=True)),
            labels=("dye", "second harmonic"),
        )
        study.show(dataset, recorded, ColorMap.GREEN, projected=True, c=0)
        study.show(dataset, recorded, ColorMap.MAGENTA, projected=True, c=1)

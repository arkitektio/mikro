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
from kanne.scalars import Duration, Frequency, Length, Power
from light_paths import (
    EMISSION,
    EXCITATION,
    MICROMETER,
    Study,
    bandpass,
    beam,
    check,
    connected,
    counted,
    filaments,
    light_path,
    objective,
    stage,
)
from rath.scalars import ID
from scipy.ndimage import gaussian_filter

from mikro.api.schema import (
    ColorMap,
    LensNominalInput,
    LightPathElementInput,
    LightPathInput,
    PathDetectorInput,
    PathLaserInput,
    PathLensInput,
    PathScannerInput,
    SourceConfigInput,
    SourceNominalInput,
    SpectrumInput,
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


def path(harmonic: bool) -> LightPathInput:
    """How the light went for the dye, or for the second harmonic."""
    elements: list[LightPathElementInput] = [
        PathLaserInput(
            id=ID("laser"),
            nominal=SourceNominalInput(
                tunable=SpectrumInput(min=Length("680 nm"), max=Length("1300 nm"))
            ),
            config=SourceConfigInput(
                wavelength=Length("920 nm"),
                power=Power("30 mW"),
                repetition_rate=Frequency("80 MHz"),
                pulse_width=Duration("120 fs"),
            ),
        ),
        PathScannerInput(id=ID("scanner")),
        objective(20, 1.0, "water"),
        stage(),
    ]
    excitation = beam(["laser", "scanner", "objective", "stage"], EXCITATION, photons=2)
    if harmonic:
        elements += [
            PathLensInput(
                id=ID("condenser"), nominal=LensNominalInput(numerical_aperture=0.9)
            ),
            bandpass("450 nm", "470 nm"),
            PathDetectorInput(id=ID("pmt-forward")),
        ]
        after = ["stage", "condenser", "filter", "pmt-forward"]
    else:
        elements += [bandpass("500 nm", "550 nm"), PathDetectorInput(id=ID("pmt"))]
        after = ["stage", "objective", "filter", "pmt"]
    return light_path(elements, excitation, beam(after, EMISSION))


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
            [path(harmonic=False), path(harmonic=True)],
            scale=dict(zip("zyx", VOXEL_UM, strict=True)),
            labels=("dye", "second harmonic"),
        )
        study.show(dataset, recorded, ColorMap.GREEN, projected=True, c=0)
        study.show(dataset, recorded, ColorMap.MAGENTA, projected=True, c=1)

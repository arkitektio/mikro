"""Brillouin: how stiff a cell is, from the colour its own sound waves add to the light.

Light scattered back by thermal sound waves is shifted by a few GHz, and the shift grows with
the speed of sound. No filter resolves that; an etalon (a VIPA) spreads it over a camera. It
is a DISPERSER with the `freeSpectralRange` after which its orders overlap, and the light it
disperses has the role SCATTER. The image keeps a spectrum per pixel, in GHz.

Run:  python generator_brillouin.py [--dry-run]
"""

from __future__ import annotations

import numpy as np
import xarray as xr
from light_paths import (
    ILLUMINATION,
    MICROMETER,
    SCATTER,
    Study,
    check,
    connected,
    counted,
    laser,
    objective,
    stage,
)

from mikro import Unit
from mikro.api.schema import (
    AxisType,
    BeamSplitterInput,
    CameraInput,
    ClaimInput,
    ClaimKind,
    ColorMap,
    DisperserInput,
    DisperserNominalInput,
    HoldInput,
    LoopInput,
    PinholeInput,
    PinholeSettingsInput,
    ReadInput,
    RecordedWithInput,
    ScannerInput,
    SliceInput,
    SplitterNominalInput,
    ValueRelation,
)

RNG = np.random.default_rng(21)
SHAPE = (64, 88)
PIXEL_UM = 0.5
FIRST, STEP, COUNT = 4.0, 0.1, 45  # GHz
SHIFTS = FIRST + STEP * np.arange(COUNT)
WAVELENGTH_UM = 0.66
LINE_GHZ = 0.7


def shift_ghz(index: np.ndarray, sound: np.ndarray) -> np.ndarray:
    """The shift of light sent straight back; `sound` in m/s."""
    return 2 * index * sound / (WAVELENGTH_UM * 1e-6) * 1e-9


def cell() -> np.ndarray:
    """The true shift: medium, a cell, and its denser nucleus."""
    y, x = np.mgrid[: SHAPE[0], : SHAPE[1]]
    body = np.exp(-((((y - 32) / 24) ** 2 + ((x - 44) / 32) ** 2) ** 4))
    nucleus = np.exp(-((((y - 30) / 10) ** 2 + ((x - 48) / 11) ** 2) ** 4))
    return shift_ghz(
        1.337 + 0.025 * body + 0.01 * nucleus, 1500 + 50 * body + 40 * nucleus
    )


def fitted(spectra: np.ndarray) -> np.ndarray:
    """The line's centre per pixel, from its three brightest samples."""
    top = spectra.argmax(axis=0).clip(2, COUNT - 3)
    near = np.stack(
        [np.take_along_axis(spectra, top[None] + d, 0)[0] for d in range(-2, 3)]
    ).astype(float)
    # A Lorentzian's inverse is a parabola: a least-squares one through five samples.
    slope, bend, _ = np.moveaxis(
        np.tensordot(
            np.linalg.pinv(np.vander(np.arange(-2, 3), 3))[[1, 0, 2]], 1 / near, axes=1
        ),
        0,
        0,
    )
    return FIRST + STEP * (top - slope / (2 * bend))


MICROSCOPE = RecordedWithInput(
    elements=[
        laser("660 nm"),
        BeamSplitterInput(id="splitter", nominal=SplitterNominalInput(reflects=0.5)),
        ScannerInput(id="scanner"),
        objective(40, 0.95),
        *stage(),
        PinholeInput(id="pinhole"),
        DisperserInput(
            id="vipa",
            nominal=DisperserNominalInput(free_spectral_range="30 GHz"),
        ),
        CameraInput(id="spectrometer-camera"),
    ],
    edges=[
        ("laser", "splitter", "scanner", "objective", "sample", ILLUMINATION),
        (
            "sample",
            "objective",
            "scanner",
            "splitter",
            "pinhole",
            "vipa",
            "spectrometer-camera",
            SCATTER,
        ),
    ],
)
# A whole spectrum per position. The angle decides which vibrations are seen.
RECORDING = HoldInput(
    settings=[PinholeSettingsInput(part="pinhole", diameter="50 um")],
    stated=[ClaimInput(kind=ClaimKind.INCIDENCE_ANGLE, value="0 deg")],
    do=[
        LoopInput(
            over=[SliceInput(axis="y"), SliceInput(axis="x")],
            do=[ReadInput(part="spectrometer-camera", gives=["shift"])],
        )
    ],
)


if __name__ == "__main__":
    truth = cell()
    line = 1 / (1 + ((SHIFTS[:, None, None] - truth) / (LINE_GHZ / 2)) ** 2)
    recorded = xr.DataArray(counted(5 + 20000 * line, RNG), dims=("shift", "y", "x"))
    measured = fitted(recorded.values)
    error = float(np.std(measured - truth)) * 1000
    check(error < 20, f"the shift is right to {error:.0f} MHz")
    stiffness = xr.DataArray(measured.astype(np.float32), dims=("y", "x"))

    with connected() as mikro:
        study = Study(
            mikro,
            "Brillouin · synthetic",
            {"shift": Unit("gigahertz"), "y": MICROMETER, "x": MICROMETER},
            {"shift": AxisType.SPECTRUM},
        )
        spectra = study.acquired(
            recorded,
            MICROSCOPE,
            RECORDING,
            scale={"shift": STEP, "y": PIXEL_UM, "x": PIXEL_UM},
            shift=FIRST,
        )
        shift = study.computed(
            "brillouin-shift",
            stiffness,
            spectra.lens().derive_projection(
                ["y", "x"], value_relation=ValueRelation.MEASURED
            ),
        )
        study.show(shift, stiffness, ColorMap.VIRIDIS)
        study.show(spectra, recorded, shift=22)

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
from kanne.scalars import Angle, Frequency, Length
from light_paths import (
    ILLUMINATION,
    MICROMETER,
    SCATTER,
    Study,
    beam,
    check,
    connected,
    counted,
    laser,
    light_path,
    objective,
    stage,
)
from rath.scalars import ID

from mikro import Unit
from mikro.api.schema import (
    ApertureConfigInput,
    AxisType,
    ColorMap,
    DisperserNominalInput,
    PathBeamSplitterInput,
    PathCameraInput,
    PathDisperserInput,
    PathPinholeInput,
    PathScannerInput,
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


PATH = light_path(
    [
        laser("660 nm"),
        PathBeamSplitterInput(
            id=ID("splitter"), nominal=SplitterNominalInput(reflects=0.5)
        ),
        PathScannerInput(id=ID("scanner")),
        objective(40, 0.95),
        stage(),
        PathPinholeInput(
            id=ID("pinhole"), config=ApertureConfigInput(diameter=Length("50 um"))
        ),
        PathDisperserInput(
            id=ID("vipa"),
            nominal=DisperserNominalInput(free_spectral_range=Frequency("30 GHz")),
        ),
        PathCameraInput(id=ID("spectrometer-camera")),
    ],
    beam(
        ["laser", "splitter", "scanner", "objective", "stage"],
        ILLUMINATION,
        incidence=Angle("0 deg"),
    ),
    beam(
        [
            "stage",
            "objective",
            "scanner",
            "splitter",
            "pinhole",
            "vipa",
            "spectrometer-camera",
        ],
        SCATTER,
    ),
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
            PATH,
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

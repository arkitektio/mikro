"""STED beside confocal: a second beam switches the edge of the spot off again.

The depletion beam goes through a vortex plate, which gives it a dark centre. Only
fluorophores in that centre still emit, so the spot gets smaller than diffraction allows.
In the light path that is a second laser with the role DEPLETION, a PHASE_PLATE with a
`vortexCharge`, and a detector that starts counting once the depletion pulse is over.

Run:  python generator_sted.py [--dry-run]
"""

from __future__ import annotations

import numpy as np
import xarray as xr
from light_paths import (
    DEPLETION,
    EMISSION,
    EXCITATION,
    Study,
    bandpass,
    check,
    connected,
    counted,
    filaments,
    laser,
    objective,
    stage,
)
from scipy.signal import fftconvolve

from mikro.api.schema import (
    ApertureConfigInput,
    ColorMap,
    DetectorConfigInput,
    DetectorGateInput,
    LightPathElementInput,
    LightPathInput,
    PathDetectorInput,
    PathPhasePlateInput,
    PathPinholeInput,
    PathScannerInput,
    PhasePlateNominalInput,
    ScannerConfigInput,
    SourceConfigInput,
)
from mikro.scalars import Beam

RNG = np.random.default_rng(14)
SHAPE = (240, 300)
PIXEL_NM = 15.0
NA = 1.4
SATURATION = 60.0  # the depletion's peak, in units that switch half of the dye off


def spot(depleted: bool) -> np.ndarray:
    """Where the dye still emits around the beam, on the image's pixels."""
    y, x = np.mgrid[-40:41, -40:41] * PIXEL_NM
    r = np.hypot(y, x)
    lit = np.exp(-4 * np.log(2) * (r / (0.51 * 640 / NA)) ** 2)
    if not depleted:
        return lit
    width = 0.51 * 775 / NA
    doughnut = (r / width) ** 2 * np.exp(1 - (r / width) ** 2)
    return lit * np.exp(-np.log(2) * SATURATION * doughnut)


def width_nm(profile: np.ndarray) -> float:
    """Full width at half maximum of a spot, through its middle."""
    line = profile[profile.shape[0] // 2]
    fine = np.interp(np.arange(0, len(line), 0.01), np.arange(len(line)), line)
    return float((fine > line.max() / 2).sum() * 0.01 * PIXEL_NM)


def path(depleted: bool) -> LightPathInput:
    """Confocal, or the same with the depletion beam on."""
    elements: list[LightPathElementInput] = [
        laser(
            "640 nm",
            "excitation-laser",
            config=SourceConfigInput(
                power="5 uW",
                repetition_rate="40 MHz",
                pulse_width="100 ps",
            ),
        ),
        PathScannerInput(id="scanner", config=ScannerConfigInput(dwell_time="10 us")),
        objective(100, NA, immersion="oil"),
        stage(),
        PathPinholeInput(id="pinhole", config=ApertureConfigInput(diameter="50 um")),
        bandpass("650 nm", "720 nm"),
        PathDetectorInput(
            id="apd",
            config=DetectorConfigInput(
                gate=DetectorGateInput(delay="750 ps", width="8 ns")
            )
            if depleted
            else None,
        ),
    ]
    edges: list[Beam] = [
        ("excitation-laser", "scanner", EXCITATION),
        (
            "scanner",
            "objective",
            "stage",
            *((EXCITATION, DEPLETION) if depleted else (EXCITATION,)),
        ),
        ("stage", "objective", "scanner", "pinhole", "filter", "apd", EMISSION),
    ]
    if depleted:
        elements += [
            laser(
                "775 nm",
                "depletion-laser",
                config=SourceConfigInput(
                    power="150 mW",
                    repetition_rate="40 MHz",
                    pulse_width="600 ps",
                    pulse_delay="150 ps",
                ),
            ),
            PathPhasePlateInput(
                id="vortex", nominal=PhasePlateNominalInput(vortex_charge=1)
            ),
        ]
        edges.append(("depletion-laser", "vortex", "scanner", DEPLETION))
    return LightPathInput(elements=elements, edges=edges)


if __name__ == "__main__":
    spots = [spot(depleted=False), spot(depleted=True)]
    confocal, sted = (width_nm(s) for s in spots)
    check(200 < confocal < 260, f"the confocal spot is {confocal:.0f} nm wide")
    check(sted < 60, f"the STED spot is {sted:.0f} nm wide")
    sample = filaments(SHAPE, 40, RNG)
    seen = np.stack([fftconvolve(sample, s, mode="same") for s in spots])
    peaks = seen.max(axis=(1, 2), keepdims=True)
    recorded = xr.DataArray(
        counted(2 + np.array([200, 60])[:, None, None] * seen / peaks, RNG),
        dims=("c", "y", "x"),
    )

    with connected() as mikro:
        study = Study(mikro, "STED · synthetic")
        dataset = study.acquired(
            recorded,
            [path(depleted=False), path(depleted=True)],
            scale={"y": PIXEL_NM / 1000, "x": PIXEL_NM / 1000},
            labels=("confocal", "STED"),
        )
        study.show(dataset, recorded, ColorMap.MAGMA, c=1)
        study.show(dataset, recorded, c=0)

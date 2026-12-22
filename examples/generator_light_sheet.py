"""Light sheet: the sample is lit from the side, one plane at a time.

Epi-illumination lights the whole depth, so every image carries the haze of all the planes
that are out of focus. A sheet lights only the plane in focus. That is an illumination
objective of its own, and an edge that says it arrives at 90 deg to the optical axis, how
thick the sheet is and how wide it reaches.

Run:  python generator_light_sheet.py [--dry-run]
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
    camera,
    check,
    connected,
    counted,
    laser,
    objective,
    stage,
    tube_lens,
)
from scipy.ndimage import gaussian_filter

from mikro.api.schema import (
    ColorMap,
    LensNominalInput,
    LightPathEdgeInput,
    LightPathInput,
    PathLensInput,
    SourceConfigInput,
)

RNG = np.random.default_rng(12)
SHAPE = (48, 96, 128)
VOXEL_UM = (1.0, 6.5 / 20, 6.5 / 20)
SHEET_UM = 3.0  # full width at half maximum
FOCUS_SIGMA_UM = 0.22  # lateral, in focus, at NA 0.5


def spheroid() -> np.ndarray:
    """Nuclei scattered through a ball."""
    volume = np.zeros(SHAPE)
    centre = np.array(SHAPE) / 2
    for _ in range(260):
        at = centre + RNG.normal(0, 1, 3) * np.array(SHAPE) * (0.13, 0.17, 0.17)
        if np.all((at >= 0) & (at < np.array(SHAPE) - 1)):
            volume[tuple(at.astype(int))] += 1
    return gaussian_filter(volume, (1.0, 3.0, 3.0))


def imaged(volume: np.ndarray, sheet_um: float | None) -> np.ndarray:
    """What a camera sees focused on each plane; no sheet lights every plane alike."""
    seen = np.zeros(SHAPE)
    for offset in range(1 - SHAPE[0], SHAPE[0]):
        defocus = offset * VOXEL_UM[0]
        light = 1.0
        if sheet_um is not None:
            light = float(np.exp(-4 * np.log(2) * (defocus / sheet_um) ** 2))
        if light < 1e-4:
            continue
        # A plane out of focus is blurred, but not one photon weaker.
        sigma = float(np.hypot(FOCUS_SIGMA_UM, 0.2 * defocus)) / VOXEL_UM[1]
        blurred = gaussian_filter(volume, (0, sigma, sigma), mode="constant")
        low, high = max(0, -offset), min(SHAPE[0], SHAPE[0] - offset)
        seen[low:high] += light * blurred[low + offset : high + offset]
    return seen


PATH = LightPathInput(
    elements=[
        laser(
            "488 nm",
            config=SourceConfigInput(power="2 mW"),
        ),
        PathLensInput(
            id="cylinder",
            label="Cylindrical lens",
            behaviour="example/cylindrical-lens",
            nominal=LensNominalInput(focal_length="50 mm"),
        ),
        objective(10, 0.3, name="illumination-objective"),
        stage(),
        objective(20, 0.5, immersion="water", name="detection-objective"),
        bandpass("500 nm", "550 nm"),
        tube_lens(),
        camera(),
    ],
    edges=[
        ("laser", "cylinder", "illumination-objective", EXCITATION),
        LightPathEdgeInput(
            source="illumination-objective",
            target="stage",
            roles=EXCITATION,
            incidence="90 deg",
            thickness=f"{SHEET_UM} um",
            field="400 um",
            medium="water",
        ),
        ("stage", "detection-objective", "filter", "tube-lens", "camera", EMISSION),
    ],
)


def contrast(seen: np.ndarray) -> float:
    """How much of the brightest plane's light is gone in the outermost one."""
    planes = seen.sum(axis=(1, 2))
    return float(1 - planes[0] / planes.max())


if __name__ == "__main__":
    nuclei = spheroid()
    sheet, epi = imaged(nuclei, SHEET_UM), imaged(nuclei, None)
    check(contrast(sheet) > 0.9, "the sheet leaves the empty top plane dark")
    check(contrast(epi) < 0.4, "epi-illumination fills it with haze")
    recorded = xr.DataArray(
        counted(100 + 2000 * sheet / sheet.max(), RNG), dims=("z", "y", "x")
    )

    with connected() as mikro:
        study = Study(
            mikro, "Light sheet · synthetic", dict.fromkeys("zyx", MICROMETER)
        )
        dataset = study.acquired(
            recorded, PATH, scale=dict(zip("zyx", VOXEL_UM, strict=True))
        )
        study.show(dataset, recorded, ColorMap.GREEN, projected=True)

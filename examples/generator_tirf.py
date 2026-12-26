"""TIRF beside epi-fluorescence: light that reaches only 100 nm into the sample.

Past the critical angle the laser is reflected at the cover glass, and only its fading edge
lights the sample. The two images differ in one number: the angle the laser met the sample
at, which the recording states. With the refractive indices it gives the depth.

Run:  python generator_tirf.py [--dry-run]
"""

from __future__ import annotations

import numpy as np
import xarray as xr
from light_paths import (
    EMISSION,
    EXCITATION,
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
    ClaimInput,
    ClaimKind,
    ColorMap,
    LightEdgeInput,
    ListValueInput,
    LoopInput,
    ReadInput,
    RecordedWithInput,
    SliceInput,
)

RNG = np.random.default_rng(17)
SPACING = 18  # pixels between vesicles
GRID = (8, 11)
SHAPE = (GRID[0] * SPACING, GRID[1] * SPACING)
PIXEL_UM = 6.5 / 60
GLASS, CELL = 1.518, 1.37  # refractive indices
ANGLES = (0, 68)  # epi, TIRF


def reach_nm(angle: float) -> float:
    """How deep the light gets before 1/e of it is left; endless below the critical angle."""
    past = (GLASS * np.sin(np.deg2rad(angle))) ** 2 - CELL**2
    return float(488 / (4 * np.pi * np.sqrt(past))) if past > 0 else np.inf


MICROSCOPE = RecordedWithInput(
    elements=[
        laser("488 nm"),
        objective(60, 1.49, "oil"),
        *stage(),
        bandpass("500 nm", "550 nm"),
        tube_lens(),
        camera(),
    ],
    edges=[
        ("laser", "objective", EXCITATION),
        LightEdgeInput(
            source="objective", target="sample", roles=EXCITATION, medium="glass"
        ),
        ("sample", "objective", "filter", "tube-lens", "camera", EMISSION),
    ],
)
RECORDING = LoopInput(
    over=[SliceInput(axis="c")],
    do=[
        ReadInput(
            part="camera",
            gives=["y", "x"],
            stated=[
                ClaimInput(
                    kind=ClaimKind.INCIDENCE_ANGLE,
                    value=ListValueInput(axes=["c"], numbers=ANGLES, unit="deg"),
                )
            ],
        )
    ],
)


if __name__ == "__main__":
    depths = RNG.uniform(0, 500, GRID)
    vesicles = np.zeros(SHAPE)
    vesicles[SPACING // 2 :: SPACING, SPACING // 2 :: SPACING] = 1
    deep = np.kron(depths, np.ones((SPACING, SPACING)))
    expected = np.stack(
        [
            gaussian_filter(vesicles * np.exp(-deep / reach_nm(angle)), 1.0)
            for angle in ANGLES
        ]
    )
    recorded = xr.DataArray(counted(10 + 60000 * expected, RNG), dims=("c", "y", "x"))

    boxes = recorded.values.reshape(2, GRID[0], SPACING, GRID[1], SPACING)
    epi, tirf = boxes.sum(axis=(2, 4)) - 10.0 * SPACING**2
    bright = tirf > 1000
    slope = np.polyfit(depths[bright], np.log(tirf[bright] / epi[bright]), 1)[0]
    check(
        abs(-1 / slope - reach_nm(ANGLES[1])) < 0.1 * reach_nm(ANGLES[1]),
        f"the images give back a depth of {-1 / slope:.0f} nm, "
        f"the angle says {reach_nm(ANGLES[1]):.0f} nm",
    )

    with connected() as mikro:
        study = Study(mikro, "TIRF · synthetic")
        dataset = study.acquired(
            recorded,
            MICROSCOPE,
            RECORDING,
            scale={"y": PIXEL_UM, "x": PIXEL_UM},
            labels=("epi", "TIRF"),
        )
        study.show(dataset, recorded, ColorMap.GREEN, c=1)
        study.show(dataset, recorded, c=0)

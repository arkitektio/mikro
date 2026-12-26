"""iSCAT: weighing single particles by how they dim a reflection.

The cover glass reflects a little of the laser. A particle landing on it scatters far less
light than that, but the two interfere, and the dip is proportional to the particle's
volume rather than to its square. So the light coming back has two roles at once: SCATTER
from the particle, REFERENCE from the glass.

Run:  python generator_iscat.py [--dry-run]
"""

from __future__ import annotations

import numpy as np
import xarray as xr
from light_paths import (
    ILLUMINATION,
    MICROMETER,
    REFERENCE,
    SCATTER,
    Study,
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

from mikro import Unit
from mikro.api.schema import (
    AxisType,
    BeamSplitterInput,
    LoopInput,
    ReadInput,
    RecordedWithInput,
    SliceInput,
    SplitterNominalInput,
    ValueRelation,
)

RNG = np.random.default_rng(19)
SHAPE = (128, 160)
PIXEL_UM = 6.5 / 100
FRAMES, FRAME_S = 40, 0.01
SPOT_PX = 0.21 * 0.525 / 1.3 / PIXEL_UM
LANDS = FRAMES // 2  # every particle lands in this frame
DIAMETERS_NM = (20, 26, 32, 40)
DIP_AT_40_NM = 0.06

MICROSCOPE = RecordedWithInput(
    elements=[
        laser("525 nm"),
        BeamSplitterInput(id="splitter", nominal=SplitterNominalInput(reflects=0.5)),
        objective(100, 1.3, "oil"),
        *stage(),
        tube_lens(),
        camera(),
    ],
    edges=[
        ("laser", "splitter", "objective", "sample", ILLUMINATION),
        ("sample", "objective", "splitter", "tube-lens", "camera", SCATTER, REFERENCE),
    ],
)
RECORDING = LoopInput(
    over=[SliceInput(axis="t")],
    every=f"{FRAME_S} s",
    do=[ReadInput(part="camera", gives=["y", "x"])],
)


if __name__ == "__main__":
    dips = np.zeros(SHAPE)
    places = [(32 + 64 * (i % 2), 20 + 40 * i) for i in range(len(DIAMETERS_NM))]
    for at, diameter in zip(places, DIAMETERS_NM, strict=True):
        spot = np.zeros(SHAPE)
        spot[at] = 1
        spot = gaussian_filter(spot, SPOT_PX)
        dips += DIP_AT_40_NM * (diameter / 40) ** 3 * spot / spot.max()
    rough = 1 + 0.05 * gaussian_filter(RNG.normal(0, 1, SHAPE), 1.5) * 5  # the glass
    landed = (np.arange(FRAMES) >= LANDS)[:, None, None]
    recorded = xr.DataArray(
        counted(40000 * rough * (1 - dips * landed), RNG), dims=("t", "y", "x")
    )

    after, before = recorded.values[LANDS:], recorded.values[:LANDS]
    ratio = after.mean(axis=0) / before.mean(axis=0) - 1
    seen = [-float(ratio[at]) for at in places]
    power = float(np.polyfit(np.log(DIAMETERS_NM), np.log(seen), 1)[0])
    check(abs(power - 3) < 0.4, f"the dip grows with diameter to the {power:.1f}")
    contrast = xr.DataArray(ratio.astype(np.float32), dims=("y", "x"))

    with connected() as mikro:
        study = Study(
            mikro,
            "iSCAT · synthetic",
            {"t": Unit("second"), "y": MICROMETER, "x": MICROMETER},
            {"t": AxisType.TIME},
        )
        movie = study.acquired(
            recorded,
            MICROSCOPE,
            RECORDING,
            scale={"t": FRAME_S, "y": PIXEL_UM, "x": PIXEL_UM},
        )
        landing = study.computed(
            "contrast",
            contrast,
            movie.lens().derive_projection(
                ["y", "x"], value_relation=ValueRelation.TRANSFORMED
            ),
        )
        study.show(landing, contrast)
        study.show(movie, recorded, t=0)

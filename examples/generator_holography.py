"""Quantitative phase: a hologram, and the delay through each cell computed from it.

The laser is split. One half goes through the sample, the other around it, and they meet on
the camera as fine stripes. Where a cell delays the light, the stripes bend. The arm around
the sample has the role REFERENCE and never touches the stage. Holotomography is the same
path, once per `incidence` of the light at the sample.

Run:  python generator_holography.py [--dry-run]
"""

from __future__ import annotations

import numpy as np
import xarray as xr
from light_paths import (
    ILLUMINATION,
    REFERENCE,
    Study,
    camera,
    check,
    connected,
    counted,
    laser,
    objective,
    radial_frequency,
    stage,
    tube_lens,
)

from mikro.api.schema import (
    BeamSplitterInput,
    ColorMap,
    LightEdgeInput,
    MirrorInput,
    PathVia,
    ReadInput,
    RecordedWithInput,
    SplitterNominalInput,
    ValueRelation,
)

RNG = np.random.default_rng(18)
SHAPE = (192, 240)
PIXEL_UM = 5.0 / 40  # a 5 um camera behind a 40x
LIMIT = 0.65 / 0.532  # what the objective passes, in cycles per um
STRIPES = (2.5, 2.5)  # the tilted reference's frequency along y and x


def red_cells() -> np.ndarray:
    """The delay through a few red blood cells, thinner in the middle, in radians."""
    y, x = np.mgrid[: SHAPE[0], : SHAPE[1]] * PIXEL_UM
    delay = np.zeros(SHAPE)
    for cy, cx in ((6, 6), (6, 16), (15, 9), (17, 21), (7, 25)):
        r = np.hypot(y - cy, x - cx) / 3.9
        delay += np.exp(-(r**8)) * (1.0 + 2.2 * r**2 * np.exp(-(r**2)))
    return delay


def carrier() -> np.ndarray:
    """The reference wave on the camera."""
    y, x = np.mgrid[: SHAPE[0], : SHAPE[1]] * PIXEL_UM
    return np.exp(2j * np.pi * (STRIPES[0] * y + STRIPES[1] * x))


def passed(wave: np.ndarray) -> np.ndarray:
    """A wave as the objective passes it."""
    spectrum = np.fft.fft2(wave)
    spectrum[radial_frequency(SHAPE, PIXEL_UM) > LIMIT] = 0
    return np.fft.ifft2(spectrum)


MICROSCOPE = RecordedWithInput(
    elements=[
        laser("532 nm"),
        BeamSplitterInput(id="splitter", nominal=SplitterNominalInput(reflects=0.5)),
        *stage(),
        objective(40, 0.65),
        tube_lens(),
        MirrorInput(id="reference-mirror"),
        BeamSplitterInput(id="combiner", nominal=SplitterNominalInput(reflects=0.5)),
        camera("5 um"),
    ],
    edges=[
        ("laser", "splitter", ILLUMINATION, REFERENCE),
        LightEdgeInput(
            source="splitter",
            target="sample",
            roles=ILLUMINATION,
            via=PathVia.TRANSMITTED,
        ),
        ("sample", "objective", "tube-lens", "combiner", ILLUMINATION),
        LightEdgeInput(
            source="splitter",
            target="reference-mirror",
            roles=REFERENCE,
            via=PathVia.REFLECTED,
        ),
        ("reference-mirror", "combiner", REFERENCE),
        ("combiner", "camera", ILLUMINATION, REFERENCE),
    ],
)


if __name__ == "__main__":
    wave = passed(np.exp(1j * red_cells()))
    recorded = xr.DataArray(
        counted(5000 * np.abs(wave + carrier()) ** 2, RNG), dims=("y", "x")
    )
    # Undo the reference's tilt; the sample's wave is then what the objective passed.
    measured = np.angle(passed(recorded.values * carrier()))
    delay = xr.DataArray(
        (measured - np.median(measured[:12])).astype(np.float32), dims=("y", "x")
    )
    error = float(np.std(delay.values - np.angle(wave)))
    check(error < 0.05, f"the delay is right to {error:.3f} rad")

    with connected() as mikro:
        study = Study(mikro, "Holography · synthetic")
        hologram = study.acquired(
            recorded,
            MICROSCOPE,
            ReadInput(part="camera", gives=["y", "x"]),
            scale={"y": PIXEL_UM, "x": PIXEL_UM},
        )
        phase = study.computed(
            "phase", delay, hologram.lens().derive_identity(ValueRelation.MEASURED)
        )
        study.show(phase, delay, ColorMap.VIRIDIS)
        study.show(hologram, recorded)

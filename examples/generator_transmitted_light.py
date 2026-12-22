"""Bright field, dark field and phase contrast: one sample, one stand, three light paths.

An unstained cell hardly absorbs, it delays the light. Bright field therefore shows almost
nothing. Dark field lights the sample with a hollow cone the objective cannot take in, so
only light the sample scattered arrives. Phase contrast lets the direct light through a ring
that shifts it by a quarter wave, which turns the delay into brightness.

In the light path the difference is a ring stop (`innerDiameter`), a MODULATOR behind the
objective (`retardance`), and the role of the light after the sample: SCATTER in dark field.

Run:  python generator_transmitted_light.py [--dry-run]
"""

from __future__ import annotations

import numpy as np
import xarray as xr
from kanne.scalars import Length
from light_paths import (
    ILLUMINATION,
    SCATTER,
    Study,
    beam,
    camera,
    check,
    connected,
    counted,
    light_path,
    objective,
    radial_frequency,
    stage,
    tube_lens,
)
from rath.scalars import ID
from scipy.ndimage import gaussian_filter

from mikro.api.schema import (
    ApertureConfigInput,
    LensNominalInput,
    LightPathElementInput,
    LightPathInput,
    ModulatorNominalInput,
    PathApertureInput,
    PathLampInput,
    PathLensInput,
    PathModulatorInput,
    SourceNominalInput,
)

RNG = np.random.default_rng(11)
SHAPE = (200, 260)
PIXEL_UM = 6.5 / 20  # a 6.5 um camera behind a 20x
NA, WAVELENGTH_UM = 0.5, 0.55
METHODS = ("bright field", "dark field", "phase contrast")


def cells() -> np.ndarray:
    """The delay through a few flat cells with granules, in radians."""
    y, x = np.mgrid[: SHAPE[0], : SHAPE[1]]
    delay = np.zeros(SHAPE)
    for _ in range(9):
        cy, cx = RNG.uniform(20, SHAPE[0] - 20), RNG.uniform(20, SHAPE[1] - 20)
        a, b = RNG.uniform(12, 26, 2)
        delay += 0.25 * np.exp(-((((y - cy) / a) ** 2 + ((x - cx) / b) ** 2) ** 3))
    granules = (RNG.random(SHAPE) < 0.02) * (delay > 0.1)
    return delay + 1.5 * gaussian_filter(granules.astype(float), 0.8)


def images(delay: np.ndarray) -> np.ndarray:
    """The three images, bright field's background at 1."""
    spectrum = np.fft.fft2(np.exp(1j * delay))
    frequency = radial_frequency(SHAPE, PIXEL_UM)
    spectrum[frequency > NA / WAVELENGTH_UM] = 0
    direct = frequency < 0.02
    ring = np.where(direct, 0.5j, 1.0)  # a quarter wave, and absorbing
    return np.stack(
        [
            np.abs(np.fft.ifft2(spectrum * filtered)) ** 2
            for filtered in (np.ones(SHAPE), ~direct, ring)
        ]
    )


def path(method: str) -> LightPathInput:
    """How the light went for one of `METHODS`."""
    outer, inner = {
        "bright field": ("8 mm", None),
        "dark field": ("30 mm", "24 mm"),
        "phase contrast": ("9.2 mm", "7.6 mm"),
    }[method]
    after: list[LightPathElementInput] = [objective(20, NA)]
    if method == "phase contrast":
        after.append(
            PathModulatorInput(
                id=ID("phase-ring"), nominal=ModulatorNominalInput(retardance=0.25)
            )
        )
    after += [
        tube_lens(),
        camera(),
    ]
    return light_path(
        [
            PathLampInput(
                id=ID("lamp"), nominal=SourceNominalInput(lamp_type="halogen")
            ),
            PathApertureInput(
                id=ID("stop"),
                config=ApertureConfigInput(
                    diameter=Length(outer),
                    inner_diameter=Length(inner) if inner else None,
                ),
            ),
            PathLensInput(
                id=ID("condenser"), nominal=LensNominalInput(numerical_aperture=0.9)
            ),
            stage(),
            *after,
        ],
        beam(["lamp", "stop", "condenser", "stage"], ILLUMINATION),
        beam(
            ["stage", *(element.id for element in after)],
            SCATTER if method == "dark field" else ILLUMINATION,
        ),
    )


if __name__ == "__main__":
    expected = images(cells())
    bright, dark, phase = expected
    check(np.median(dark) < 0.02 * np.median(bright), "dark field is dark")
    check(
        phase.std() / phase.mean() > 3 * bright.std() / bright.mean(),
        "phase contrast shows what bright field does not",
    )
    recorded = xr.DataArray(counted(expected * 4000, RNG), dims=("c", "y", "x"))

    with connected() as mikro:
        study = Study(mikro, "Transmitted light · synthetic")
        dataset = study.acquired(
            recorded,
            [path(method) for method in METHODS],
            scale={"y": PIXEL_UM, "x": PIXEL_UM},
            labels=METHODS,
        )
        for channel in range(len(METHODS)):
            study.show(dataset, recorded, c=channel)

"""What the light path examples share. Not an example itself.

A light path is written as beams: the stations the light passed, in order, and what it was
for. The station called ``stage`` holds the sample; what is only true there (a sheet's
thickness, the angle of incidence, two photons at once) is given to the beam and lands on
the edge that touches it::

    light_path(
        [laser, objective(20, 1.0, "water"), stage(), filter, pmt],
        beam(["laser", "objective", "stage"], EXCITATION, photons=2),
        beam(["stage", "objective", "filter", "pmt"], EMISSION),
    )
"""

from __future__ import annotations

import sys
from collections.abc import Iterable, Iterator, Mapping, Sequence
from contextlib import contextmanager
from itertools import pairwise
from typing import Any

import numpy as np
import xarray as xr
from kanne.scalars import Length
from rath.scalars import ID

from mikro import Mikro, Unit, create_space, dataset_arrays
from mikro.api.schema import (
    AnchorState,
    ArrayDataset,
    AxisAnchorInput,
    AxisInput,
    AxisType,
    CameraNominalInput,
    ColorMap,
    CoordinateAnchorInput,
    DerivedFromInput,
    FilterNominalInput,
    LabelInput,
    LensNominalInput,
    LightPathEdgeInput,
    LightPathElementInput,
    LightPathInput,
    LightRole,
    ObjectiveNominalInput,
    OptikitStateInput,
    PathCameraInput,
    PathFilterInput,
    PathLaserInput,
    PathLensInput,
    PathObjectiveInput,
    PathSampleInput,
    PathStageInput,
    PathVia,
    PhysicalAxisInput,
    SourceConfigInput,
    SourceNominalInput,
    SpectrumInput,
)
from mikro.scalars import DerivationKey

EXCITATION = LightRole.EXCITATION
DEPLETION = LightRole.DEPLETION
EMISSION = LightRole.EMISSION
SCATTER = LightRole.SCATTER
ILLUMINATION = LightRole.ILLUMINATION
REFERENCE = LightRole.REFERENCE

MICROMETER = Unit("micrometer")


# --------------------------------------------------------------------------- #
# Writing a path
# --------------------------------------------------------------------------- #
def light_path(
    elements: Iterable[LightPathElementInput], *beams: Iterable[LightPathEdgeInput]
) -> LightPathInput:
    """What the light met, and the ways it went."""
    return LightPathInput(
        elements=tuple(elements), edges=tuple(edge for way in beams for edge in way)
    )


def beam(
    stops: Sequence[str],
    *roles: LightRole,
    via: Mapping[str, PathVia] | None = None,
    **at_sample: Any,  # noqa: ANN401
) -> list[LightPathEdgeInput]:
    """The edges along `stops`. `via` says how the light left a splitter."""
    return [
        LightPathEdgeInput(
            source=ID(source),
            target=ID(target),
            roles=roles,
            via=(via or {}).get(source),
            **(at_sample if "stage" in (source, target) else {}),
        )
        for source, target in pairwise(stops)
    ]


def stage() -> PathStageInput:
    """The stage, with the sample on it."""
    return PathStageInput(id=ID("stage"), holds=PathSampleInput(id=ID("sample")))


def objective(
    magnification: float,
    numerical_aperture: float,
    immersion: str = "air",
    name: str = "objective",
) -> PathObjectiveInput:
    """An objective engraved for a 200 mm tube lens."""
    return PathObjectiveInput(
        id=ID(name),
        nominal=ObjectiveNominalInput(
            magnification=magnification,
            numerical_aperture=numerical_aperture,
            immersion=immersion,
            design_tube_length=Length("200 mm"),
        ),
    )


def laser(
    wavelength: str,
    name: str = "laser",
    config: SourceConfigInput | None = None,
) -> PathLaserInput:
    """A laser of one line."""
    return PathLaserInput(
        id=ID(name),
        nominal=SourceNominalInput(wavelength=Length(wavelength)),
        config=config,
    )


def tube_lens() -> PathLensInput:
    """The 200 mm lens that makes the camera's image."""
    return PathLensInput(
        id=ID("tube-lens"), nominal=LensNominalInput(focal_length=Length("200 mm"))
    )


def camera(pixel: str = "6.5 um") -> PathCameraInput:
    """A camera with pixels of this size."""
    return PathCameraInput(
        id=ID("camera"), nominal=CameraNominalInput(pixel_size=Length(pixel))
    )


def bandpass(shortest: str, longest: str) -> PathFilterInput:
    """The filter in front of the detector."""
    return PathFilterInput(id=ID("filter"), nominal=passes(shortest, longest))


def passes(shortest: str, longest: str) -> FilterNominalInput:
    """A bandpass filter's window."""
    return FilterNominalInput(
        bands=(SpectrumInput(min=Length(shortest), max=Length(longest)),)
    )


# --------------------------------------------------------------------------- #
# Simulating
# --------------------------------------------------------------------------- #
def check(holds: bool | np.bool_, claim: str) -> None:
    """End the script unless `claim` holds."""
    if not holds:
        raise SystemExit(f"check failed: {claim}")
    print(f"  ok: {claim}")


def filaments(
    shape: tuple[int, int], count: int, rng: np.random.Generator
) -> np.ndarray:
    """Curved lines one pixel wide, brightness 1 per crossing."""
    steps = 4 * max(shape)
    image = np.zeros(shape)
    for _ in range(count):
        heading = rng.uniform(0, 2 * np.pi) + np.cumsum(rng.normal(0, 0.012, steps))
        y = rng.uniform(0, shape[0]) + np.cumsum(np.sin(heading)) * 0.5
        x = rng.uniform(0, shape[1]) + np.cumsum(np.cos(heading)) * 0.5
        inside = (y >= 0) & (y < shape[0] - 1) & (x >= 0) & (x < shape[1] - 1)
        np.add.at(image, (y[inside].astype(int), x[inside].astype(int)), 0.5)
    return image


def counted(expected: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """What a camera or detector counts where `expected` photons arrive."""
    return rng.poisson(np.clip(expected, 0, None)).clip(0, 65535).astype(np.uint16)


def radial_frequency(shape: tuple[int, int], pixel: float) -> np.ndarray:
    """Spatial frequency at each sample of a 2D FFT, in cycles per unit of `pixel`."""
    fy, fx = np.fft.fftfreq(shape[0], pixel), np.fft.fftfreq(shape[1], pixel)
    return np.hypot(fy[:, None], fx[None, :])


# --------------------------------------------------------------------------- #
# Up and back
# --------------------------------------------------------------------------- #
@contextmanager
def connected() -> Iterator[Mikro]:
    """A connected mikro; with `--dry-run`, the end of the script."""
    if "--dry-run" in sys.argv:
        print("Dry run: nothing uploaded.")
        raise SystemExit(0)
    # mikro cannot depend on arkitekt, which depends on it.
    from arkitekt import connect  # pyright: ignore[reportMissingImports]

    with connect(Mikro, identifier="neuron-overlay") as mikro:
        yield mikro


class Study:
    """One world, one scene, and what an example puts in them."""

    def __init__(
        self,
        mikro: Mikro,
        name: str,
        axes: Mapping[str, Unit] | None = None,
        types: Mapping[str, AxisType] | None = None,
    ) -> None:
        self.mikro, self.name, self.types = mikro, name, dict(types or {})
        self.world = create_space(
            mikro,
            f"{name} · field",
            [
                PhysicalAxisInput(
                    name=axis, type=self.types.get(axis, AxisType.SPACE), unit=unit
                )
                for axis, unit in (axes or dict.fromkeys("yx", MICROMETER)).items()
            ],
        )
        self.scene = mikro.create_scene(name=name, coordinate_system=self.world.id)
        self.layers = 0

    def acquired(
        self,
        image: xr.DataArray,
        path: LightPathInput | Sequence[LightPathInput],
        scale: Mapping[str, float],
        labels: Sequence[str] = (),
        **offsets: Any,  # noqa: ANN401
    ) -> ArrayDataset:
        """Upload what the microscope recorded, with its light path.

        One path holds for the whole image; several are one per position of the first axis.
        """
        first = str(image.dims[0])
        paths = [path] if isinstance(path, LightPathInput) else list(path)
        anchors = [
            CoordinateAnchorInput(
                axis_anchors=()
                if isinstance(path, LightPathInput)
                else (AxisAnchorInput(axis=first, value=index),),
                microscope=OptikitStateInput(light_path=one),
                label=LabelInput(label=labels[index]) if labels else None,
            )
            for index, one in enumerate(paths)
        ]
        levels = 3 if min(image.shape[-2:]) >= 128 else 1
        data, scales = dataset_arrays(
            image, levels=levels, method="mean", types=self._type_names()
        )
        dataset = self.mikro.create_array_dataset(
            data=data,
            scales=scales,
            name=self.name,
            axes=self._axes(image),
            anchors=[CoordinateAnchorInput.histogram_anchor(image), *anchors],
        )
        self.world.register(dataset, scale=scale, **offsets)
        self._read_back(dataset, paths)
        return dataset

    def computed(
        self, key: str, image: xr.DataArray, edge: DerivedFromInput
    ) -> ArrayDataset:
        """Upload what was calculated from an acquisition; the edge places it."""
        return self.mikro.create_derived_array_dataset(
            data=image,
            key=DerivationKey(key),
            axes=self._axes(image),
            derived_from=[edge],
            anchors=[CoordinateAnchorInput.histogram_anchor(image)],
        )

    def show(
        self,
        dataset: ArrayDataset,
        image: xr.DataArray,
        colormap: ColorMap = ColorMap.GREY,
        *,
        projected: bool = False,
        **at: Any,  # noqa: ANN401
    ) -> None:
        """Draw a dataset, at one position of its other axes, on top of what is there."""
        shown = np.asarray(image.isel(at).values, dtype=float)
        low, high = np.percentile(shown, [1, 99.8])
        create = (
            self.mikro.create_volume_layer
            if projected
            else self.mikro.create_intensity_layer
        )
        create(
            lens=dataset.lens(**at),
            scene=self.scene,
            colormap=colormap,
            clim_min=float(low),
            clim_max=float(max(high, low + 1e-6)),
            order=self.layers,
            visible=self.layers == 0,
        )
        self.layers += 1

    def _axes(self, image: xr.DataArray) -> list[AxisInput | str]:
        return [
            AxisInput(name=str(d), type=self.types[str(d)])
            if str(d) in self.types
            else str(d)
            for d in image.dims
        ]

    def _type_names(self) -> dict[str, Any]:
        return {name: kind.value for name, kind in self.types.items()}

    def _read_back(self, dataset: ArrayDataset, paths: list[LightPathInput]) -> None:
        states = [a for a in dataset.anchor_states(self.mikro) if a.microscope]
        check(len(states) == len(paths), f"{len(paths)} light path(s) read back")
        states.sort(key=_position)
        for state, sent in zip(states, paths, strict=True):
            same_path(state, sent)
        report(states[0])


def _position(anchor: AnchorState) -> int:
    return next(iter(dict(anchor.coordinates or {}).values()), 0)


def same_path(state: AnchorState, sent: LightPathInput) -> None:
    """End the script unless the anchor holds the path that was sent."""
    read = state.microscope.light_path if state.microscope else None
    if read is None:
        raise SystemExit("the anchor came back without a light path")
    if [e.id for e in read.elements] != [e.id for e in sent.elements]:
        raise SystemExit("the light path came back with other elements")
    got = [(e.source, e.target, tuple(e.roles)) for e in read.edges]
    if got != [(e.source, e.target, tuple(e.roles or ())) for e in sent.edges or ()]:
        raise SystemExit("the light path came back with other edges")


def report(state: AnchorState) -> None:
    """Print what the server works out from the path."""
    for seen in state.microscope.imaging if state.microscope else ():
        if seen.contradicts:
            raise SystemExit(f"{seen.detector}: the path contradicts the image's scale")
        for name, answers in (
            ("NA", seen.numerical_aperture),
            ("magnification", seen.magnification),
            ("pixel", seen.pixel_at_sample),
            ("resolution", seen.resolution),
        ):
            if answers:
                note = (
                    f" ({'; '.join(answers[0].missing)})" if answers[0].missing else ""
                )
                print(f"  {seen.detector}: {name} {answers[0].value}{note}")

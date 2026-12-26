"""What the examples of how an image was made share. Not an example itself.

Parts every example has: the lenses of a 200 mm microscope, and a stage called ``stage``
that holds the ``sample``.
"""

from __future__ import annotations

import sys
from collections.abc import Iterator, Mapping, Sequence
from contextlib import contextmanager
from typing import Any

import numpy as np
import xarray as xr

from mikro import Mikro, Unit, create_space, dataset_arrays
from mikro.api.schema import (
    ArrayDataset,
    AxisInput,
    AxisType,
    CameraInput,
    CameraNominalInput,
    ColorMap,
    CoordinateAnchorInput,
    CoordinateInput,
    DerivedFromInput,
    FilterInput,
    FilterNominalInput,
    Imaging,
    LaserInput,
    LensInput,
    LensNominalInput,
    LightRole,
    ObjectiveInput,
    ObjectiveNominalInput,
    PhysicalAxisInput,
    RecordedInstrument,
    RecordedWithInput,
    RecordingBlockInput,
    SampleInput,
    SourceNominalInput,
    StageInput,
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
# The parts
# --------------------------------------------------------------------------- #
def stage() -> tuple[StageInput, SampleInput]:
    """The stage, and the sample on it."""
    return StageInput(id="stage", holds=["sample"]), SampleInput(id="sample")


def objective(
    magnification: float,
    numerical_aperture: float,
    immersion: str = "air",
    name: str = "objective",
) -> ObjectiveInput:
    """An objective engraved for a 200 mm tube lens."""
    return ObjectiveInput(
        id=name,
        nominal=ObjectiveNominalInput(
            magnification=magnification,
            numerical_aperture=numerical_aperture,
            immersion=immersion,
            design_tube_length="200 mm",
        ),
    )


def laser(
    wavelength: str, name: str = "laser", pulse_width: str | None = None
) -> LaserInput:
    """A laser of one line."""
    return LaserInput(
        id=name,
        nominal=SourceNominalInput(wavelength=wavelength, pulse_width=pulse_width),
    )


def tube_lens() -> LensInput:
    """The 200 mm lens that makes the camera's image."""
    return LensInput(id="tube-lens", nominal=LensNominalInput(focal_length="200 mm"))


def camera(pixel: str = "6.5 um") -> CameraInput:
    """A camera with pixels of this size."""
    return CameraInput(id="camera", nominal=CameraNominalInput(pixel_size=pixel))


def bandpass(shortest: str, longest: str) -> FilterInput:
    """The filter in front of the detector."""
    return FilterInput(id="filter", nominal=passes(shortest, longest))


def passes(shortest: str, longest: str) -> FilterNominalInput:
    """A bandpass filter's window."""
    return FilterNominalInput(bands=[(shortest, longest)])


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
        recorded_with: RecordedWithInput,
        recording: RecordingBlockInput,
        scale: Mapping[str, float],
        labels: Sequence[str] = (),
        **offsets: Any,  # noqa: ANN401
    ) -> ArrayDataset:
        """Upload what the microscope recorded, with what it is made of and what it did.

        `labels` name the positions of the first axis.
        """
        first = str(image.dims[0])
        levels = 3 if min(image.shape[-2:]) >= 128 else 1
        data, scales = dataset_arrays(
            image, levels=levels, method="mean", types=self._type_names()
        )
        dataset = self.mikro.create_array_dataset(
            data=data,
            scales=scales,
            name=self.name,
            axes=self._axes(image),
            recorded_with=recorded_with,
            recording=recording,
            anchors=[
                CoordinateAnchorInput.histogram_anchor(image),
                *(
                    CoordinateAnchorInput(axis_anchors={first: index}, label=label)
                    for index, label in enumerate(labels)
                ),
            ],
        )
        self.world.register(dataset, scale=scale, **offsets)
        self._read_back(dataset, recorded_with, [str(d) for d in image.dims])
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

    def _read_back(
        self, dataset: ArrayDataset, sent: RecordedWithInput, axes: Sequence[str]
    ) -> None:
        read = self.mikro.get_recording(dataset)
        same_parts(read.recorded_with, sent)
        check(read.recording is not None, "the recording is read back")
        first = [CoordinateInput(name=axis, value=0) for axis in axes]
        for readout in self.mikro.get_recording_at(dataset, at=first).recording_at:
            report(readout.imaging)


def same_parts(read: RecordedInstrument | None, sent: RecordedWithInput) -> None:
    """End the script unless the instrument has the parts and the edges that were sent."""
    if read is None:
        raise SystemExit("the dataset came back without an instrument")
    if {e.id for e in read.elements} != {e.id for e in sent.elements or ()}:
        raise SystemExit("the instrument came back with other parts")
    if {(e.source, e.target) for e in read.edges} != {
        (e.source, e.target) for e in sent.edges or ()
    }:
        raise SystemExit("the instrument came back with other edges")


def report(imaging: Sequence[Imaging]) -> None:
    """Print what the server works out from the way the light went."""
    for seen in imaging:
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

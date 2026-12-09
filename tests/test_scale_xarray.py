"""Coordinates built from a scale's route, and anchors placed as coordinates. No server."""

from types import SimpleNamespace

import numpy as np
from kanne.scalars import Length

from mikro.api.schema import (
    Axis,
    CoordinateSystem,
    Scale,
    ScaleRoute,
    TransformationAffineTransformation,
    TransformationByDimensionTransformation,
    TransformationPart,
)
from mikro.io.xarray import anchor_coords, extractors, route_coords


def system(id: str, axes: list[tuple[str, str, str | None]]) -> CoordinateSystem:
    return CoordinateSystem(
        id=id,
        name=id,
        axes=tuple(
            Axis(id=f"{id}-{n}", order=i, name=n, type=t, unit=u)
            for i, (n, t, u) in enumerate(axes)
        ),
    )


LEVEL1 = system(
    "level1", [("t", "TIME", None), ("y", "SPACE", None), ("x", "SPACE", None)]
)
PIX = system("pix", [("t", "TIME", None), ("y", "SPACE", None), ("x", "SPACE", None)])
PHYS = system(
    "phys",
    [("t", "TIME", "s"), ("y", "SPACE", "micrometer"), ("x", "SPACE", "micrometer")],
)
TIMES = system("times", [("t", "TIME", None)])


def part(kind: str, axes: tuple[str, ...], **params: object) -> TransformationPart:
    return TransformationPart(
        kind=kind,
        inputAxes=axes,
        outputAxes=axes,
        scale=params.get("scale", ()),
        translation=(),
        affine=(),
        field=params.get("field"),
    )


def test_a_level_reads_its_times_array_and_lands_between_level_0_pixels() -> None:
    to_parent = TransformationAffineTransformation(
        id="up",
        kind="AFFINE",
        version=0,
        input=LEVEL1,
        output=PIX,
        affine=((1, 0, 0, 0), (0, 2, 0, 0.5), (0, 0, 2, 0.5)),
    )
    calibration = TransformationByDimensionTransformation(
        id="cal",
        kind="BY_DIMENSION",
        version=0,
        input=PIX,
        output=PHYS,
        inputAxes=("t", "y", "x"),
        outputAxes=("t", "y", "x"),
        parts=(
            part(
                "FIELD",
                ("t",),
                field={
                    "values": "SCALAR",
                    "spatial": False,
                    "dereference": False,
                    "unit": "ms",
                    "field": {"id": "times"},
                },
            ),
            part("SCALE", ("y", "x"), scale=(0.1, 0.1)),
        ),
    )
    scale = Scale(
        id="s1",
        level=1,
        shape=(3, 2, 2),
        chunkShape=(1, 2, 2),
        store={"id": "z", "key": "k", "bucket": "b", "path": "p"},
        coordinateSystem=LEVEL1,
    )
    route = ScaleRoute.model_validate(
        {
            "canonical": True,
            "system": PHYS,
            "route": [
                {**edge.model_dump(by_alias=True), "__typename": name}
                for edge, name in [
                    (to_parent, "AffineTransformation"),
                    (calibration, "ByDimensionTransformation"),
                ]
            ],
        }
    )

    coords = route_coords(scale, route, lambda system: np.array([0.0, 100.0, 250.0]))

    assert np.allclose(coords["t"][1], [0.0, 0.1, 0.25])  # ms read, s written
    assert coords["y"][0] == ("y",) and np.allclose(coords["y"][1], [0.05, 0.25])
    assert coords["x"][2]["units"] == "micrometer"


def anchor(coordinates: dict[str, int], **spokes: object) -> SimpleNamespace:
    empty = dict.fromkeys(
        ["microscope", "acquisition_window", "channel_label", "position_label"]
    )
    return SimpleNamespace(coordinates=coordinates, **{**empty, **spokes})


def test_anchors_become_coordinates_by_spoke_name_and_extractor() -> None:
    stage = lambda z: SimpleNamespace(
        state=SimpleNamespace(
            stage=SimpleNamespace(x=None, y=None, z=Length.validate(z))
        )
    )  # noqa: E731
    anchors = [
        anchor({}, microscope=stage("1 um")),
        anchor({"t": 2}, microscope=stage("2000 nm")),
        anchor({"c": 0}, channel_label=SimpleNamespace(label="DAPI")),
        anchor({"c": 1}, channel_label=SimpleNamespace(label="MAP2")),
    ]
    wanted = extractors(["channel_label.label", {"z": "microscope.stage.z"}])

    coords, attrs = anchor_coords(
        anchors, wanted, ["t", "c"], [3, 2], {"t": 1.0, "c": 1.0}
    )

    assert coords["channel_label.label"][0] == ("c",) and list(
        coords["channel_label.label"][1]
    ) == ["DAPI", "MAP2"]
    # The {} anchor holds wherever a pinned one does not; units follow the first value.
    assert coords["z"][0] == ("t",) and np.allclose(coords["z"][1], [1.0, 1.0, 2.0])
    assert coords["z"][2] == {"units": "µm"}
    assert attrs == {}

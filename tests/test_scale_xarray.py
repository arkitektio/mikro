"""Coordinates built from a scale's route, and anchors placed as coordinates. No server."""

from types import SimpleNamespace
from typing import Any

import dask.array as da
import numpy as np
import pytest
from kanne.scalars import Unit

from mikro.api.schema import (
    AnchorState,
    AnchorStateChannelLabel,
    AnchorStateMeaning,
    ArrayDataset,
    Axis,
    AxisType,
    CoordinateSystem,
    GetFieldArrayQuery,
    PartKind,
    PlacementValidity,
    Scale,
    ScaleRoute,
    TransformationAffineTransformation,
    TransformationByDimensionTransformation,
    TransformationPart,
    TransformationPartField,
    TransformationPartFieldField,
    TransformKind,
    ValueQuantity,
    ZarrStore,
)
from mikro.io.xarray import (
    anchor_coords,
    extractors,
    path_extractor,
    read_field_array,
    route_coords,
)

TIME, SPACE = AxisType.TIME, AxisType.SPACE


def system(id: str, axes: list[tuple[str, AxisType, str | None]]) -> CoordinateSystem:
    return CoordinateSystem(
        id=id,
        name=id,
        axes=tuple(
            Axis(
                id=f"{id}-{n}",
                order=i,
                name=n,
                type=t,
                unit=Unit(u) if u is not None else None,
            )
            for i, (n, t, u) in enumerate(axes)
        ),
    )


LEVEL1 = system("level1", [("t", TIME, None), ("y", SPACE, None), ("x", SPACE, None)])
PIX = system("pix", [("t", TIME, None), ("y", SPACE, None), ("x", SPACE, None)])
PHYS = system(
    "phys",
    [("t", TIME, "s"), ("y", SPACE, "micrometer"), ("x", SPACE, "micrometer")],
)
TIMES = system("times", [("t", TIME, None)])


def part(
    kind: PartKind,
    axes: tuple[str, ...],
    scale: tuple[float, ...] = (),
    field: TransformationPartField | None = None,
) -> TransformationPart:
    return TransformationPart(
        kind=kind,
        inputAxes=axes,
        outputAxes=axes,
        scale=scale,
        translation=(),
        affine=(),
        field=field,
    )


def test_a_level_reads_its_times_array_and_lands_between_level_0_pixels() -> None:
    to_parent = TransformationAffineTransformation(
        id="up",
        kind=TransformKind.AFFINE,
        version=0,
        validity=PlacementValidity.MANUAL,
        input=LEVEL1,
        output=PIX,
        affine=((1, 0, 0, 0), (0, 2, 0, 0.5), (0, 0, 2, 0.5)),
    )
    calibration = TransformationByDimensionTransformation(
        id="cal",
        kind=TransformKind.BY_DIMENSION,
        version=0,
        validity=PlacementValidity.MANUAL,
        input=PIX,
        output=PHYS,
        inputAxes=("t", "y", "x"),
        outputAxes=("t", "y", "x"),
        parts=(
            part(
                PartKind.FIELD,
                ("t",),
                field=TransformationPartField(
                    values="SCALAR",
                    spatial=False,
                    dereference=False,
                    unit="ms",
                    field=TransformationPartFieldField(id="times"),
                ),
            ),
            part(PartKind.SCALE, ("y", "x"), scale=(0.1, 0.1)),
        ),
    )
    scale = Scale(
        id="s1",
        level=1,
        shape=(3, 2, 2),
        chunkShape=(1, 2, 2),
        store=ZarrStore(id="z", key="k", bucket="b", path="p"),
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


def meant(id: str, coordinates: dict[str, int], quantity: ValueQuantity) -> AnchorState:
    return AnchorState(
        id=id,
        coordinates=coordinates,
        meaning=AnchorStateMeaning(quantity=quantity, unit=None),
    )


def labelled(id: str, coordinates: dict[str, int], label: str) -> AnchorState:
    return AnchorState(
        id=id,
        coordinates=coordinates,
        channelLabel=AnchorStateChannelLabel(label=label),
    )


def test_anchors_become_coordinates_by_spoke_name_and_extractor() -> None:
    anchors = [
        meant("a1", {}, ValueQuantity.MAGNITUDE),
        meant("a2", {"t": 2}, ValueQuantity.PHASE),
        labelled("a3", {"c": 0}, "DAPI"),
        labelled("a4", {"c": 1}, "MAP2"),
    ]
    wanted = extractors(["channel_label.label", {"what": "meaning.quantity"}])

    coords, attrs = anchor_coords(
        anchors, wanted, ["t", "c"], [3, 2], {"t": 1.0, "c": 1.0}
    )

    assert coords["channel_label.label"][0] == ("c",) and list(
        coords["channel_label.label"][1]
    ) == ["DAPI", "MAP2"]
    # The {} anchor holds wherever a pinned one does not.
    assert coords["what"][0] == ("t",)
    assert list(coords["what"][1]) == ["MAGNITUDE", "MAGNITUDE", "PHASE"]
    assert attrs == {}


def test_a_path_names_a_field_of_an_anchor() -> None:
    anchor = labelled("a1", {"c": 0}, "DAPI")
    assert path_extractor("channelLabel.label")(anchor) == "DAPI"
    assert path_extractor("meaning.quantity")(anchor) is None
    with pytest.raises(ValueError, match="has no 'microscope'"):
        path_extractor("microscope.stage.z")(anchor)
    with pytest.raises(ValueError, match="name one of its fields"):
        path_extractor("channel_label")(anchor)


def test_a_field_is_read_off_the_array_among_its_systems_residents() -> None:
    class Times(ArrayDataset):
        @property
        def data(self) -> da.Array:
            return da.from_array(np.array([0.0, 1.5]))

    others = GetFieldArrayQuery.model_validate(
        {
            "coordinateSystem": {
                "id": "1",
                "residents": [{"__typename": "TableLens", "id": "2"}],
            }
        }
    ).coordinate_system.residents
    client: Any = SimpleNamespace(
        get_field_array=lambda _: SimpleNamespace(
            residents=(*others, Times.model_construct())
        )
    )
    assert read_field_array(client)("1").tolist() == [0.0, 1.5]

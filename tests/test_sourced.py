"""A `SourcedArray` follows its source through selections, projections and `like`. No server."""

from collections.abc import Sequence
from types import SimpleNamespace
from typing import Any, cast

import dask.array as da
import numpy as np
import pytest

from mikro import AxisSelection, Mikro, SourcedArray, dataset_arrays
from mikro.api.schema import (
    ArrayLens,
    CreateDerivedArrayDatasetMutation,
    LensDerivedFromInput,
    ValueRelation,
)
from mikro.sourced import sourced_from
from mikro.traits import DatasetTrait, Lensable

VALUES = np.random.default_rng(0).integers(0, 1000, (3, 40, 8, 6))


class Lens(Lensable):
    """A lens over the fake dataset."""

    def __init__(
        self, id: str, dataset: DatasetTrait, slices: Sequence[SimpleNamespace] = ()
    ) -> None:
        self.id, self.dataset, self.slices = id, dataset, slices
        self.axis_names, self.shape = Dataset.axis_names, Dataset.shape


class Dataset(DatasetTrait):
    """A (c, z, y, x) dataset in memory that records the lenses it is asked for."""

    id = "1"
    axis_names = ("c", "z", "y", "x")
    shape = VALUES.shape

    def __init__(self) -> None:
        self.asked: list[dict[str, AxisSelection]] = []

    @property
    def data(self) -> da.Array:
        return da.from_array(VALUES)

    def lens(self, mikro: object = None, **selections: AxisSelection) -> ArrayLens:
        self.asked.append(selections)
        return cast("ArrayLens", Lens("made", self))


@pytest.fixture(autouse=True)
def no_client(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("mikro.sourced.reader_of", lambda obj, mikro=None: mikro)


def edge_of(array: SourcedArray) -> tuple[str, str, Any]:
    """The transform's kind, the axes it keeps and what became of the values."""
    edge = array.derive()
    assert isinstance(edge, LensDerivedFromInput)
    sent = edge.model_dump(mode="json")
    parts = sent["transform"].get("parts") or [{}]
    return (
        sent["transform"]["kind"],
        "".join(parts[0].get("input_axes") or ()),
        sent["value_relation"],
    )


def test_a_projection_of_a_selection_names_the_slab_it_was_made_from() -> None:
    dataset = Dataset()
    mip = dataset.isel(c=0, z=slice(10, 20)).max("z")
    np.testing.assert_array_equal(mip, VALUES[0, 10:20].max(0))
    assert dataset.asked == []  # nothing is made until it is derived from
    assert edge_of(mip) == ("BY_DIMENSION", "yx", "TRANSFORMED")
    assert dataset.asked == [{"c": slice(0, 1, 1), "z": slice(10, 20, 1)}]
    assert [a.name for a in mip.axes()] == ["y", "x"]


def test_selections_compose_and_index_as_numpy_does() -> None:
    dataset = Dataset()
    array = dataset.isel()[1, 10:30:2][3:, ..., -1]
    np.testing.assert_array_equal(array, VALUES[1, 10:30:2][3:, ..., -1])
    array.lens()
    assert dataset.asked == [
        {"c": slice(1, 2, 1), "z": slice(16, 30, 2), "x": slice(5, 6, 1)}
    ]
    with pytest.raises(ValueError, match="backwards"):
        dataset.isel(z=slice(None, None, -1))
    with pytest.raises(IndexError):
        dataset.isel(c=3)


def test_a_sourced_from_a_lens_is_cut_within_it_and_names_that_lens_when_whole() -> (
    None
):
    dataset = Dataset()
    cut = SimpleNamespace
    slices = [
        cut(axis="c", start=2, stop=3, step=None),
        cut(axis="z", start=10, stop=30, step=None),
    ]
    lens = Lens("mine", dataset, slices)
    assert lens.isel().lens() is lens
    assert edge_of(lens.isel()) == ("IDENTITY", "", "IDENTICAL")
    lens.isel(z=slice(5, 10)).lens()
    assert dataset.asked == [{"c": slice(2, 3, 1), "z": slice(15, 20, 1)}]


def test_a_position_is_the_nearest_index_and_a_range_includes_both_ends() -> None:
    dataset = Dataset()
    array = sourced_from(dataset)
    array._read.source.positions = {
        "z": ("z", np.arange(40) * 0.1),
        "x": ("x", -np.arange(6.0)),
    }
    assert array.isel(z=slice(10, 40)).sel(z=1.52).isel(c=0)._read.ranges["z"] == range(
        15, 16
    )
    assert array.sel(z=slice(0.1, 0.3))._read.ranges["z"] == range(1, 4)
    assert array.sel(x=slice(-4, -2))._read.ranges["x"] == range(2, 5)
    with pytest.raises(KeyError):
        array.sel(z=9.0)
    with pytest.raises(ValueError, match="no position"):
        array.sel(c=0.0)


def test_numpy_reductions_are_followed_and_its_other_functions_give_a_plain_array() -> (
    None
):
    array = Dataset().isel(c=0)
    projected = np.max(array, axis=0)
    assert isinstance(projected, SourcedArray) and projected.dims == ("y", "x")
    assert float(np.mean(array)) == pytest.approx(VALUES[0].mean())
    assert type(np.sqrt(array)) is np.ndarray
    with pytest.raises(TypeError):
        _ = array * 2  # pyright: ignore[reportOperatorIssue]


def test_a_result_is_declared_on_the_pixels_it_was_computed_from() -> None:
    dataset = Dataset()
    plane = dataset.isel(z=3)
    values = np.asarray(plane)
    assert edge_of(plane.like(values * 2, "TRANSFORMED"))[1:] == ("cyx", "TRANSFORMED")
    labels = plane.like(values.argmax(0), ValueRelation.CATEGORIZED, dims=("y", "x"))
    assert edge_of(labels) == ("BY_DIMENSION", "yx", "CATEGORIZED")
    assert dataset.asked == [{"z": slice(3, 4, 1)}] * 2
    with pytest.raises(ValueError, match="dims="):
        plane.like(values[0], "TRANSFORMED")


@pytest.mark.asyncio
async def test_an_upload_reads_its_axes_and_its_source_off_the_array(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    sent: list[dict[str, Any]] = []

    def execute(
        self: Mikro,
        operation: type[CreateDerivedArrayDatasetMutation],
        variables: dict[str, object],
        task: object = None,
    ) -> SimpleNamespace:
        sent.append(self._serialize(operation, variables)["input"])
        return SimpleNamespace(create_derived_array_dataset=None)

    async def aexecute(self: Mikro, *args: Any, **kwargs: Any) -> Any:  # noqa: ANN401
        return execute(self, *args, **kwargs)

    monkeypatch.setattr(Mikro, "execute", execute)
    monkeypatch.setattr(Mikro, "aexecute", aexecute)
    mikro = Mikro.model_construct()
    dataset = Dataset()
    mip = Lens("mine", dataset).isel().max("z")

    mikro.create_derived_array_dataset(data=mip, key="mip")
    await mikro.acreate_derived_array_dataset(data=mip, key="mip")
    mikro.create_derived_array_dataset(data=mip, key="mip", judged_from=[])
    for one in sent[:2]:
        assert [a["name"] for a in one["axes"]] == ["c", "y", "x"]
        assert [d["lens"] for d in one["derivedFrom"]] == ["mine"]
    assert "derivedFrom" not in sent[2]
    with pytest.raises(TypeError, match="axes="):
        mikro.create_derived_array_dataset(data=np.zeros(3), key="mip")  # pyright: ignore


def test_a_pyramid_keeps_the_source_and_needs_no_xarray(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def missing() -> None:
        raise AssertionError("xarray was asked for")

    monkeypatch.setattr("mikro.scalars._require_xarray", missing)
    data, scales = dataset_arrays(Dataset().isel(c=0).max("z"), levels=2)
    assert isinstance(data, SourcedArray) and data.dims == ("y", "x")
    assert scales[0].array.dims == ("y", "x")

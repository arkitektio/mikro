"""A `GridArray` follows its source through selections and projections. No server."""

from collections.abc import Sequence
from types import SimpleNamespace
from typing import Any

import dask.array as da
import numpy as np
import pytest

from mikro import GridArray, dataset_arrays
from mikro.api.schema import LensDerivedFromInput
from mikro.grid import grid_of
from mikro.traits import DatasetTrait, Lensable

VALUES = np.random.default_rng(0).integers(0, 1000, (3, 40, 8, 6))


class Lens(Lensable):
    """A lens over the fake dataset."""

    def __init__(
        self, id: str, dataset: DatasetTrait, slices: Sequence[SimpleNamespace] = ()
    ) -> None:
        self.id, self.dataset, self.slices = id, dataset, slices


class Dataset(DatasetTrait):
    """A (c, z, y, x) dataset in memory that records the lenses it is asked for."""

    id = "1"
    axis_names = ("c", "z", "y", "x")
    shape = VALUES.shape
    data = da.from_array(VALUES)

    def __init__(self) -> None:
        self.asked: list[dict[str, slice]] = []

    def lens(self, mikro: object = None, **selections: slice) -> Lens:
        self.asked.append(selections)
        return Lens("made", self)


@pytest.fixture(autouse=True)
def no_client(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("mikro.grid.reader_of", lambda obj, mikro=None: mikro)


def edge_of(grid: GridArray) -> tuple[str, str, Any]:
    """The transform's kind, the axes it keeps and what became of the values."""
    edge = grid.derive()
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
    grid = dataset.isel()[1, 10:30:2][3:, ..., -1]
    np.testing.assert_array_equal(grid, VALUES[1, 10:30:2][3:, ..., -1])
    grid.lens()
    assert dataset.asked == [
        {"c": slice(1, 2, 1), "z": slice(16, 30, 2), "x": slice(5, 6, 1)}
    ]
    with pytest.raises(ValueError, match="backwards"):
        dataset.isel(z=slice(None, None, -1))
    with pytest.raises(IndexError):
        dataset.isel(c=3)


def test_a_grid_of_a_lens_is_cut_within_it_and_names_that_lens_when_whole() -> None:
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
    grid = grid_of(dataset)
    grid._source.positions = {
        "z": ("z", np.arange(40) * 0.1),
        "x": ("x", -np.arange(6.0)),
    }
    assert grid.isel(z=slice(10, 40)).sel(z=1.52).isel(c=0)._ranges["z"] == range(
        15, 16
    )
    assert grid.sel(z=slice(0.1, 0.3))._ranges["z"] == range(1, 4)
    assert grid.sel(x=slice(-4, -2))._ranges["x"] == range(2, 5)
    with pytest.raises(KeyError):
        grid.sel(z=9.0)
    with pytest.raises(ValueError, match="no position"):
        grid.sel(c=0.0)


def test_numpy_reductions_are_followed_and_everything_else_gives_a_plain_array() -> (
    None
):
    grid = Dataset().isel(c=0)
    projected = np.max(grid, axis=0)
    assert isinstance(projected, GridArray) and projected.dims == ("y", "x")
    assert float(np.mean(grid)) == pytest.approx(VALUES[0].mean())
    for plain in (grid * 2, 1 - grid, grid > 5, np.asarray(grid), grid[grid.data > 5]):
        assert not isinstance(plain, GridArray)
    np.testing.assert_array_equal(grid * 2, VALUES[0] * 2)


def test_what_a_model_made_goes_back_on_the_grid() -> None:
    dataset = Dataset()
    grid = dataset.isel(z=3)
    labels = grid.like(np.zeros((8, 6), int), ("y", "x"), "CATEGORIZED")
    assert edge_of(labels) == ("BY_DIMENSION", "yx", "CATEGORIZED")
    assert dataset.asked == [{"z": slice(3, 4, 1)}]
    with pytest.raises(ValueError, match="not on this grid"):
        grid.like(np.zeros((6, 8)), ("y", "x"))


def test_a_pyramid_of_a_grid_needs_no_xarray(monkeypatch: pytest.MonkeyPatch) -> None:
    def missing() -> None:
        raise AssertionError("xarray was asked for")

    monkeypatch.setattr("mikro.scalars._require_xarray", missing)
    data, scales = dataset_arrays(Dataset().isel(c=0).max("z").compute(), levels=2)
    assert data.dims == ("y", "x")
    assert scales[0].array.dims == ("y", "x")

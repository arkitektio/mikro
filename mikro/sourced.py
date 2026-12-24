"""An array that remembers which part of a dataset it was read from.

What ``dataset.isel(...)`` and ``lens.isel(...)`` hand back. Slicing it and projecting it
(``max("z")``) keep the source. It does no other processing: compute with any library, and
:meth:`SourcedArray.like` declares the result on the same pixels. Uploading either needs
neither axes nor a ``derived_from``.
"""

from __future__ import annotations

import operator
from collections.abc import Callable, Hashable, Sequence
from dataclasses import dataclass, field, replace
from types import EllipsisType
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeAlias,
    cast,
    overload,
)

import numpy as np
from numpy.typing import ArrayLike, NDArray
from rath.turms.utils import get_attributes_or_error

from mikro.client import reader_of
from mikro.io.scheduling import compute_numpy
from mikro.scalars import _require_xarray, axis_name

if TYPE_CHECKING:
    import dask.array as da
    import xarray as xr

    from mikro.api.schema import ArrayLens, AxisInput, DerivedFromInput, ValueRelation
    from mikro.mikro import MikroReader
    from mikro.traits import DatasetTrait, Lensable, ValueRelationName

IndexSelection: TypeAlias = int | slice | Sequence[int]
"""An index (drops the axis), a slice, or one index in a list (keeps the axis)."""

PositionSelection: TypeAlias = float | slice
"""A position (the nearest index, drops the axis), or a slice of positions, both ends in."""

AxisLike: TypeAlias = int | str
"""An axis by its position or its name."""

Key: TypeAlias = "int | slice | EllipsisType"
"""A key that keeps the source."""


@dataclass
class _Source:
    """What an array was read from; shared by everything cut from it."""

    dataset: DatasetTrait
    lens: Lensable | None
    #: The axes and extents of the whole dataset, and the part of it `lens` keeps.
    extents: dict[str, int]
    start: dict[str, range]
    #: Physical coordinate name -> its pixel axis and its position per index.
    positions: dict[str, tuple[str, np.ndarray]] = field(default_factory=dict)

    @property
    def id(self) -> str:
        """The dataset's id."""
        return str(get_attributes_or_error(self.dataset, "id"))

    def load_positions(self, mikro: MikroReader | None) -> dict[str, Any]:
        if not self.positions:
            from mikro.io.xarray import read_field_array, route_coords

            client = reader_of(self.lens or self.dataset, mikro)
            scale = self.dataset.scales(level=0, mikro=client).level(0)
            if scale.coordinate_system is None:
                raise ValueError("The dataset's level 0 names no coordinate system")
            routes = client.get_scale_routes(scale.coordinate_system.id).voxel_sizes
            canonical = next((r for r in routes if r.canonical), None)
            if canonical is None:
                raise ValueError(
                    "This dataset has no physical space, so nothing can be selected by "
                    "position: calibrate it, or select by index with isel()"
                )
            # A coordinate along several axes (a rotated grid) has no index to look up.
            self.positions = {
                name: (on[0], np.asarray(values, dtype=float))
                for name, (on, values, _) in route_coords(
                    scale, canonical, read_field_array(client)
                ).items()
                if len(on) == 1
            }
        return self.positions


@dataclass(frozen=True)
class _Read:
    """One selection that was read: of every source axis what was kept, dropped ones too."""

    source: _Source
    ranges: dict[str, range]

    @property
    def slices(self) -> dict[str, slice]:
        """What to cut the dataset to, for a lens over this."""
        return {
            name: slice(kept.start, kept.stop, kept.step)
            for name, kept in self.ranges.items()
            if kept != range(self.source.extents[name])
        }

    @property
    def own_lens(self) -> ArrayLens | None:
        """The lens it was read through, when it was read whole."""
        if self.source.lens is None or self.ranges != self.source.start:
            return None
        return cast("ArrayLens", self.source.lens)

    def lens(self, mikro: MikroReader | None) -> ArrayLens:
        source = self.source
        client = reader_of(source.lens or source.dataset, mikro)
        return self.own_lens or source.dataset.lens(client, **self.slices)

    async def alens(self, mikro: MikroReader) -> ArrayLens:
        from mikro.api.schema import SliceInput

        if self.own_lens is not None:
            return self.own_lens
        if not self.slices:
            whole = (await mikro.aget_full_lens(self.source.id)).full_lens
            if whole is not None:
                return whole
        return await mikro.acreate_lens(
            dataset=self.source.id,
            slices=[
                SliceInput(axis=name, start=cut.start, stop=cut.stop, step=cut.step)
                for name, cut in self.slices.items()
            ],
        )


def _within(positions: np.ndarray, wanted: PositionSelection, name: str) -> int | slice:
    """The index, or the slice of indices, that `wanted` names among `positions`."""
    # Half a voxel is as far as a position still belongs to an index.
    spacing = float(np.abs(np.diff(positions)).max()) if len(positions) > 1 else 0.0
    if not isinstance(wanted, slice):
        index = int(np.abs(positions - wanted).argmin())
        if len(positions) > 1 and abs(positions[index] - wanted) > spacing * 0.500001:
            raise KeyError(
                f"{name}={wanted} is outside the data, which runs from "
                f"{positions.min()} to {positions.max()}"
            )
        return index
    # An end written as 0.3 means the voxel at 0.1 * 3.
    slack = spacing * 1e-6
    kept = np.ones(len(positions), dtype=bool)
    if wanted.start is not None:
        kept &= positions >= wanted.start - slack
    if wanted.stop is not None:
        kept &= positions <= wanted.stop + slack
    found = np.flatnonzero(kept)
    if not len(found):
        raise KeyError(
            f"{name} has no position from {wanted.start} to {wanted.stop}; the data runs "
            f"from {positions.min()} to {positions.max()}"
        )
    if found[-1] - found[0] + 1 != len(found):
        raise ValueError(
            f"{name} does not run one way, so a range of it is not one cut"
        )
    return slice(int(found[0]), int(found[-1]) + 1, wanted.step)


class SourcedArray:
    """A lazy array with named axes that knows which part of a dataset it was read from."""

    def __init__(
        self,
        data: Any,  # noqa: ANN401 -- numpy or dask
        dims: Sequence[str],
        read: _Read,
        value_relation: ValueRelationName = "IDENTICAL",
    ) -> None:
        """Made by ``isel``; `read` is the selection it was computed from."""
        self.data = data
        self.dims = tuple(dims)
        self.value_relation: ValueRelationName = value_relation
        self._read = read

    @property
    def shape(self) -> tuple[int, ...]:
        """The extent of each axis."""
        return tuple(int(n) for n in self.data.shape)

    @property
    def sizes(self) -> dict[str, int]:
        """Axis name -> extent."""
        return dict(zip(self.dims, self.shape, strict=True))

    @property
    def ndim(self) -> int:
        """The number of axes."""
        return len(self.dims)

    @property
    def dtype(self) -> np.dtype[Any]:
        """The dtype of the values."""
        return self.data.dtype

    def __repr__(self) -> str:
        """The axes with their extents, and what was done to the values."""
        axes = ", ".join(f"{name}: {n}" for name, n in self.sizes.items())
        return f"SourcedArray({axes}; {self.dtype}, {self.value_relation})"

    # -- as numpy --------------------------------------------------------------------------

    def __array__(
        self,
        dtype: Any = None,  # noqa: ANN401
        copy: bool | None = None,
    ) -> np.ndarray:
        """The values, computed."""
        if copy is False and not isinstance(self.data, np.ndarray):
            raise ValueError("A lazy array cannot be read without making a copy")
        found = compute_numpy(self.data, dtype)
        return found.copy() if copy and np.shares_memory(found, self.data) else found

    def __len__(self) -> int:
        """The extent of the first axis."""
        if not self.dims:
            raise TypeError("len() of an array without axes")
        return self.shape[0]

    def __float__(self) -> float:
        """The value of an array without axes left."""
        return float(np.asarray(self))

    @overload
    def __getitem__(self, key: Key | tuple[Key, ...]) -> SourcedArray: ...
    @overload
    def __getitem__(self, key: NDArray[Any] | da.Array | list[int]) -> da.Array: ...
    def __getitem__(self, key: Any) -> Any:  # noqa: ANN401
        """Indices, forward slices and ``...`` keep the source; a mask gives a plain array."""
        if isinstance(key, SourcedArray):
            key = key.data
        keys = list(key) if isinstance(key, tuple) else [key]
        at = [i for i, k in enumerate(keys) if k is Ellipsis]
        if len(at) == 1:
            fill = self.ndim - len(keys) + 1
            keys[at[0] : at[0] + 1] = [slice(None)] * fill
        followed = all(
            (isinstance(k, (int, np.integer)) and not isinstance(k, bool))
            or isinstance(k, slice)
            for k in keys
        )
        if not followed:
            return self.data[key]
        if len(keys) > self.ndim:
            raise IndexError(f"{len(keys)} indices for the axes {self.dims}")
        return self.isel(**dict(zip(self.dims, keys, strict=False)))

    # -- selecting -------------------------------------------------------------------------

    def isel(self, **indexers: IndexSelection) -> SourcedArray:
        """Select by index: ``isel(c=0, z=slice(10, 20))``.

        An index drops its axis, ``[0]`` or a slice keeps it.
        """
        self._known(indexers)
        dims: list[str] = []
        cut: list[int | slice] = []
        kept: dict[str, slice | int] = {}
        for name, size in self.sizes.items():
            wanted = indexers.get(name, slice(None))
            if not isinstance(wanted, (int, np.integer, slice)):
                if len(wanted) != 1:
                    raise ValueError(
                        f"{name}={wanted!r}: only one index can be given in a list. A "
                        "selection is one forward slice per axis"
                    )
                index = range(size)[operator.index(wanted[0])]
                wanted = slice(index, index + 1)
            if isinstance(wanted, slice):
                if wanted.step is not None and wanted.step <= 0:
                    raise ValueError(
                        f"{name}={wanted!r} runs backwards. Select forwards and flip the "
                        "array you read"
                    )
                if not range(size)[wanted]:
                    raise IndexError(
                        f"{name}={wanted!r} selects nothing of the {size} along {name}"
                    )
                dims.append(name)
            else:
                if isinstance(wanted, bool):
                    raise TypeError(f"{name}={wanted!r} is not an index")
                wanted = operator.index(wanted)
                if not -size <= wanted < size:
                    raise IndexError(
                        f"{name}={wanted} is outside the {size} along {name}"
                    )
            cut.append(wanted)
            kept[name] = wanted

        ranges = dict(self._read.ranges)
        for name, wanted in kept.items():
            found = ranges[name][wanted]
            ranges[name] = range(found, found + 1) if isinstance(found, int) else found
        return SourcedArray(
            self.data[tuple(cut)],
            dims,
            replace(self._read, ranges=ranges),
            self.value_relation,
        )

    def sel(
        self, mikro: MikroReader | None = None, **indexers: PositionSelection
    ) -> SourcedArray:
        """Select by physical position: ``sel(z=5.0)``, ``sel(z=slice(2.0, 5.0))``.

        Positions are in the units of the dataset's canonical physical space, the ones
        ``to_xarray`` shows. One position is the nearest index and drops the axis; a slice
        includes both ends.
        """
        read = self._read
        found = read.source.load_positions(mikro)
        by_index: dict[str, IndexSelection] = {}
        for name, wanted in indexers.items():
            if name not in found:
                raise ValueError(
                    f"{name!r} has no position per index; there are {sorted(found)}"
                )
            axis, positions = found[name]
            self._known([axis])
            by_index[axis] = _within(positions[read.ranges[axis]], wanted, name)
        return self.isel(**by_index)

    def squeeze(
        self, axis: AxisLike | Sequence[AxisLike] | None = None
    ) -> SourcedArray:
        """Drop the axes of extent 1, or the ones named."""
        names = (
            [n for n, size in self.sizes.items() if size == 1]
            if axis is None
            else self._names(axis)
        )
        for name in names:
            if self.sizes[name] != 1:
                raise ValueError(f"{name!r} has extent {self.sizes[name]}, not 1")
        return self.isel(**dict.fromkeys(names, 0))

    def transpose(self, *axes: AxisLike) -> SourcedArray:
        """The axes in another order; reversed when none is given."""
        names = self._names(axes) if axes else list(reversed(self.dims))
        if sorted(names) != sorted(self.dims):
            raise ValueError(f"transpose needs every axis of {self.dims}, got {names}")
        order = [self.dims.index(name) for name in names]
        return self._on(self.data.transpose(order), names)

    # -- reducing --------------------------------------------------------------------------

    def max(
        self, axis: AxisLike | Sequence[AxisLike] | None = None, out: None = None
    ) -> SourcedArray:
        """The maximum along `axis`, which is dropped: ``max("z")`` is a projection."""
        return self._reduce("max", axis, out)

    def min(
        self, axis: AxisLike | Sequence[AxisLike] | None = None, out: None = None
    ) -> SourcedArray:
        """The minimum along `axis`, which is dropped."""
        return self._reduce("min", axis, out)

    def mean(
        self,
        axis: AxisLike | Sequence[AxisLike] | None = None,
        dtype: Any = None,  # noqa: ANN401
        out: None = None,
    ) -> SourcedArray:
        """The mean along `axis`, which is dropped."""
        return self._reduce("mean", axis, out, dtype=dtype)

    def sum(
        self,
        axis: AxisLike | Sequence[AxisLike] | None = None,
        dtype: Any = None,  # noqa: ANN401
        out: None = None,
    ) -> SourcedArray:
        """The sum along `axis`, which is dropped."""
        return self._reduce("sum", axis, out, dtype=dtype)

    def std(
        self,
        axis: AxisLike | Sequence[AxisLike] | None = None,
        dtype: Any = None,  # noqa: ANN401
        out: None = None,
        ddof: int = 0,
    ) -> SourcedArray:
        """The standard deviation along `axis`, which is dropped."""
        return self._reduce("std", axis, out, dtype=dtype, ddof=ddof)

    # -- declaring and deriving --------------------------------------------------------------

    def compute(self) -> SourcedArray:
        """The same, with its values read into memory."""
        return self.with_data(compute_numpy(self.data))

    def like(
        self,
        data: ArrayLike | da.Array,
        value_relation: ValueRelation | ValueRelationName,
        dims: Sequence[AxisLike] | None = None,
    ) -> SourcedArray:
        """What was computed from this, on the same pixels: ``plane.like(mask, "CATEGORIZED")``.

        `value_relation` says what became of the values. `dims` names the axes `data` has, in
        its order, when it has not all of them: labels made from every channel are
        ``image.like(labels, "CATEGORIZED", dims=("y", "x"))``. The shape is checked; that
        each value belongs to the pixel it is at is yours to know.
        """
        names = self.dims if dims is None else self._names(dims)
        if isinstance(data, SourcedArray):
            data = data.data
        values: Any = data if hasattr(data, "shape") else np.asarray(data)
        expected = tuple(self.sizes[name] for name in names)
        if tuple(values.shape) != expected:
            raise ValueError(
                f"The result has shape {tuple(values.shape)}, but these pixels are {expected} "
                f"along {tuple(names)}. If it lost axes, name the ones it has with dims="
            )
        relation = getattr(value_relation, "value", value_relation)
        return self._on(values, names, cast("ValueRelationName", relation))

    def with_data(self, data: Any) -> SourcedArray:  # noqa: ANN401
        """The same values held another way (in memory, in a scratch store)."""
        return self._on(data, self.dims)

    def lens(self, mikro: MikroReader | None = None) -> ArrayLens:
        """The lens over what was read of the dataset, dropped axes included."""
        return self._read.lens(mikro)

    def derive(self, mikro: MikroReader | None = None) -> DerivedFromInput:
        """The ``derived_from`` entry that places data on these pixels; makes the lens it names."""
        self._placeable()
        return self._edge(self.lens(mikro))

    async def aderive(self, mikro: MikroReader) -> DerivedFromInput:
        """`derive`, without blocking."""
        self._placeable()
        return self._edge(await self._read.alens(mikro))

    def axes(self) -> list[AxisInput]:
        """The ``axes`` of a dataset made of this, their types carried from the source."""
        source = self._read.source
        return (source.lens or source.dataset).carried_axes(self.dims)

    def to_xarray(
        self, with_coords: bool = True, mikro: MikroReader | None = None
    ) -> xr.DataArray:
        """As an ``xarray.DataArray``, with the position of each index unless `with_coords` is off."""
        xr_ = _require_xarray()
        read = self._read
        coords = {
            name: (axis, positions[read.ranges[axis]])
            for name, (axis, positions) in (
                read.source.load_positions(mikro) if with_coords else {}
            ).items()
            if axis in self.dims
        }
        return xr_.DataArray(self.data, dims=self.dims, coords=coords)

    # -- helpers ---------------------------------------------------------------------------

    def _known(self, names: Sequence[str] | dict[str, Any]) -> None:
        unknown = [name for name in names if name not in self.dims]
        if unknown:
            raise ValueError(f"No axis {unknown} here; there are {list(self.dims)}")

    def _names(self, axis: AxisLike | Sequence[AxisLike]) -> list[str]:
        given = [axis] if isinstance(axis, (int, str)) else list(axis)
        names = [
            self.dims[a] if isinstance(a, int) else axis_name(cast(Hashable, a))
            for a in given
        ]
        self._known(names)
        if len(set(names)) != len(names):
            raise ValueError(f"An axis is named twice in {names}")
        return names

    def _placeable(self) -> None:
        if not self.dims:
            raise ValueError(
                "No axis is left to place: derive from the lens with kind='UNMAPPABLE'"
            )

    def _edge(self, lens: ArrayLens) -> DerivedFromInput:
        if self.dims == tuple(self._read.source.extents):
            return lens.derive_identity(value_relation=self.value_relation)
        return lens.derive_projection(
            list(self.dims), value_relation=self.value_relation
        )

    def _on(
        self,
        data: Any,  # noqa: ANN401
        dims: Sequence[str],
        value_relation: ValueRelationName | None = None,
    ) -> SourcedArray:
        return SourcedArray(
            data,
            dims,
            self._read,
            value_relation or self.value_relation,
        )

    def _reduce(
        self,
        how: Literal["max", "min", "mean", "sum", "std"],
        axis: AxisLike | Sequence[AxisLike] | None,
        out: None,
        **options: Any,  # noqa: ANN401
    ) -> SourcedArray:
        if out is not None:
            raise TypeError("A SourcedArray cannot reduce into out=")
        gone = list(self.dims) if axis is None else self._names(axis)
        reduce: Callable[..., Any] = getattr(self.data, how)
        data = reduce(axis=tuple(self.dims.index(name) for name in gone), **options)
        # The largest of some labels is still a label; their mean is not.
        kept = how in ("max", "min") and self.value_relation != "IDENTICAL"
        return self._on(
            data,
            [name for name in self.dims if name not in gone],
            self.value_relation if kept else "TRANSFORMED",
        )


def sourced_from(dataset: DatasetTrait, lens: Lensable | None = None) -> SourcedArray:
    """The whole of `dataset`, or of the `lens` over it."""
    whole = dataset.data
    names = cast("Sequence[str]", get_attributes_or_error(dataset, "axis_names"))
    dims = tuple(names)
    if len(dims) != whole.ndim:
        raise ValueError(
            f"The dataset names the axes {dims}, but its array has shape {whole.shape}"
        )
    extents = {name: int(n) for name, n in zip(dims, whole.shape, strict=True)}
    start = {name: range(n) for name, n in extents.items()}
    if lens is not None:
        for cut in lens._lens_slices():
            start[cut.axis] = start[cut.axis][slice(cut.start, cut.stop, cut.step)]
        whole = lens.data
    return SourcedArray(
        whole, dims, _Read(_Source(dataset, lens, extents, start), start)
    )


__all__ = ["AxisLike", "SourcedArray", "IndexSelection", "PositionSelection"]

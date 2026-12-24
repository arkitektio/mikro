"""An array that remembers where in a dataset each of its axes was read from.

What ``dataset.isel(...)`` and ``lens.isel(...)`` hand back. Slicing and reducing it keep
track of the source, so data computed from it is placed without its transform being
written by hand (:meth:`GridArray.derive`). Whatever the class does not follow (numpy
arithmetic, masks, scipy) answers with a plain array; :meth:`GridArray.like` puts such a
result back on the grid.
"""

from __future__ import annotations

import operator
from collections.abc import Callable, Hashable, Sequence
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any, Literal, TypeAlias, cast

import numpy as np
from numpy.lib.mixins import NDArrayOperatorsMixin
from rath.turms.utils import get_attributes_or_error

from mikro.client import reader_of
from mikro.io.scheduling import compute_numpy
from mikro.scalars import _require_xarray, axis_name

if TYPE_CHECKING:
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


@dataclass
class _Source:
    """What a grid was read from; shared by everything cut from it."""

    dataset: DatasetTrait
    lens: Lensable | None
    #: The axes and extents of the whole dataset, and the part of it `lens` keeps.
    extents: dict[str, int]
    start: dict[str, range]
    #: Physical coordinate name -> its pixel axis and its position per index.
    positions: dict[str, tuple[str, np.ndarray]] = field(default_factory=dict)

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


class GridArray(NDArrayOperatorsMixin):
    """A lazy array with named axes that knows which part of a dataset it was read from."""

    def __init__(
        self,
        data: Any,  # noqa: ANN401 -- numpy or dask
        dims: Sequence[str],
        source: _Source,
        ranges: dict[str, range],
        value_relation: ValueRelationName = "IDENTICAL",
    ) -> None:
        """Made by ``isel``; `ranges` holds what was read of every source axis, dropped ones too."""
        self.data = data
        self.dims = tuple(dims)
        self.value_relation: ValueRelationName = value_relation
        self._source = source
        self._ranges = ranges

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
        return f"GridArray({axes}; {self.dtype}, {self.value_relation})"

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

    def __array_ufunc__(
        self,
        ufunc: np.ufunc,
        method: str,
        *inputs: Any,  # noqa: ANN401
        **kwargs: Any,  # noqa: ANN401
    ) -> Any:  # noqa: ANN401
        """Elementwise maths, as a plain array: its source is not followed."""
        plain = [i.data if isinstance(i, GridArray) else i for i in inputs]
        return getattr(ufunc, method)(*plain, **kwargs)

    def __len__(self) -> int:
        """The extent of the first axis."""
        if not self.dims:
            raise TypeError("len() of an array without axes")
        return self.shape[0]

    def __float__(self) -> float:
        """The value of an array without axes left."""
        return float(np.asarray(self))

    def __getitem__(self, key: Any) -> Any:  # noqa: ANN401
        """Indices, forward slices and ``...`` stay on the grid; any other key gives a plain array."""
        keys = list(key) if isinstance(key, tuple) else [key]
        at = [i for i, k in enumerate(keys) if k is Ellipsis]
        if len(at) == 1:
            fill = self.ndim - len(keys) + 1
            keys[at[0] : at[0] + 1] = [slice(None)] * fill
        followed = all(
            (isinstance(k, (int, np.integer)) and not isinstance(k, bool))
            or (isinstance(k, slice) and (k.step is None or k.step > 0))
            for k in keys
        )
        if not followed:
            return self.data[key]
        if len(keys) > self.ndim:
            raise IndexError(f"{len(keys)} indices for the axes {self.dims}")
        return self.isel(**dict(zip(self.dims, keys, strict=False)))

    # -- selecting -------------------------------------------------------------------------

    def isel(self, **indexers: IndexSelection) -> GridArray:
        """Select by index: ``isel(c=0, z=slice(10, 20))``.

        An index drops its axis, ``[0]`` or a slice keeps it.
        """
        self._known(indexers)
        dims: list[str] = []
        cut: list[int | slice] = []
        ranges = dict(self._ranges)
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
                kept = ranges[name][wanted]
                if not kept:
                    raise IndexError(
                        f"{name}={wanted!r} selects nothing of the {size} along {name}"
                    )
                dims.append(name)
                cut.append(wanted)
            else:
                if isinstance(wanted, bool):
                    raise TypeError(f"{name}={wanted!r} is not an index")
                wanted = operator.index(wanted)
                if not -size <= wanted < size:
                    raise IndexError(
                        f"{name}={wanted} is outside the {size} along {name}"
                    )
                position = ranges[name][wanted]
                kept = range(position, position + 1)
                cut.append(wanted)
            ranges[name] = kept
        return GridArray(
            self.data[tuple(cut)], dims, self._source, ranges, self.value_relation
        )

    def sel(
        self, mikro: MikroReader | None = None, **indexers: PositionSelection
    ) -> GridArray:
        """Select by physical position: ``sel(z=5.0)``, ``sel(z=slice(2.0, 5.0))``.

        Positions are in the units of the dataset's canonical physical space, the ones
        ``to_xarray`` shows. One position is the nearest index and drops the axis; a slice
        includes both ends.
        """
        found = self._source.load_positions(mikro)
        by_index: dict[str, IndexSelection] = {}
        for name, wanted in indexers.items():
            if name not in found:
                raise ValueError(
                    f"{name!r} has no position per index; there are {sorted(found)}"
                )
            axis, positions = found[name]
            self._known([axis])
            by_index[axis] = _within(positions[self._ranges[axis]], wanted, name)
        return self.isel(**by_index)

    def squeeze(self, axis: AxisLike | Sequence[AxisLike] | None = None) -> GridArray:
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

    def transpose(self, *axes: AxisLike) -> GridArray:
        """The axes in another order; reversed when none is given."""
        names = self._names(axes) if axes else list(reversed(self.dims))
        if sorted(names) != sorted(self.dims):
            raise ValueError(f"transpose needs every axis of {self.dims}, got {names}")
        order = [self.dims.index(name) for name in names]
        return self._on(self.data.transpose(order), names)

    # -- reducing --------------------------------------------------------------------------

    def max(
        self, axis: AxisLike | Sequence[AxisLike] | None = None, out: None = None
    ) -> GridArray:
        """The maximum along `axis`, which is dropped: ``max("z")`` is a projection."""
        return self._reduce("max", axis, out)

    def min(
        self, axis: AxisLike | Sequence[AxisLike] | None = None, out: None = None
    ) -> GridArray:
        """The minimum along `axis`, which is dropped."""
        return self._reduce("min", axis, out)

    def mean(
        self,
        axis: AxisLike | Sequence[AxisLike] | None = None,
        dtype: Any = None,  # noqa: ANN401
        out: None = None,
    ) -> GridArray:
        """The mean along `axis`, which is dropped."""
        return self._reduce("mean", axis, out, dtype=dtype)

    def sum(
        self,
        axis: AxisLike | Sequence[AxisLike] | None = None,
        dtype: Any = None,  # noqa: ANN401
        out: None = None,
    ) -> GridArray:
        """The sum along `axis`, which is dropped."""
        return self._reduce("sum", axis, out, dtype=dtype)

    def std(
        self,
        axis: AxisLike | Sequence[AxisLike] | None = None,
        dtype: Any = None,  # noqa: ANN401
        out: None = None,
        ddof: int = 0,
    ) -> GridArray:
        """The standard deviation along `axis`, which is dropped."""
        return self._reduce("std", axis, out, dtype=dtype, ddof=ddof)

    # -- reading and deriving --------------------------------------------------------------

    def compute(self) -> GridArray:
        """The same, with its values read into memory."""
        return self._on(compute_numpy(self.data), self.dims)

    def like(
        self,
        data: Any,  # noqa: ANN401 -- numpy, dask or a list
        dims: Sequence[AxisLike] | None = None,
        value_relation: ValueRelation | ValueRelationName = "TRANSFORMED",
    ) -> GridArray:
        """New values on this grid: what a model or a filter computed from it.

        `dims` names the axes `data` still has, in its order, when it has not all of them:
        labels made from every channel are ``like(labels, ("y", "x"), "CATEGORIZED")``.
        """
        if not hasattr(data, "shape"):
            data = np.asarray(data)
        names = list(self.dims) if dims is None else self._names(dims)
        expected = tuple(self.sizes[name] for name in names)
        if tuple(data.shape) != expected:
            raise ValueError(
                f"An array of shape {tuple(data.shape)} is not on this grid, which is "
                f"{expected} along {tuple(names)}"
            )
        relation = cast(
            "ValueRelationName", getattr(value_relation, "value", value_relation)
        )
        return self._on(data, names, relation)

    def lens(self, mikro: MikroReader | None = None) -> ArrayLens:
        """The lens over what was read of the dataset, dropped axes included."""
        source = self._source
        if source.lens is not None and self._ranges == source.start:
            return cast("ArrayLens", source.lens)
        return source.dataset.lens(
            reader_of(source.lens or source.dataset, mikro),
            **{
                name: slice(kept.start, kept.stop, kept.step)
                for name, kept in self._ranges.items()
                if kept != range(source.extents[name])
            },
        )

    def derive(
        self,
        value_relation: ValueRelation | ValueRelationName | None = None,
        mikro: MikroReader | None = None,
    ) -> DerivedFromInput:
        """The ``derived_from`` entry that places data on this grid; makes the lens it names."""
        if not self.dims:
            raise ValueError(
                "No axis is left to place: derive from the lens with kind='UNMAPPABLE'"
            )
        relation = value_relation or self.value_relation
        lens = self.lens(mikro)
        if self.dims == tuple(self._source.extents):
            return lens.derive_identity(value_relation=relation)
        return lens.derive_projection(list(self.dims), value_relation=relation)

    def axes(self) -> list[AxisInput]:
        """The ``axes`` of a dataset made of this, their types carried from the source."""
        return (self._source.lens or self._source.dataset).carried_axes(self.dims)

    def to_xarray(
        self, with_coords: bool = True, mikro: MikroReader | None = None
    ) -> xr.DataArray:
        """As an ``xarray.DataArray``, with the position of each index unless `with_coords` is off."""
        xr_ = _require_xarray()
        coords = {
            name: (axis, positions[self._ranges[axis]])
            for name, (axis, positions) in (
                self._source.load_positions(mikro) if with_coords else {}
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

    def _on(
        self,
        data: Any,  # noqa: ANN401
        dims: Sequence[str],
        value_relation: ValueRelationName | None = None,
    ) -> GridArray:
        return GridArray(
            data,
            dims,
            self._source,
            self._ranges,
            value_relation or self.value_relation,
        )

    def _reduce(
        self,
        how: Literal["max", "min", "mean", "sum", "std"],
        axis: AxisLike | Sequence[AxisLike] | None,
        out: None,
        **options: Any,  # noqa: ANN401
    ) -> GridArray:
        if out is not None:
            raise TypeError("A GridArray cannot reduce into out=")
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


def grid_of(dataset: DatasetTrait, lens: Lensable | None = None) -> GridArray:
    """The whole of `dataset`, or of the `lens` over it, as a grid."""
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
    return GridArray(whole, dims, _Source(dataset, lens, extents, start), start)


__all__ = ["AxisLike", "GridArray", "IndexSelection", "PositionSelection"]

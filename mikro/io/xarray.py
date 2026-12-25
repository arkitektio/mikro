"""Pyramid levels as labelled arrays.

Coordinates are built here, from the route the server picks to the first physical space a
grid reaches (`CoordinateSystem.voxelSizes`, the `canonical` one): its affine parts and its
FIELD parts (a times array), which the server never reads. Anchors add measured values as
extra coordinates.
"""

from __future__ import annotations

import datetime
import fnmatch
import re
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any, overload

import numpy as np

from mikro.client import reader_of
from mikro.io.scheduling import compute_numpy
from mikro.scalars import micro_sign

if TYPE_CHECKING:
    import xarray as xr
    from typing_extensions import TypeIs

    from mikro.api.schema import AnchorState, DataArrayFilter, Scale, ScaleRoute
    from mikro.mikro import MikroReader

#: Reads one value off an anchor; None (or an attribute of a missing spoke) is "nothing here".
AnchorExtractor = Callable[["AnchorState"], Any]
#: Paths (`"microscope.stage.z"`), `{name: path or extractor}`, or a sequence mixing both.
AnchorSpec = (
    str
    | Mapping[str, str | AnchorExtractor]
    | Iterable[str | Mapping[str, str | AnchorExtractor]]
)

_DATASET = "_mikro_dataset"  # set on a scale by `Scales`; not a field
#: Spokes that hold a state: a path skips the `.state` in between, except to a field of the
#: spoke itself (`microscope.light_path`, `em.wavelength`).
_STATED = {"microscope", "rig", "mr", "ct", "em"}
#: What `[selector]` matches a list item by, first one the item has.
_KEYS = ("element", "edge", "label", "name", "id", "axis")
#: Not a spoke: what `channelLabelling` computes per channel.
LABELLING = {"fluorophore", "shows"}
_SEGMENT = re.compile(r"^(?P<name>[A-Za-z_][\w-]*)(?:\[(?P<select>[^\]]+)\])?$")


def _snake(name: str) -> str:
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def _setting_value(setting: Any) -> Any:  # noqa: ANN401
    for slot in ("quantity", "number", "text", "flag"):
        value = getattr(setting, slot, None)
        if value is not None:
            return value
    return None


def _step(value: Any, name: str, path: str) -> Any:  # noqa: ANN401
    """One segment: a field, a key of a dict, or a named setting of whatever carries `settings`."""
    if isinstance(value, Mapping):
        return value.get(name)
    fields = getattr(type(value), "model_fields", None)
    attr = _snake(name)
    if fields is None or attr in fields:
        return getattr(value, attr, None)
    settings = getattr(value, "settings", None)
    if settings is not None:
        return next((_setting_value(s) for s in settings if s.name == name), None)
    raise ValueError(
        f"{path!r}: {type(value).__name__} has no {name!r}; it has {sorted(fields)}"
    )


def _select(items: Any, pattern: str, path: str) -> Any:  # noqa: ANN401
    """The one item of a list whose id-ish field matches `pattern` (a glob); None if none does."""
    matched = [
        item
        for item in items
        if any(
            fnmatch.fnmatchcase(str(getattr(item, key)), pattern)
            for key in _KEYS
            if getattr(item, key, None) is not None
        )
    ]
    if len(matched) > 1:
        raise ValueError(f"{path!r}: [{pattern}] matches several items; name one")
    return matched[0] if matched else None


def path_extractor(path: str) -> AnchorExtractor:
    """Reads `path` off an anchor: `spoke.field[selector].field...`, e.g. `microscope.elements[laser-405].power`."""
    segments = []
    for raw in path.split("."):
        match = _SEGMENT.match(raw)
        if match is None:
            raise ValueError(f"{path!r}: cannot read segment {raw!r}")
        segments.append((match["name"], match["select"]))

    def extract(anchor: Any) -> Any:  # noqa: ANN401
        value = anchor
        for index, (name, select) in enumerate(segments):
            value = _step(value, name, path)
            if value is not None and index == 0 and _snake(name) in _STATED:
                own = getattr(type(value), "model_fields", {})
                if len(segments) == 1 or _snake(segments[1][0]) not in own:
                    value = value.state
            if value is not None and select is not None:
                value = _select(value, select, path)
            if value is None:
                return None
        if getattr(type(value), "model_fields", None) is not None or isinstance(
            value, (list, tuple)
        ):
            raise ValueError(
                f"{path!r} ends at a {type(value).__name__}; name one of its fields"
            )
        return value

    return extract


def _is_one(anchors: AnchorSpec) -> TypeIs[str | Mapping[str, str | AnchorExtractor]]:
    """One path or one `{name: path or extractor}`, not a sequence of them."""
    return isinstance(anchors, (str, Mapping))


def _items(anchors: AnchorSpec) -> list[str | Mapping[str, str | AnchorExtractor]]:
    return [anchors] if _is_one(anchors) else list(anchors)


def _named(anchors: AnchorSpec) -> dict[str, str | AnchorExtractor]:
    named: dict[str, str | AnchorExtractor] = {}
    for item in _items(anchors):
        named.update(item if isinstance(item, Mapping) else {item: item})
    return named


def labelling_wanted(anchors: AnchorSpec) -> dict[str, str]:
    """`{name: fluorophore|shows}` for the `labelling.*` paths."""
    found = {}
    for name, how in _named(anchors).items():
        if isinstance(how, str) and how.startswith("labelling."):
            leaf = how.removeprefix("labelling.")
            if leaf not in LABELLING:
                raise ValueError(f"{how!r}: labelling computes {sorted(LABELLING)}")
            found[name] = leaf
    return found


def extractors(anchors: AnchorSpec) -> dict[str, AnchorExtractor]:
    """`anchors` as `{coordinate name: extractor}`; a path names its coordinate. `labelling.*` is read apart."""
    return {
        name: path_extractor(how) if isinstance(how, str) else how
        for name, how in _named(anchors).items()
        if not (isinstance(how, str) and how.startswith("labelling."))
    }


class Scales(Sequence["Scale"]):
    """Pyramid levels, finest first, fetched on first use."""

    def __init__(
        self, mikro: MikroReader, filters: DataArrayFilter, dataset: str | None = None
    ) -> None:
        self._mikro, self._filters, self._dataset = mikro, filters, dataset
        self._items: tuple[Scale, ...] | None = None

    def _load(self) -> tuple[Scale, ...]:
        if self._items is None:
            items = self._mikro.list_scales(filters=self._filters)
            for item in items:
                object.__setattr__(
                    item, _DATASET, self._dataset
                )  # frozen models; as rath binds its origin
            self._items = items
        return self._items

    @overload
    def __getitem__(self, index: int) -> Scale: ...
    @overload
    def __getitem__(self, index: slice) -> tuple[Scale, ...]: ...
    def __getitem__(self, index: int | slice) -> Scale | tuple[Scale, ...]:
        return self._load()[index]

    def __len__(self) -> int:
        return len(self._load())

    def __iter__(self) -> Iterator[Scale]:
        return iter(self._load())

    def level(self, level: int) -> Scale:
        """The scale at `level`."""
        for scale in self:
            if scale.level == level:
                return scale
        raise ValueError(f"No level {level}; there are {[s.level for s in self]}")


def scales(
    mikro: MikroReader,
    dataset: Any = None,  # noqa: ANN401 -- an ID or anything with `.id`
    *,
    level: int | None = None,
    filters: DataArrayFilter | None = None,
) -> Scales:
    """Pyramid levels matching `filters` (and `dataset`, `level`), fetched on first use."""
    from mikro.api.schema import DataArrayFilter, IntFilterLookup

    dataset_id = getattr(dataset, "id", dataset)
    base = filters.model_dump(exclude_unset=True) if filters is not None else {}
    if dataset_id is not None:
        base["dataset"] = str(dataset_id)
    if level is not None:
        base["level"] = IntFilterLookup(exact=level)
    return Scales(
        mikro, DataArrayFilter(**base), None if dataset_id is None else str(dataset_id)
    )


# -- coordinates from the route ------------------------------------------------------------


@dataclass
class _Form:
    """One axis' position: `const + sum(terms[j][i_j])`, each term a 1-D array over source axis j."""

    const: float = 0.0
    terms: dict[int, np.ndarray] = field(default_factory=dict)

    def plus(self, other: _Form, factor: float) -> None:
        self.const += factor * other.const
        for j, values in other.terms.items():
            self.terms[j] = self.terms.get(j, 0.0) + factor * values


def _axes(system: Any) -> list[Any]:  # noqa: ANN401
    return sorted(system.axes, key=lambda a: a.order)


def route_coords(
    scale: Scale, route: ScaleRoute, read_field: Callable[[str], np.ndarray]
) -> dict[str, tuple[tuple[str, ...], Any, dict[str, str]]]:
    """`{name: (dims, values, attrs)}` for every physical axis the route reaches from `scale`'s grid."""
    from mikro.api.schema import ScaleRouteRouteBaseCatchAll
    from mikro.traits import (
        PathStep,
        _edge_axis_map,
        _normalize_kind,
        _pass_through_factor,
    )

    dims = [a.name for a in _axes(scale.coordinate_system)]
    forms = {
        name: _Form(terms={j: np.arange(n, dtype=float)})
        for j, (name, n) in enumerate(zip(dims, scale.shape, strict=True))
    }

    for edge in route.route:
        if isinstance(edge, ScaleRouteRouteBaseCatchAll):
            raise ValueError(
                f"The route crosses a {edge.typename}, a kind of edge this client "
                "does not know"
            )
        affine = _edge_axis_map(PathStep(edge, False))
        stepped: dict[str, _Form] = {}
        for out_axis, row in zip(affine.output_axes, affine.matrix[:-1], strict=False):
            form = _Form(const=float(row[-1]))
            for in_axis, factor in zip(affine.input_axes, row[:-1], strict=False):
                if factor == 0.0:
                    continue
                if in_axis not in forms:
                    break  # read from an axis the path let go of
                form.plus(forms[in_axis], float(factor))
            else:
                stepped[out_axis] = form
        out_units = {a.name: a.unit for a in edge.output.axes}
        for part in getattr(edge, "parts", ()) or ():
            if (
                _normalize_kind(part.kind) != "FIELD"
                or part.field is None
                or part.field.dereference
            ):
                continue
            if part.field.values != "SCALAR" or len(part.input_axes) != 1:
                raise NotImplementedError(
                    f"Edge {edge.id} reads a {part.field.values} field over {list(part.input_axes)}: only 1-D scalar fields (a times array) build coordinates yet"
                )
            read = forms.get(part.input_axes[0])
            if read is None:
                continue
            if len(read.terms) > 1:
                raise NotImplementedError(
                    f"Edge {edge.id} reads its field along a rotated axis"
                )
            values = read_field(str(part.field.field.id))
            factor = _pass_through_factor(
                part.field.unit, out_units.get(part.output_axes[0])
            )
            if factor is None:
                raise ValueError(
                    f"Edge {edge.id}'s field is in {part.field.unit}, which {part.output_axes[0]!r} cannot be read in"
                )
            samples = np.arange(len(values), dtype=float)
            ((j, along),) = read.terms.items() if read.terms else ((None, None),)
            position = read.const + (along if along is not None else 0.0)
            looked = np.interp(position, samples, values) * factor
            stepped[part.output_axes[0]] = (
                _Form(terms={j: np.asarray(looked, dtype=float)})
                if j is not None
                else _Form(const=float(looked))
            )
        forms = stepped

    coords: dict[str, tuple[tuple[str, ...], Any, dict[str, str]]] = {}
    for axis in _axes(route.system):
        form = forms.get(axis.name)
        if form is None:
            continue
        attrs = {"units": str(axis.unit)} if axis.unit else {}
        attrs["axis_type"] = str(getattr(axis.type, "value", axis.type))
        own = sorted(form.terms)
        if not own:
            coords[axis.name] = ((), form.const, attrs)
            continue
        on = tuple(dims[j] for j in own)
        name = (
            axis.name
            if (len(own) == 1 and axis.name == on[0]) or axis.name not in dims
            else f"{axis.name}_physical"
        )
        if len(own) == 1:
            coords[name] = (on, form.const + form.terms[own[0]], attrs)
            continue
        import dask.array as da  # a rotated grid: N-D, so built lazily

        total: Any = form.const
        for k, j in enumerate(own):
            shape = [1] * len(own)
            shape[k] = len(form.terms[j])
            total = total + da.from_array(form.terms[j]).reshape(shape)
        coords[name] = (on, total, attrs)
    return coords


def read_field_array(mikro: MikroReader) -> Callable[[str], np.ndarray]:
    """Reads the 1-D array living in a field part's system, once per system."""
    from mikro.api.schema import ArrayDataset

    seen: dict[str, np.ndarray] = {}

    def read(system: str) -> np.ndarray:
        if system not in seen:
            arrays = [
                resident
                for resident in mikro.get_field_array(system).residents
                if isinstance(resident, ArrayDataset)
            ]
            if not arrays:
                raise ValueError(
                    f"No dataset lives in field system {system}, so its values cannot be read"
                )
            seen[system] = compute_numpy(arrays[0].data, dtype=float).ravel()
        return seen[system]

    return read


# -- anchors as coordinates ----------------------------------------------------------------


def _extract(extractor: AnchorExtractor, anchor: AnchorState) -> Any:  # noqa: ANN401
    try:
        return extractor(anchor)
    except AttributeError as error:
        if getattr(error, "obj", object()) is None:
            return None  # the anchor lacks that spoke
        raise


def _utc(value: datetime.datetime) -> datetime.datetime:
    return (
        value.astimezone(datetime.UTC).replace(tzinfo=None) if value.tzinfo else value
    )


def _column(values: list[Any]) -> tuple[np.ndarray, dict[str, str]]:
    """Values as one array: datetimes as datetime64, quantities as floats in the first one's unit."""
    first = next((v for v in values if v is not None), None)
    if isinstance(first, datetime.datetime):
        return np.array(
            [
                np.datetime64(_utc(v), "ns") if v is not None else np.datetime64("NaT")
                for v in values
            ]
        ), {}
    if first is not None and hasattr(first, "quantity"):
        unit = first.quantity.units
        return np.array(
            [np.nan if v is None else v.quantity.to(unit).magnitude for v in values],
            dtype=float,
        ), {"units": micro_sign(f"{unit:~}")}
    if isinstance(first, (int, float)) and not isinstance(first, bool):
        return np.array(
            [np.nan if v is None else float(v) for v in values], dtype=float
        ), {}
    return np.array(values, dtype=object), {}


def anchor_coords(
    anchors: Sequence[AnchorState],
    wanted: Mapping[str, AnchorExtractor],
    dims: Sequence[str],
    shape: Sequence[int],
    factors: Mapping[str, float],
) -> tuple[
    dict[str, tuple[tuple[str, ...], np.ndarray, dict[str, str]]], dict[str, Any]
]:
    """Coordinates (and attrs) from anchors' values.

    A value on `{t: 3}` holds for every other axis at t=3, unless a more specific anchor says
    otherwise; one only on `{}` is an attr. Anchors index level 0, so one on an axis this
    level downsamples has no single position here and is left out.
    """
    coords: dict[str, tuple[tuple[str, ...], np.ndarray, dict[str, str]]] = {}
    attrs: dict[str, Any] = {}
    for name, extractor in wanted.items():
        found = [
            (dict(anchor.coordinates or {}), value)
            for anchor in anchors
            if (value := _extract(extractor, anchor)) is not None
        ]
        pinned = [(where, value) for where, value in found if where]
        if not pinned:
            if found:
                attrs[name] = found[0][1]
            continue
        on = tuple(d for d in dims if any(d in where for where, _ in pinned))
        if any(factors.get(d, 1.0) != 1.0 for d in on) or any(
            axis not in dims for where, _ in pinned for axis in where
        ):
            attrs.setdefault("mikro_dropped_anchors", []).append(name)
            continue
        sizes = [shape[dims.index(d)] for d in on]
        cells: list[Any] = [None] * int(np.prod(sizes))
        base = next((value for where, value in found if not where), None)
        if base is not None:
            cells = [base] * len(cells)
        for where, value in sorted(pinned, key=lambda item: len(item[0])):
            ranges = [
                [int(where[d])] if d in where else range(n)
                for d, n in zip(on, sizes, strict=True)
            ]
            for index in np.ndindex(*[len(r) for r in ranges]):
                position = [ranges[k][i] for k, i in enumerate(index)]
                if all(0 <= p < n for p, n in zip(position, sizes, strict=True)):
                    cells[int(np.ravel_multi_index(position, sizes))] = value
        values, units = _column(cells)
        coords[name] = (on, values.reshape(sizes), units)
    return coords, attrs


def labelling_coords(
    mikro: MikroReader,
    dataset: str,
    wanted: Mapping[str, str],
    dims: Sequence[str],
    shape: Sequence[int],
) -> dict[str, tuple[tuple[str, ...], np.ndarray, dict[str, str]]]:
    """`wanted` (`fluorophore`, `shows`) along `c`, by kind label; a channel the server cannot tell stays None."""
    if "c" not in dims or not wanted:
        return {}
    count = shape[dims.index("c")]
    leaves: dict[str, list[str | None]] = {leaf: [None] * count for leaf in LABELLING}
    for channel in mikro.get_channel_dyes(dataset).channels:
        if channel.index is None or not 0 <= channel.index < count:
            continue
        leaves["fluorophore"][channel.index] = (
            " / ".join(f.kind.label for f in channel.fluorophores) or None
        )
        leaves["shows"][channel.index] = (
            ", ".join(s.kind.label for s in channel.shows) or None
        )
    return {
        name: (("c",), np.array(leaves[leaf], dtype=object), {})
        for name, leaf in wanted.items()
    }


def all_anchors(mikro: MikroReader, dataset: str) -> tuple[AnchorState, ...]:
    """Every anchor of `dataset`, page by page."""
    from rath.scalars import ID

    from mikro.api.schema import (
        CoordinateAnchorFilter,
        IDFilterLookup,
        OffsetPaginationInput,
    )

    found: list[AnchorState] = []
    while True:
        page = mikro.get_anchor_states(
            filters=CoordinateAnchorFilter(dataset=IDFilterLookup(exact=ID(dataset))),
            pagination=OffsetPaginationInput(offset=len(found), limit=1000),
        )
        found.extend(page)
        if len(page) < 1000:
            return tuple(found)


# -- assembly ------------------------------------------------------------------------------


def scale_to_xarray(
    scale: Scale,
    *,
    with_coords: bool = True,
    anchors: AnchorSpec = (),
    dataset: str | None = None,
    mikro: MikroReader | None = None,
    fetched_anchors: Sequence[AnchorState] | None = None,
) -> xr.DataArray:
    """`scale` as an ``xarray.DataArray``; see `DataArrayTrait.to_xarray`."""
    from mikro.scalars import _require_xarray

    xr_ = _require_xarray()
    client = reader_of(scale, mikro)
    if scale.coordinate_system is None:
        raise ValueError(
            "This scale was fetched without its coordinateSystem, so its axes cannot be named"
        )
    dims = [a.name for a in _axes(scale.coordinate_system)]
    coords: dict[str, Any] = {}
    attrs: dict[str, Any] = {"mikro_scale": str(scale.id), "level": scale.level}

    if with_coords:
        routes = client.get_scale_routes(scale.coordinate_system.id).voxel_sizes
        canonical = next((r for r in routes if r.canonical), None)
        if canonical is not None:
            for name, (on, values, coord_attrs) in route_coords(
                scale, canonical, read_field_array(client)
            ).items():
                coords[name] = xr_.Variable(on, values, attrs=coord_attrs)
            attrs["space"] = canonical.system.name
            attrs["mikro_space"] = str(canonical.system.id)

    wanted = extractors(anchors)
    labelled = labelling_wanted(anchors)
    owner = dataset or getattr(scale, _DATASET, None)
    if (wanted or labelled) and owner is None and fetched_anchors is None:
        raise ValueError(
            "This scale does not know its dataset: pass dataset=, or get it from dataset.scales()"
        )
    if labelled and owner is not None:
        for name, (on, values, coord_attrs) in labelling_coords(
            client, owner, labelled, dims, scale.shape
        ).items():
            coords[name] = xr_.Variable(on, values, attrs=coord_attrs)
    if wanted:
        found: Sequence[AnchorState]
        if fetched_anchors is not None:
            found = fetched_anchors
        elif owner is not None:
            found = all_anchors(client, owner)
        else:  # refused above, before anything was fetched
            raise ValueError(
                "This scale does not know its dataset: pass dataset=, or get it from dataset.scales()"
            )
        factors = {f.axis: f.factor for f in scale.relative_scale or ()}
        extra, extra_attrs = anchor_coords(found, wanted, dims, scale.shape, factors)
        for name, (on, values, coord_attrs) in extra.items():
            coords[name] = xr_.Variable(on, values, attrs=coord_attrs)
        attrs.update(extra_attrs)

    return xr_.DataArray(scale.data, dims=dims, coords=coords, attrs=attrs, name="data")

"""Label boxes: a table of BOUND columns keyed by a mask, and cropping to one label with it."""

from collections.abc import Sequence
from typing import TYPE_CHECKING

import numpy as np

if TYPE_CHECKING:
    import dask.array as da

    from mikro.api.schema import ArrayDataset, ArrayLens, ColumnInput, TableDataset
    from mikro.mikro import Mikro, MikroReader


def label_boxes(
    labels: "np.ndarray | da.Array", axes: Sequence[str], background: int = 0
) -> dict[str, np.ndarray]:
    """Every label's box in ``labels`` (numpy or dask), block by block: ``{"label", "<axis>_min", "<axis>_max"}``.

    MIN is inclusive, MAX exclusive, in the array's voxels.
    """
    blocks = _blocks(labels)
    found: list[tuple[np.ndarray, np.ndarray, np.ndarray]] = []
    for offset, block in blocks:
        block = np.asarray(block)
        flat = block.ravel()
        where = np.flatnonzero(flat != background)
        if where.size == 0:
            continue
        ids, inverse = np.unique(flat[where], return_inverse=True)
        coords = np.unravel_index(where, block.shape)
        lows = np.empty((len(ids), block.ndim), dtype=np.int64)
        highs = np.empty((len(ids), block.ndim), dtype=np.int64)
        for k in range(block.ndim):
            column = coords[k].astype(np.int64) + offset[k]
            lows[:, k] = np.iinfo(np.int64).max
            highs[:, k] = -1
            np.minimum.at(lows[:, k], inverse, column)
            np.maximum.at(highs[:, k], inverse, column)
        found.append((ids, lows, highs))
    if not found:
        empty = np.empty(0, dtype=np.int64)
        return {
            "label": empty,
            **{f"{a}_{s}": empty for a in axes for s in ("min", "max")},
        }
    ids = np.concatenate([f[0] for f in found])
    lows = np.concatenate([f[1] for f in found])
    highs = np.concatenate([f[2] for f in found])
    unique, inverse = np.unique(ids, return_inverse=True)
    low = np.full((len(unique), lows.shape[1]), np.iinfo(np.int64).max, dtype=np.int64)
    high = np.full((len(unique), lows.shape[1]), -1, dtype=np.int64)
    np.minimum.at(low, inverse, lows)
    np.maximum.at(high, inverse, highs)
    out = {"label": unique.astype(np.int64)}
    for k, axis in enumerate(axes):
        out[f"{axis}_min"] = low[:, k]
        out[f"{axis}_max"] = high[:, k] + 1
    return out


def _blocks(
    labels: "np.ndarray | da.Array",
) -> "list[tuple[tuple[int, ...], np.ndarray | da.Array]]":
    chunks = getattr(labels, "chunks", None)
    if isinstance(labels, np.ndarray) or not chunks or not isinstance(chunks[0], tuple):
        return [((0,) * labels.ndim, labels)]
    starts = [np.concatenate([[0], np.cumsum(c)[:-1]]) for c in chunks]
    # dask defines `blocks` as an untyped property that basedpyright does not see on the
    # `da.Array` it resolves; it is there on every dask array.
    blocks = labels.blocks  # pyright: ignore[reportAttributeAccessIssue]
    return [
        (tuple(int(starts[k][i]) for k, i in enumerate(index)), blocks[index])
        for index in np.ndindex(*labels.numblocks)
    ]


def box_columns(
    mask_id: str, axes: Sequence[str], key: str = "label"
) -> "list[ColumnInput]":
    """The declarations for :func:`label_boxes`' columns: the key identified by the mask, BOUND pairs."""
    from mikro.api.schema import (
        AxisType,
        BoundSide,
        ColumnBoundsInput,
        ColumnInput,
        ColumnRole,
        DatasetIdentifiesInput,
    )

    return [
        ColumnInput(
            name=key,
            role=ColumnRole.COORDINATE,
            axis_type=AxisType.INDEX,
            identified_by=(
                DatasetIdentifiesInput(
                    kind="DATASET", dataset=mask_id, name="label -> box"
                ),
            ),
        ),
        *(
            ColumnInput(
                name=f"{axis}_{side.value.lower()}",
                role=ColumnRole.BOUND,
                bounds=ColumnBoundsInput(axis=axis, side=side),
            )
            for axis in axes
            for side in (BoundSide.MIN, BoundSide.MAX)
        ),
    ]


def create_box_table(
    mask: "ArrayDataset",
    mikro: "Mikro | None" = None,
    name: str | None = None,
    folder: str | None = None,
) -> "TableDataset":
    """Compute every label's box in ``mask`` and upload it as a BOXED table keyed by the mask."""
    import pandas as pd

    from mikro.traits import client_of

    axes = list(mask.axis_names)
    boxes = label_boxes(mask.data, axes)
    client = client_of(mask, mikro)
    return client.create_table_dataset(
        name=name or f"{mask.name} boxes",
        data=pd.DataFrame(boxes),
        folder=folder,
        columns=box_columns(str(mask.id), axes),
    )


def bound_columns(table: "TableDataset") -> dict[str, tuple[str, str]]:
    """``{axis: (min column, max column)}`` from a table's BOUND declarations."""
    sides: dict[str, dict[str, str]] = {}
    for column in table.columns:
        if column.role == "BOUND" and column.bounds is not None:
            sides.setdefault(column.bounds.axis, {})[str(column.bounds.side.value)] = (
                column.name
            )
    return {
        axis: (s["MIN"], s["MAX"])
        for axis, s in sides.items()
        if "MIN" in s and "MAX" in s
    }


def _key(table: "TableDataset") -> str:
    coordinates = [c for c in table.columns if c.role == "COORDINATE"]
    if len(coordinates) == 1:
        return coordinates[0].name
    ids = [c.name for c in table.columns if c.role == "ID"]
    if not ids:
        raise ValueError(f"'{table.name}' has no row key to look a label up by")
    return ids[0]


def box(table: "TableDataset", label: int) -> dict[str, tuple[int, int]]:
    """One label's box: ``{axis: (min, max)}``, MAX exclusive."""
    pairs = bound_columns(table)
    if not pairs:
        raise ValueError(f"'{table.name}' declares no BOUND columns")
    select = ", ".join(f'"{low}", "{high}"' for low, high in pairs.values())
    rows = (
        table.data.filter(f'"{_key(table)}" = {int(label)}').project(select).fetchall()
    )
    if not rows:
        raise KeyError(f"'{table.name}' has no box for label {label}")
    values = rows[0]
    return {
        axis: (int(values[2 * k]), int(values[2 * k + 1]))
        for k, axis in enumerate(pairs)
    }


def crop(
    dataset: "ArrayDataset",
    table: "TableDataset",
    label: int,
    pad: int = 0,
    mikro: "MikroReader | None" = None,
) -> "ArrayLens":
    """The lens of ``dataset`` cut to ``label``'s box (padded, clipped to the grid).

    ``dataset`` is the mask or any dataset on the same grid (the image it segments).
    """
    shape = dict(zip(dataset.axis_names, dataset.shape, strict=True))
    windows = {}
    for axis, (low, high) in box(table, label).items():
        if axis not in shape:
            continue
        windows[axis] = (max(0, low - pad), min(shape[axis], high + pad))
    return dataset.lens(mikro, **windows)

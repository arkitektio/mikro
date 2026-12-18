"""A table with a PARENT column is a tree; the server never walks it, so callers do."""

from collections import defaultdict
from collections.abc import Iterable
from typing import Any

#: A row's key in a tree table: its INDEX coordinate (an int) or its ID column (text).
RowKey = str | int


def _key_and_parent(table: Any) -> tuple[str, str]:  # noqa: ANN401
    columns = table.columns
    parents = [c.name for c in columns if c.role == "PARENT"]
    if not parents:
        raise ValueError(f"'{table.name}' declares no PARENT column: it is not a tree")
    coordinates = [c for c in columns if c.role == "COORDINATE"]
    if len(coordinates) == 1 and coordinates[0].axis_type == "INDEX":
        return coordinates[0].name, parents[0]
    ids = [c.name for c in columns if c.role == "ID"]
    if not ids:
        raise ValueError(f"'{table.name}' declares no row key for its PARENT column")
    return ids[0], parents[0]


def parent_map(table: Any) -> dict[RowKey, RowKey | None]:  # noqa: ANN401
    """Every row's key to its parent's (None for a root), read from the table's Parquet."""
    key, parent = _key_and_parent(table)
    rows = table.data.project(f'"{key}", "{parent}"').fetchall()
    return {k: p for k, p in rows}


def subtree(table: Any, keys: RowKey | Iterable[RowKey]) -> list[RowKey]:  # noqa: ANN401
    """``keys`` and every row below them: what "CA1 or below" means to `claimedDatasets`."""
    start: list[RowKey] = [keys] if isinstance(keys, str | int) else list(keys)
    children: dict[RowKey, list[RowKey]] = defaultdict(list)
    for k, p in parent_map(table).items():
        if p is not None:
            children[p].append(k)
    found, stack = set(start), list(start)
    while stack:
        for child in children[stack.pop()]:
            if child not in found:
                found.add(child)
                stack.append(child)
    return sorted(found)


def ancestors(table: Any, key: RowKey) -> list[RowKey]:  # noqa: ANN401
    """The rows above ``key``, nearest first."""
    parents = parent_map(table)
    chain: list[RowKey] = []
    current = parents.get(key)
    while current is not None and current not in chain:
        chain.append(current)
        current = parents.get(current)
    return chain

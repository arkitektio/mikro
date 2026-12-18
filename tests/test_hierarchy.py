from types import SimpleNamespace

import duckdb

from mikro.hierarchy import ancestors, subtree


def _table(rows: list[tuple], key_role: str = "COORDINATE") -> SimpleNamespace:
    con = duckdb.connect()
    con.execute("CREATE TABLE t (k VARCHAR, parent VARCHAR)")
    con.executemany("INSERT INTO t VALUES (?, ?)", rows)
    return SimpleNamespace(
        name="t",
        columns=[
            SimpleNamespace(name="k", role=key_role, axis_type=None),
            SimpleNamespace(name="parent", role="PARENT", axis_type=None),
        ],
        data=con.table("t"),
    )


def test_a_subtree_is_the_rows_below_by_any_key_type() -> None:
    table = _table(
        [("HPF", None), ("CA1", "HPF"), ("CA1sp", "CA1"), ("CA3", "HPF")], key_role="ID"
    )
    assert subtree(table, "CA1") == ["CA1", "CA1sp"]
    assert subtree(table, ["CA1", "CA3"]) == ["CA1", "CA1sp", "CA3"]
    assert ancestors(table, "CA1sp") == ["CA1", "HPF"]

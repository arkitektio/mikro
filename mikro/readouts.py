"""Fill a readout's TABLE columns: run the plans the server made over the tables they read.

The server plans (which table, which statement, which unit factors) and never reads Parquet;
this runs the plan's own SQL, as Orkestrator does in the browser.
"""

import dataclasses
from typing import TYPE_CHECKING

from koil import unkoil

from mikro.io.download import aget_table_credentials_and_endpoint
from mikro.io.duckdb_io import create_duckdb_s3_connection

if TYPE_CHECKING:
    from mikro.api.schema import ReadoutCellPlan, ReadoutRowPlan
    from mikro.mikro import MikroReader


@dataclasses.dataclass
class PlannedValue:
    """One TABLE column's value, in the plan's unit; `code` when it is text, not a number."""

    value: float | None
    unit: str | None
    code: str | None
    warnings: list[str] = dataclasses.field(default_factory=list)


@dataclasses.dataclass
class PlannedRow:
    """One row of the table: its key, each measure's value."""

    key: str | None
    values: dict[str, PlannedValue]


async def _records(mikro: "MikroReader", store: str, sql: str) -> list[dict]:
    credentials, endpoint = await aget_table_credentials_and_endpoint(mikro, store)
    con = create_duckdb_s3_connection(
        endpoint, credentials, mikro.datalayer.certificates
    )
    try:
        cursor = con.execute(sql, [f"s3://{credentials.bucket}/{credentials.key}"])
        names = [d[0] for d in cursor.description]
        return [dict(zip(names, row, strict=True)) for row in cursor.fetchall()]
    finally:
        con.close()


async def arun_cell_plan(mikro: "MikroReader", plan: "ReadoutCellPlan") -> PlannedValue:
    """One member's TABLE column down its own path: its table made one value."""
    (record,) = await _records(mikro, plan.store, plan.sql)
    n = record.get("n") or 0
    warnings = ["Its table has no rows"] if n == 0 else []
    aggregate = plan.aggregate.value
    if aggregate == "ONLY" and n > 1:
        warnings.append(f"{n} rows of `{plan.column}` where it takes one: aggregate it")
    raw, text = record.get("v0"), record.get("c0")
    value = None
    if raw is not None:
        value = float(raw) if aggregate == "COUNT" else float(raw) * plan.factor
    return PlannedValue(
        value=value,
        unit=plan.unit,
        code=None if value is not None else text,
        warnings=warnings,
    )


def run_cell_plan(mikro: "MikroReader", plan: "ReadoutCellPlan") -> PlannedValue:
    """One member's TABLE column down its own path: its table made one value."""
    return unkoil(arun_cell_plan, mikro, plan)


async def arun_plan(mikro: "MikroReader", plan: "ReadoutRowPlan") -> list[PlannedRow]:
    """The plan's rows: one per row of the table its path ends at."""
    records = await _records(mikro, plan.store, plan.sql)
    out = []
    for record in records:
        values = {}
        for index, column in enumerate(plan.columns):
            raw, text = record.get(f"v{index}"), record.get(f"c{index}")
            value = None if raw is None else float(raw) * column.factor
            values[column.measure] = PlannedValue(
                value=value,
                unit=column.unit,
                code=None if value is not None else text,
            )
        out.append(PlannedRow(key=record.get("k"), values=values))
    return out


def run_plan(mikro: "MikroReader", plan: "ReadoutRowPlan") -> list[PlannedRow]:
    """The plan's rows: one per row of the table its path ends at."""
    return unkoil(arun_plan, mikro, plan)

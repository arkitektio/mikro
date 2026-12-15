"""Fill a readout's TABLE columns: run a row's plan over the table its path ends at.

The server plans (which table, which statement, which unit factors) and never reads Parquet;
this runs the plan's own SQL, as Orkestrator does in the browser.
"""

import dataclasses
from typing import TYPE_CHECKING

from koil import unkoil

from mikro.io.download import aget_table_credentials_and_endpoint
from mikro.io.duckdb_io import create_duckdb_s3_connection

if TYPE_CHECKING:
    from mikro.api.schema import ReadoutRowPlan
    from mikro.mikro import Mikro


@dataclasses.dataclass
class PlannedValue:
    """One TABLE column's value, in the plan's unit; `code` when it is text, not a number."""

    value: float | None
    unit: str | None
    code: str | None


@dataclasses.dataclass
class PlannedRow:
    """One result row: the instance key (INSTANCE grain), each measure's value, and warnings."""

    key: str | None
    values: dict[str, PlannedValue]
    warnings: list[str]


async def arun_plan(mikro: "Mikro", plan: "ReadoutRowPlan") -> list[PlannedRow]:
    """The plan's rows: one for MEMBER grain, one per row of the table for INSTANCE."""
    credentials, endpoint = await aget_table_credentials_and_endpoint(mikro, plan.store)
    con = create_duckdb_s3_connection(
        endpoint, credentials, mikro.datalayer.certificates
    )
    try:
        cursor = con.execute(plan.sql, [f"s3://{credentials.bucket}/{credentials.key}"])
        names = [d[0] for d in cursor.description]
        records = [dict(zip(names, row, strict=True)) for row in cursor.fetchall()]
    finally:
        con.close()
    member = plan.grain.value == "MEMBER"
    out = []
    for record in records:
        warnings = []
        n = record.get("n", 1) or 0
        if member and n == 0:
            warnings.append("The table has no rows")
        values = {}
        for index, column in enumerate(plan.columns):
            raw, text = record.get(f"v{index}"), record.get(f"c{index}")
            aggregate = column.aggregate.value
            if member and aggregate == "ONLY" and n > 1:
                warnings.append(
                    f"`{column.column}`: {n} rows where it takes one: aggregate it"
                )
            value = None
            if raw is not None:
                value = (
                    float(raw) if aggregate == "COUNT" else float(raw) * column.factor
                )
            values[column.measure] = PlannedValue(
                value=value,
                unit=column.unit,
                code=None if value is not None else text,
            )
        out.append(PlannedRow(key=record.get("k"), values=values, warnings=warnings))
    return out


def run_plan(mikro: "Mikro", plan: "ReadoutRowPlan") -> list[PlannedRow]:
    """The plan's rows: one for MEMBER grain, one per row of the table for INSTANCE."""
    return unkoil(arun_plan, mikro, plan)

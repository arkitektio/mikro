"""Fill a readout's TABLE cells: run each cell's plan over its table's Parquet.

The server plans a TABLE cell (which table, which statement, which unit factor) and never
reads Parquet; this runs the plan's own SQL, as Orkestrator does in the browser.
"""

from typing import TYPE_CHECKING

from koil import unkoil

from mikro.io.download import aget_table_credentials_and_endpoint
from mikro.io.duckdb_io import create_duckdb_s3_connection

if TYPE_CHECKING:
    from mikro.api.schema import ReadoutPlan
    from mikro.mikro import Mikro


async def arun_plan(
    mikro: "Mikro", plan: "ReadoutPlan"
) -> tuple[float | None, str | None, list[str]]:
    """`(value, code, warnings)` of one planned cell, the value in the plan's unit."""
    credentials, endpoint = await aget_table_credentials_and_endpoint(mikro, plan.store)
    con = create_duckdb_s3_connection(
        endpoint, credentials, mikro.datalayer.certificates
    )
    try:
        row = con.execute(
            plan.sql,
            [f"s3://{credentials.bucket}/{credentials.key}", *plan.params],
        ).fetchone()
    finally:
        con.close()
    value, code, n = row if row else (None, None, 0)
    warnings = []
    if plan.aggregate.value == "ONLY" and n > 1:
        warnings.append(f"{n} rows where it takes one: filter the rows, or aggregate")
    elif n == 0:
        warnings.append("No rows to read")
    if value is not None and plan.aggregate.value != "COUNT":
        value = float(value) * plan.factor
    return value, code if value is None else None, warnings


def run_plan(
    mikro: "Mikro", plan: "ReadoutPlan"
) -> tuple[float | None, str | None, list[str]]:
    """`(value, code, warnings)` of one planned cell, the value in the plan's unit."""
    return unkoil(arun_plan, mikro, plan)

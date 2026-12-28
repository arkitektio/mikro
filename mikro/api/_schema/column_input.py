from collections.abc import Iterable
from kanne.scalars import Unit, UnitCoercible
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .enums import AxisType, BoundSide, ColumnRole
from .identification_input import IdentificationInput

class ColumnBoundsInput(_DeferredModel):
    """Which side of the row's box a BOUND column holds, along which axis of the mask keying the table"""
    axis: str
    side: BoundSide
    model_config = ConfigDict(frozen=True, extra='forbid')

class ColumnInput(_DeferredModel):
    """One column of the table -- THE one declaration a column gets. **Every column of the Parquet is declared, and the declaration is checked against the file** -- same names, same order, same types -- so a declaration that has drifted from the data is refused rather than stored. That check is the whole reason `name` is here: it is a fact about the file, and stating it is how a caller says which file they think they are describing. `dtype` is **optional** -- the server read every column's type off the Parquet when the upload finished, so it is checked when given and taken from the file when not. Given, it is a **DuckDB** type name (`BIGINT`, `DOUBLE`, `VARCHAR`), not a pandas one where a float64 is a `double`. A non-null `axisType` makes the column an axis of the table's own space; **the axis-typed columns, in this list's (= the file's) order, ARE the space** -- a table has no byte order, its axes are named columns, and an edge wanting a different order states its own `inputAxes`/`outputAxes`. `identifiedBy` says what the values are, for an axis and a data column alike"""
    name: str
    dtype: str | None = None
    role: ColumnRole | None = None
    axis_type: AxisType | None = Field(validation_alias=AliasChoices('axis_type', 'axisType'), serialization_alias='axisType', default=None)
    unit: Unit | None = None
    long_name: str | None = Field(validation_alias=AliasChoices('long_name', 'longName'), serialization_alias='longName', default=None)
    description: str | None = None
    identified_by: Annotated[tuple['IdentificationInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('identified_by', 'identifiedBy'), serialization_alias='identifiedBy', default=None)
    'Default: []'
    varies_over: tuple[str, ...] | None = Field(validation_alias=AliasChoices('varies_over', 'variesOver'), serialization_alias='variesOver', default=None)
    bounds: ColumnBoundsInput | None = None

    @_signature_only
    def __init__(self, *, name: 'str', dtype: 'str | None'=None, role: 'ColumnRole | None'=None, axis_type: 'AxisType | None'=None, unit: 'UnitCoercible | None'=None, long_name: 'str | None'=None, description: 'str | None'=None, identified_by: 'Iterable[IdentificationInput]'=..., varies_over: 'Iterable[str] | None'=None, bounds: 'ColumnBoundsInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .enums import ColumnControl, ColumnRole

class ColumnOptionFilter(_DeferredModel):
    """No documentation"""
    search: str | None = Field(default=None, description="Case-insensitive substring, matched against the column's name, its `longName` and the name of the table it lives in. The same `icontains` the list queries' `search` uses")
    controls: tuple[ColumnControl, ...] | None = Field(default=None, description='Keep only the options admitting these controls: MEASURE for the ones taking a colormap and a range, CATEGORICAL for the ones taking a value set')
    roles: tuple[ColumnRole, ...] | None = Field(default=None, description='Keep only the options whose column declares one of these roles. Finer than `controls`, which groups the roles into the two the pickers actually branch on')
    table: ID | None = Field(default=None, description='Keep only the options whose value is **read from** this table -- the terminal one, not a table the `joinPath` passes through on the way. An option hopping from A into B is kept by `table: B` and dropped by `table: A`')
    direct_only: bool | None = Field(validation_alias=AliasChoices('direct_only', 'directOnly'), serialization_alias='directOnly', default=None, description="Keep only the options whose `joinPath` is empty -- the columns of the tables the collection's ids key directly, with no `references` hop")

    @_signature_only
    def __init__(self, *, search: 'str | None'=None, controls: 'Iterable[ColumnControl] | None'=None, roles: 'Iterable[ColumnRole] | None'=None, table: 'IDCoercible | None'=None, direct_only: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
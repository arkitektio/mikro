from collections.abc import Iterable
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .enums import ColorSourceKind
from .join_step_input import JoinStepInput

class LabelFilterByInput(_DeferredModel):
    """One entry of a label layer's filter picker: draw only the objects whose row in a table this mask's FIELD edge keys into satisfies this rule. Which half applies follows from the column's declared role -- bounds for a measure column, an explicit value set for a categorical one"""
    kind: Annotated[ColorSourceKind | None, GraphQLDefault('COLUMN'), BeforeValidator(_not_null)] = None
    'Default: COLUMN'
    table: ID | None = None
    column: str | None = None
    join_path: Annotated[tuple[JoinStepInput, ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('join_path', 'joinPath'), serialization_alias='joinPath', default=None)
    'Default: []'
    lens: ID | None = None
    min: float | None = None
    max: float | None = None
    values: tuple[str, ...] | None = None
    exclude: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = None
    'Default: False'
    label: str | None = None

    @_signature_only
    def __init__(self, *, kind: 'ColorSourceKind'=..., table: 'IDCoercible | None'=None, column: 'str | None'=None, join_path: 'Iterable[JoinStepInput]'=..., lens: 'IDCoercible | None'=None, min: 'float | None'=None, max: 'float | None'=None, values: 'Iterable[str] | None'=None, exclude: 'bool'=..., label: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
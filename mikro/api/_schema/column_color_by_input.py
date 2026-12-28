from collections.abc import Iterable
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .enums import ColorMap
from .join_step_input import JoinStepInput

class ColumnColorByInput(_DeferredModel):
    """The fields a COLUMN member of a colour picker entry reads. Published for codegen; the wire type is the flat LabelColorByInput / MeshColorByInput / NetworkColorByInput"""
    kind: Literal['COLUMN'] = Field(default='COLUMN')
    colormap: ColorMap | None = None
    min: float | None = None
    max: float | None = None
    label: str | None = None
    table: ID
    column: str
    join_path: Annotated[tuple['JoinStepInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('join_path', 'joinPath'), serialization_alias='joinPath', default=None)
    'Default: []'

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['COLUMN']"='COLUMN', colormap: 'ColorMap | None'=None, min: 'float | None'=None, max: 'float | None'=None, label: 'str | None'=None, table: 'IDCoercible', column: 'str', join_path: 'Iterable[JoinStepInput]'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
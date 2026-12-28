from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .enums import LineageNodeKind

class MeasuredFromInput(_DeferredModel):
    """Data, and whether what was made from it counts too"""
    kind: LineageNodeKind = Field(description='What it is')
    id: ID = Field(description='Its ID')
    via_derived: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('via_derived', 'viaDerived'), serialization_alias='viaDerived', default=None, description='Also what was measured from anything made from it: a deconvolution, a crop, a mask')
    'Also what was measured from anything made from it: a deconvolution, a crop, a mask\nDefault: True'

    @_signature_only
    def __init__(self, *, kind: 'LineageNodeKind', id: 'IDCoercible', via_derived: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
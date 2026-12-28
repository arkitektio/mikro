from collections.abc import Iterable
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .enums import KindCategory, RoleDirection
from .parameter_input import ParameterInput

class RoleInput(_DeferredModel):
    """A role events fill: what goes in (IN), what goes through and carries on (THROUGH) or comes out (OUT), of which kinds, how many, and (OUT, THROUGH) made from which roles"""
    key: str
    direction: RoleDirection | None = None
    kinds: tuple[ID, ...] | None = None
    categories: tuple[KindCategory, ...] | None = None
    tags: tuple[str, ...] | None = None
    min: Annotated[int | None, GraphQLDefault('0'), BeforeValidator(_not_null)] = None
    'Default: 0'
    max: int | None = None
    parameters: tuple[ParameterInput, ...] | None = None
    made_from: tuple[str, ...] | None = Field(validation_alias=AliasChoices('made_from', 'madeFrom'), serialization_alias='madeFrom', default=None)
    allow_unknown: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('allow_unknown', 'allowUnknown'), serialization_alias='allowUnknown', default=None)
    'Default: False'

    @_signature_only
    def __init__(self, *, key: 'str', direction: 'RoleDirection | None'=None, kinds: 'Iterable[IDCoercible] | None'=None, categories: 'Iterable[KindCategory] | None'=None, tags: 'Iterable[str] | None'=None, min: 'int'=..., max: 'int | None'=None, parameters: 'Iterable[ParameterInput] | None'=None, made_from: 'Iterable[str] | None'=None, allow_unknown: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
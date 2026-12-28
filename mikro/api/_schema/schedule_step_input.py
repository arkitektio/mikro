from collections.abc import Iterable
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Any
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .enums import EventCategory

class ScheduleStepInput(_DeferredModel):
    """One step of a schedule"""
    key: str = Field(description="What later steps' `after` names it by")
    category: Annotated[EventCategory | None, GraphQLDefault('PROCEDURE'), BeforeValidator(_not_null)] = None
    'Default: PROCEDURE'
    protocol: ID | None = None
    name: str | None = None
    after: str | None = Field(default=None, description="An earlier step's key; null, the anchor (the start, or the event the entity was made by)")
    offset_days: Annotated[float | None, GraphQLDefault('0.0'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('offset_days', 'offsetDays'), serialization_alias='offsetDays', default=None, description='Days after what it follows')
    'Days after what it follows\nDefault: 0.0'
    setup: ID | None = None
    parameters: Any | None = None
    participants: tuple['ScheduleStepParticipantInput', ...] | None = None

    @_signature_only
    def __init__(self, *, key: 'str', category: 'EventCategory'=..., protocol: 'IDCoercible | None'=None, name: 'str | None'=None, after: 'str | None'=None, offset_days: 'float'=..., setup: 'IDCoercible | None'=None, parameters: 'Any | None'=None, participants: 'Iterable[ScheduleStepParticipantInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScheduleStepParticipantInput(_DeferredModel):
    """Who or what a step involves: `subject` (the entity the schedule is applied to), or `kind` + `count` still to be made"""
    role: str
    subject: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = None
    'Default: False'
    kind: ID | None = None
    count: Annotated[int | None, GraphQLDefault('1'), BeforeValidator(_not_null)] = None
    'Default: 1'

    @_signature_only
    def __init__(self, *, role: 'str', subject: 'bool'=..., kind: 'IDCoercible | None'=None, count: 'int'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
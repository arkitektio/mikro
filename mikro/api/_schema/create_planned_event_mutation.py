from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Any
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_PlannedEvent, _fragment_PlannedParticipant
from .enums import EventCategory
from .planned_event import PlannedEvent
from .planned_participant_input import PlannedParticipantInput

class CreatePlannedEventInput(_DeferredModel):
    """Plan an event: when (`start`, or `afterPlan` / `afterEvent` + `offsetDays`), what, on which setup, by whom. `everyDays` + `count` plans a repeat"""
    category: Annotated[EventCategory | None, GraphQLDefault('PROCEDURE'), BeforeValidator(_not_null)] = None
    'Default: PROCEDURE'
    protocol: ID | None = Field(default=None, description="A procedure's: the recipe it will follow")
    name: str | None = None
    start: datetime | None = None
    end: datetime | None = None
    parameters: Any | None = None
    setup: ID | None = None
    assignee: ID | None = None
    project: ID | None = None
    note: str | None = None
    participants: tuple['PlannedParticipantInput', ...] | None = None
    after_plan: ID | None = Field(validation_alias=AliasChoices('after_plan', 'afterPlan'), serialization_alias='afterPlan', default=None)
    after_event: ID | None = Field(validation_alias=AliasChoices('after_event', 'afterEvent'), serialization_alias='afterEvent', default=None)
    offset_days: float | None = Field(validation_alias=AliasChoices('offset_days', 'offsetDays'), serialization_alias='offsetDays', default=None, description='Days after what it follows: P60 is 60 after the birth')
    every_days: float | None = Field(validation_alias=AliasChoices('every_days', 'everyDays'), serialization_alias='everyDays', default=None, description='A repeat: days between its plans')
    count: Annotated[int | None, GraphQLDefault('1'), BeforeValidator(_not_null)] = Field(default=None, description='A repeat: how many plans')
    'A repeat: how many plans\nDefault: 1'

    @_signature_only
    def __init__(self, *, category: 'EventCategory'=..., protocol: 'IDCoercible | None'=None, name: 'str | None'=None, start: 'datetime | None'=None, end: 'datetime | None'=None, parameters: 'Any | None'=None, setup: 'IDCoercible | None'=None, assignee: 'IDCoercible | None'=None, project: 'IDCoercible | None'=None, note: 'str | None'=None, participants: 'Iterable[PlannedParticipantInput] | None'=None, after_plan: 'IDCoercible | None'=None, after_event: 'IDCoercible | None'=None, offset_days: 'float | None'=None, every_days: 'float | None'=None, count: 'int'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreatePlannedEventMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_planned_event: tuple[PlannedEvent, ...] = Field(alias='createPlannedEvent')
    'Plan an event on the lab calendar, or a repeat of them'

    class Arguments(_DeferredModel):
        input: CreatePlannedEventInput

    class Meta:
        document = '\n\n'.join((_fragment_PlannedParticipant, _fragment_PlannedEvent, 'mutation CreatePlannedEvent($input: CreatePlannedEventInput!) {\n  createPlannedEvent(input: $input) {\n    ...PlannedEvent\n    __typename\n  }\n}'))
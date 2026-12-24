from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Any
from .base import _DeferredModel, _signature_only
from .documents import _fragment_PlannedEvent, _fragment_PlannedParticipant
from .planned_event import PlannedEvent
from .planned_participant_input import PlannedParticipantInput

class UpdatePlannedEventInput(_DeferredModel):
    """Edit an open plan: what it leaves out stays; moving it moves the plans after it"""
    id: ID
    name: str | None = None
    start: datetime | None = None
    end: datetime | None = None
    parameters: Any | None = None
    setup: ID | None = None
    assignee: ID | None = None
    note: str | None = None
    offset_days: float | None = Field(validation_alias=AliasChoices('offset_days', 'offsetDays'), serialization_alias='offsetDays', default=None)
    participants: tuple[PlannedParticipantInput, ...] | None = None
    after_plan: ID | None = Field(validation_alias=AliasChoices('after_plan', 'afterPlan'), serialization_alias='afterPlan', default=None, description='Follow another plan from now on; null, follow nothing')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, start: 'datetime | None'=None, end: 'datetime | None'=None, parameters: 'Any | None'=None, setup: 'IDCoercible | None'=None, assignee: 'IDCoercible | None'=None, note: 'str | None'=None, offset_days: 'float | None'=None, participants: 'Iterable[PlannedParticipantInput] | None'=None, after_plan: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdatePlannedEventMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_planned_event: PlannedEvent = Field(alias='updatePlannedEvent')
    'Edit an open plan; the plans after it move with it'

    class Arguments(_DeferredModel):
        input: UpdatePlannedEventInput

    class Meta:
        document = '\n\n'.join((_fragment_PlannedParticipant, _fragment_PlannedEvent, 'mutation UpdatePlannedEvent($input: UpdatePlannedEventInput!) {\n  updatePlannedEvent(input: $input) {\n    ...PlannedEvent\n    __typename\n  }\n}'))
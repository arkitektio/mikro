from collections.abc import Iterable
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_PlannedEvent, _fragment_PlannedParticipant
from .planned_event import PlannedEvent

class ApplyScheduleInput(BaseModel):
    """Plan a schedule for entities: from `start`, or (left out) from the event each was made by, its birth"""
    template: ID
    entities: tuple[ID, ...]
    start: datetime | None = None
    assignee: ID | None = None
    project: ID | None = None

    @_signature_only
    def __init__(self, *, template: 'IDCoercible', entities: 'Iterable[IDCoercible]', start: 'datetime | None'=None, assignee: 'IDCoercible | None'=None, project: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ApplyScheduleMutation(BaseModel):
    """No documentation found for this operation."""
    apply_schedule: tuple[PlannedEvent, ...] = Field(alias='applySchedule')
    "Plan a schedule's steps for each of these entities"

    class Arguments(BaseModel):
        input: ApplyScheduleInput

    class Meta:
        document = '\n\n'.join((_fragment_PlannedParticipant, _fragment_PlannedEvent, 'mutation ApplySchedule($input: ApplyScheduleInput!) {\n  applySchedule(input: $input) {\n    ...PlannedEvent\n    __typename\n  }\n}'))
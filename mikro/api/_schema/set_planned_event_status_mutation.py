from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_PlannedEvent, _fragment_PlannedParticipant
from .enums import PlanStatus
from .planned_event import PlannedEvent

class SetPlannedEventStatusInput(BaseModel):
    """Skip or cancel a plan (with why), or open it again. Done is recording its event with `plan`"""
    id: ID
    status: PlanStatus
    reason: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', status: 'PlanStatus', reason: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetPlannedEventStatusMutation(BaseModel):
    """No documentation found for this operation."""
    set_planned_event_status: PlannedEvent = Field(alias='setPlannedEventStatus')
    'Skip, cancel or reopen a plan'

    class Arguments(BaseModel):
        input: SetPlannedEventStatusInput

    class Meta:
        document = '\n\n'.join((_fragment_PlannedParticipant, _fragment_PlannedEvent, 'mutation SetPlannedEventStatus($input: SetPlannedEventStatusInput!) {\n  setPlannedEventStatus(input: $input) {\n    ...PlannedEvent\n    __typename\n  }\n}'))
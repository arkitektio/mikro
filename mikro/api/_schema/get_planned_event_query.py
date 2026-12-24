from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_PlannedEvent, _fragment_PlannedParticipant
from .planned_event import PlannedEvent

class GetPlannedEventQuery(_DeferredModel):
    """No documentation found for this operation."""
    planned_event: PlannedEvent = Field(alias='plannedEvent')
    'Get a plan by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_PlannedParticipant, _fragment_PlannedEvent, 'query GetPlannedEvent($id: ID!) {\n  plannedEvent(id: $id) {\n    ...PlannedEvent\n    __typename\n  }\n}'))
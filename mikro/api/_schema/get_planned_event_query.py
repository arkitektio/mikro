from pydantic import BaseModel, Field
from rath.scalars import ID
from .documents import _fragment_PlannedEvent, _fragment_PlannedParticipant
from .planned_event import PlannedEvent

class GetPlannedEventQuery(BaseModel):
    """No documentation found for this operation."""
    planned_event: PlannedEvent = Field(alias='plannedEvent')
    'Get a plan by ID'

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_PlannedParticipant, _fragment_PlannedEvent, 'query GetPlannedEvent($id: ID!) {\n  plannedEvent(id: $id) {\n    ...PlannedEvent\n    __typename\n  }\n}'))
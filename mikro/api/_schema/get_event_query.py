from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_Event, _fragment_InstanceMention, _fragment_Participant
from .event import Event

class GetEventQuery(_DeferredModel):
    """No documentation found for this operation."""
    event: Event
    'Get an event by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_InstanceMention, _fragment_Participant, _fragment_Event, 'query GetEvent($id: ID!) {\n  event(id: $id) {\n    ...Event\n    __typename\n  }\n}'))
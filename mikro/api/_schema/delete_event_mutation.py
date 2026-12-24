from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteEventInput(_DeferredModel):
    """Delete an event, its participations and the mentions filing data under it; its history keeps it"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteEventMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_event: ID = Field(alias='deleteEvent')
    'Delete an event, its participations and the mentions filing data under it; its history keeps them'

    class Arguments(_DeferredModel):
        input: DeleteEventInput

    class Meta:
        document = 'mutation DeleteEvent($input: DeleteEventInput!) {\n  deleteEvent(input: $input)\n}'
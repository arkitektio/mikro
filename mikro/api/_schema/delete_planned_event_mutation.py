from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeletePlannedEventInput(_DeferredModel):
    """Delete a plan; the plans after it keep their times and follow nothing"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeletePlannedEventMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_planned_event: ID = Field(alias='deletePlannedEvent')
    'Delete a plan'

    class Arguments(_DeferredModel):
        input: DeletePlannedEventInput

    class Meta:
        document = 'mutation DeletePlannedEvent($input: DeletePlannedEventInput!) {\n  deletePlannedEvent(input: $input)\n}'
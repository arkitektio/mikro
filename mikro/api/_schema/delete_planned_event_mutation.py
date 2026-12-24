from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only

class DeletePlannedEventInput(BaseModel):
    """Delete a plan; the plans after it keep their times and follow nothing"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeletePlannedEventMutation(BaseModel):
    """No documentation found for this operation."""
    delete_planned_event: ID = Field(alias='deletePlannedEvent')
    'Delete a plan'

    class Arguments(BaseModel):
        input: DeletePlannedEventInput

    class Meta:
        document = 'mutation DeletePlannedEvent($input: DeletePlannedEventInput!) {\n  deletePlannedEvent(input: $input)\n}'
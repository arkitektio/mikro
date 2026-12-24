from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only

class DeleteProtocolInput(BaseModel):
    """Delete a protocol no event cites"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteProtocolMutation(BaseModel):
    """No documentation found for this operation."""
    delete_protocol: ID = Field(alias='deleteProtocol')
    'Delete a protocol no event cites'

    class Arguments(BaseModel):
        input: DeleteProtocolInput

    class Meta:
        document = 'mutation DeleteProtocol($input: DeleteProtocolInput!) {\n  deleteProtocol(input: $input)\n}'
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteProtocolInput(_DeferredModel):
    """Delete a protocol no event cites"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteProtocolMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_protocol: ID = Field(alias='deleteProtocol')
    'Delete a protocol no event cites'

    class Arguments(_DeferredModel):
        input: DeleteProtocolInput

    class Meta:
        document = 'mutation DeleteProtocol($input: DeleteProtocolInput!) {\n  deleteProtocol(input: $input)\n}'
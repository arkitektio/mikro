from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteAtlasInput(_DeferredModel):
    """Delete an atlas. Its frame, structure table and datasets stay"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteAtlasMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_atlas: ID = Field(alias='deleteAtlas')
    'Delete an atlas'

    class Arguments(_DeferredModel):
        input: DeleteAtlasInput

    class Meta:
        document = 'mutation DeleteAtlas($input: DeleteAtlasInput!) {\n  deleteAtlas(input: $input)\n}'
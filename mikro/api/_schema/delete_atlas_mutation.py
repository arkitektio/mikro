from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only

class DeleteAtlasInput(BaseModel):
    """Delete an atlas. Its frame, structure table and datasets stay"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteAtlasMutation(BaseModel):
    """No documentation found for this operation."""
    delete_atlas: ID = Field(alias='deleteAtlas')
    'Delete an atlas'

    class Arguments(BaseModel):
        input: DeleteAtlasInput

    class Meta:
        document = 'mutation DeleteAtlas($input: DeleteAtlasInput!) {\n  deleteAtlas(input: $input)\n}'
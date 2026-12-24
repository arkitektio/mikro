from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteLensInput(_DeferredModel):
    """Input for deleting a lens by ID"""
    id: ID = Field(description='The ID of the lens to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteLensMutation(_DeferredModel):
    """ Refused for a container's whole lens, and while a layer draws through the lens."""
    delete_lens: ID = Field(alias='deleteLens')
    "Delete a lens of any kind. Refused while a layer draws through it, and for a container's whole lens"

    class Arguments(_DeferredModel):
        input: DeleteLensInput

    class Meta:
        document = 'mutation DeleteLens($input: DeleteLensInput!) {\n  deleteLens(input: $input)\n}'
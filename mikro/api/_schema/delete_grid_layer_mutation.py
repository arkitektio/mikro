from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteGridLayerInput(_DeferredModel):
    """Input for deleting a grid layer by ID. Deletes the layer and nothing it drew"""
    id: ID = Field(description='The ID of the grid layer to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteGridLayerMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_grid_layer: ID = Field(alias='deleteGridLayer')
    'Delete a grid layer. Deletes nothing it drew'

    class Arguments(_DeferredModel):
        input: DeleteGridLayerInput

    class Meta:
        document = 'mutation DeleteGridLayer($input: DeleteGridLayerInput!) {\n  deleteGridLayer(input: $input)\n}'
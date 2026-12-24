from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only

class DeleteLayerInput(BaseModel):
    """Input for deleting a layer by ID"""
    id: ID = Field(description='The ID of the layer to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteLayerMutation(BaseModel):
    """ Removes the layer from its scene; the data it drew stays. Answers the removed layer's id."""
    delete_layer: ID = Field(alias='deleteLayer')
    'Delete an existing layer'

    class Arguments(BaseModel):
        input: DeleteLayerInput

    class Meta:
        document = 'mutation DeleteLayer($input: DeleteLayerInput!) {\n  deleteLayer(input: $input)\n}'
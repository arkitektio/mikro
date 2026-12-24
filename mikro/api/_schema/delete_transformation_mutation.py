from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteTransformationInput(_DeferredModel):
    """Input for deleting a transformation by ID"""
    id: ID = Field(description='The ID of the transformation to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteTransformationMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_transformation: ID = Field(alias='deleteTransformation')
    'Delete an existing transformation'

    class Arguments(_DeferredModel):
        input: DeleteTransformationInput

    class Meta:
        document = 'mutation DeleteTransformation($input: DeleteTransformationInput!) {\n  deleteTransformation(input: $input)\n}'
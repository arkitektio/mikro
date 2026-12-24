from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only

class DeleteTransformationInput(BaseModel):
    """Input for deleting a transformation by ID"""
    id: ID = Field(description='The ID of the transformation to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteTransformationMutation(BaseModel):
    """No documentation found for this operation."""
    delete_transformation: ID = Field(alias='deleteTransformation')
    'Delete an existing transformation'

    class Arguments(BaseModel):
        input: DeleteTransformationInput

    class Meta:
        document = 'mutation DeleteTransformation($input: DeleteTransformationInput!) {\n  deleteTransformation(input: $input)\n}'
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteAnimationInput(_DeferredModel):
    """Input for deleting a camera tour by ID"""
    id: ID = Field(description='The ID of the tour to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteAnimationMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_animation: ID = Field(alias='deleteAnimation')
    'Delete an existing camera tour'

    class Arguments(_DeferredModel):
        input: DeleteAnimationInput

    class Meta:
        document = 'mutation DeleteAnimation($input: DeleteAnimationInput!) {\n  deleteAnimation(input: $input)\n}'
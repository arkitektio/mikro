from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteSceneInput(_DeferredModel):
    """Input for deleting a scene by ID"""
    id: ID = Field(description='The ID of the scene to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteSceneMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_scene: ID = Field(alias='deleteScene')
    'Delete an existing scene'

    class Arguments(_DeferredModel):
        input: DeleteSceneInput

    class Meta:
        document = 'mutation DeleteScene($input: DeleteSceneInput!) {\n  deleteScene(input: $input)\n}'
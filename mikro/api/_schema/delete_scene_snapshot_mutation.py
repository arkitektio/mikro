from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteSceneSnapshotInput(_DeferredModel):
    """Input for deleting a lens snapshot by ID"""
    id: ID = Field(description='The ID of the snapshot to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteSceneSnapshotMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_scene_snapshot: ID = Field(alias='deleteSceneSnapshot')
    'Delete an existing scene snapshot'

    class Arguments(_DeferredModel):
        input: DeleteSceneSnapshotInput

    class Meta:
        document = 'mutation DeleteSceneSnapshot($input: DeleteSceneSnapshotInput!) {\n  deleteSceneSnapshot(input: $input)\n}'
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_MediaStore, _fragment_Scene, _fragment_SceneSnapshot
from .scene_snapshot import SceneSnapshot

class PinSceneSnapshotInput(_DeferredModel):
    """Input for pinning or unpinning a lens snapshot for quick access"""
    id: ID = Field(description='The ID of the snapshot to pin or unpin')
    pin: bool = Field(description='True to pin, false to unpin')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', pin: 'bool') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PinSceneSnapshotMutation(_DeferredModel):
    """No documentation found for this operation."""
    pin_scene_snapshot: SceneSnapshot = Field(alias='pinSceneSnapshot')
    'Pin a scene snapshot for quick access'

    class Arguments(_DeferredModel):
        input: PinSceneSnapshotInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_MediaStore, _fragment_Scene, _fragment_SceneSnapshot, 'mutation PinSceneSnapshot($input: PinSceneSnapshotInput!) {\n  pinSceneSnapshot(input: $input) {\n    ...SceneSnapshot\n    __typename\n  }\n}'))
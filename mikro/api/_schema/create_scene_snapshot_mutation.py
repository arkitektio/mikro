from mikro.scalars import ImageFileCoercible, ImageFileLike
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_MediaStore, _fragment_Scene, _fragment_SceneSnapshot
from .scene_snapshot import SceneSnapshot

class SceneSnapshotInput(_DeferredModel):
    """Input for creating a snapshot (a pre-rendered picture) of a scene from an already-uploaded media file"""
    file: ImageFileLike = Field(description='The uploaded media file store containing the rendered image')
    scene: ID = Field(description='The ID of the scene this is a picture of')
    name: str | None = Field(default=None, description='The name of the snapshot')

    @_signature_only
    def __init__(self, *, file: 'ImageFileCoercible', scene: 'IDCoercible', name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSceneSnapshotMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_scene_snapshot: SceneSnapshot = Field(alias='createSceneSnapshot')
    'Adopt an uploaded media file as a pre-rendered picture of a scene'

    class Arguments(_DeferredModel):
        input: SceneSnapshotInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_MediaStore, _fragment_Scene, _fragment_SceneSnapshot, 'mutation CreateSceneSnapshot($input: SceneSnapshotInput!) {\n  createSceneSnapshot(input: $input) {\n    ...SceneSnapshot\n    __typename\n  }\n}'))
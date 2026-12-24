from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_MediaStore, _fragment_Scene, _fragment_SceneSnapshot
from .scene_snapshot import SceneSnapshot

class GetSceneSnapshotQuery(_DeferredModel):
    """No documentation found for this operation."""
    scene_snapshot: SceneSnapshot = Field(alias='sceneSnapshot')
    'Get a single scene snapshot by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_MediaStore, _fragment_Scene, _fragment_SceneSnapshot, 'query GetSceneSnapshot($id: ID!) {\n  sceneSnapshot(id: $id) {\n    ...SceneSnapshot\n    __typename\n  }\n}'))
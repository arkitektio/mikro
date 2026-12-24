from pydantic import BaseModel
from rath.scalars import ID
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene
from .scene import Scene

class GetSceneQuery(BaseModel):
    """No documentation found for this operation."""
    scene: Scene
    'Get a single scene by ID'

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene, 'query GetScene($id: ID!) {\n  scene(id: $id) {\n    ...Scene\n    __typename\n  }\n}'))
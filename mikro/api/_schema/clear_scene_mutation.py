from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene
from .scene import Scene

class ClearSceneInput(_DeferredModel):
    """Input for clearing a scene: delete every layer, keep the scene and everything it composes over"""
    id: ID = Field(description='The ID of the scene to clear')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ClearSceneMutation(_DeferredModel):
    """No documentation found for this operation."""
    clear_scene: Scene = Field(alias='clearScene')
    'Delete every layer of a scene, keeping the scene itself. A pure view-state reset: no coordinate system, registration or dataset is touched, and other scenes over the same space never notice'

    class Arguments(_DeferredModel):
        input: ClearSceneInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene, 'mutation ClearScene($input: ClearSceneInput!) {\n  clearScene(input: $input) {\n    ...Scene\n    __typename\n  }\n}'))
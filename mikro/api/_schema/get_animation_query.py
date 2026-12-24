from rath.scalars import ID
from .animation import Animation
from .base import _DeferredModel
from .documents import _fragment_Animation, _fragment_AnimationWaypoint, _fragment_Axis, _fragment_CameraState, _fragment_CoordinateSystem, _fragment_Scene

class GetAnimationQuery(_DeferredModel):
    """No documentation found for this operation."""
    animation: Animation
    'Get a single animation by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CameraState, _fragment_CoordinateSystem, _fragment_AnimationWaypoint, _fragment_Scene, _fragment_Animation, 'query GetAnimation($id: ID!) {\n  animation(id: $id) {\n    ...Animation\n    __typename\n  }\n}'))
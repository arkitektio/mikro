from collections.abc import Iterable
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .animation import Animation
from .animation_waypoint_input import AnimationWaypointInput
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Animation, _fragment_AnimationWaypoint, _fragment_Axis, _fragment_CameraState, _fragment_CoordinateSystem, _fragment_Scene

class CreateAnimationInput(_DeferredModel):
    """Input for creating a named camera tour of a scene. The waypoints are given in tour order and that order is what is stored -- a tour is authored as a whole, never a stop at a time"""
    scene: ID = Field(description='The ID of the scene this tour flies through')
    name: str = Field(description='The name of the tour')
    description: str | None = Field(default=None, description='What the tour shows')
    waypoints: tuple[AnimationWaypointInput, ...] = Field(description='The poses the viewer pans through, in tour order')

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', name: 'str', description: 'str | None'=None, waypoints: 'Iterable[AnimationWaypointInput]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateAnimationMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_animation: Animation = Field(alias='createAnimation')
    'Author a named camera tour of a scene'

    class Arguments(_DeferredModel):
        input: CreateAnimationInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CameraState, _fragment_CoordinateSystem, _fragment_AnimationWaypoint, _fragment_Scene, _fragment_Animation, 'mutation CreateAnimation($input: CreateAnimationInput!) {\n  createAnimation(input: $input) {\n    ...Animation\n    __typename\n  }\n}'))
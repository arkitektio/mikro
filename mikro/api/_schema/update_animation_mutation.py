from collections.abc import Iterable
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .animation import Animation
from .animation_waypoint_input import AnimationWaypointInput
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Animation, _fragment_AnimationWaypoint, _fragment_Axis, _fragment_CameraState, _fragment_CoordinateSystem, _fragment_Scene

class UpdateAnimationInput(_DeferredModel):
    """Input for re-authoring a camera tour. Passing `waypoints` replaces every stop -- which is also how a tour is reordered, since a stop's position in the tour is its position in this list"""
    id: ID = Field(description='The ID of the tour to update')
    name: str | None = Field(default=None, description='The name of the tour')
    description: str | None = Field(default=None, description='What the tour shows')
    waypoints: tuple[AnimationWaypointInput, ...] | None = Field(default=None, description="The poses, in tour order. Replaces the tour's stops entirely")

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None, waypoints: 'Iterable[AnimationWaypointInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateAnimationMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_animation: Animation = Field(alias='updateAnimation')
    'Re-author a camera tour: rename it, or replace its stops'

    class Arguments(_DeferredModel):
        input: UpdateAnimationInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CameraState, _fragment_CoordinateSystem, _fragment_AnimationWaypoint, _fragment_Scene, _fragment_Animation, 'mutation UpdateAnimation($input: UpdateAnimationInput!) {\n  updateAnimation(input: $input) {\n    ...Animation\n    __typename\n  }\n}'))
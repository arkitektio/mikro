from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_Animation, _fragment_AnimationWaypoint, _fragment_Axis, _fragment_CameraState, _fragment_CoordinateSystem, _fragment_Scene
from .enums import Easing
from .scene import Scene

class CameraState(MikroFetchable, _DeferredModel):
    """Where a viewer's camera is in a scene, and how it is looking at it. Carries a flat cross-section view and a volumetric projection view of one position, so a single pose serves both and `Scene.preferredView` picks which is used. Every number is read against the scene's world coordinate system, whose axes carry the units"""
    typename: Literal['CameraState'] = Field(alias='__typename', default='CameraState', exclude=True)
    position: Any
    "Where the camera is centred, keyed by the world's axis names. Keyed rather than a positional list because the world's axes are named and a tour through a timelapse moves in t as much as in z -- a list would silently depend on axis order. Axes the pose does not name are left wherever the viewer already had them."
    cross_section_orientation: tuple[float, ...] | None = Field(default=None, alias='crossSectionOrientation')
    "The flat view's orientation, as a quaternion. Null to leave it to the viewer."
    cross_section_scale: float | None = Field(default=None, alias='crossSectionScale')
    "The flat view's zoom, in world units per screen pixel. Null to leave it to the viewer."
    projection_orientation: tuple[float, ...] | None = Field(default=None, alias='projectionOrientation')
    "The volumetric view's orientation, as a quaternion. Null to leave it to the viewer."
    projection_scale: float | None = Field(default=None, alias='projectionScale')
    "The volumetric view's zoom, in world units per screen pixel. Null to leave it to the viewer."
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_CameraState
        name = 'CameraState'
        type = 'CameraState'

class AnimationWaypoint(MikroFetchable, _DeferredModel):
    """One camera pose in a tour, and how the viewer travels to it"""
    typename: Literal['AnimationWaypoint'] = Field(alias='__typename', default='AnimationWaypoint', exclude=True)
    id: ID
    order: int
    "The pose's index in the tour. Written by enumeration when the tour is authored, so it always runs 0, 1, 2 ... with no gaps"
    name: str
    "What this stop shows, e.g. 'the nucleus'"
    duration_ms: int = Field(alias='durationMs')
    'How long the viewer takes to travel TO this pose, in milliseconds. Ignored for the first pose, which is where the tour starts'
    easing: Easing
    'How the viewer eases the camera along that travel'
    camera: CameraState
    "Where the camera is: a position keyed by the world's axis names, plus the flat and volumetric views of it"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_CameraState, _fragment_AnimationWaypoint))
        name = 'AnimationWaypoint'
        type = 'AnimationWaypoint'

class Animation(MikroFetchable, _DeferredModel):
    """A named camera tour of a scene: the poses a viewer pans through, in order. A view artifact -- it cascades with the scene, no placement walk crosses it, and refining a registration moves the data but never the camera"""
    __identifier__: ClassVar[Literal['@mikro/animation']] = '@mikro/animation'
    typename: Literal['Animation'] = Field(alias='__typename', default='Animation', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    description: str | None = Field(default=None)
    scene: Scene
    'The scene this tour flies through'
    waypoints: tuple[AnimationWaypoint, ...]
    'The poses the viewer pans through, in tour order'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CameraState, _fragment_CoordinateSystem, _fragment_AnimationWaypoint, _fragment_Scene, _fragment_Animation))
        name = 'Animation'
        type = 'Animation'
from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from typing import Any
from .base import _signature_only
from .enums import Easing

class AnimationWaypointInput(BaseModel):
    """One camera pose in a tour, and how the viewer travels to it. Its position in the tour is its position in the `waypoints` list -- there is no order field to pass"""
    camera: 'CameraStateInput' = Field(description='Where the camera is at this stop')
    name: str | None = Field(default=None, description='What this stop shows')
    duration_ms: int | None = Field(validation_alias=AliasChoices('duration_ms', 'durationMs'), serialization_alias='durationMs', default=None, description='How long the viewer takes to travel to this stop, in milliseconds')
    easing: Easing | None = Field(default=None, description='How the viewer eases the camera along that travel')
    model_config = ConfigDict(frozen=True, extra='forbid')

class CameraStateInput(BaseModel):
    """Where a viewer's camera is in a scene, and how it is looking at it. Give the flat view, the volumetric view, or both -- one pose serves either, and `Scene.preferredView` picks which a viewer opens. Every number is read against the scene's world coordinate system, whose axes carry the units, so they are bare numbers here"""
    position: Any = Field(description="Where the camera is centred, keyed by the world's axis names. Keyed rather than a positional list because the world's axes are named and a tour through a timelapse moves in t as much as in z -- a list would silently depend on axis order. Axes the pose does not name are left wherever the viewer already had them.")
    cross_section_orientation: tuple[float, ...] | None = Field(validation_alias=AliasChoices('cross_section_orientation', 'crossSectionOrientation'), serialization_alias='crossSectionOrientation', default=None, description="The flat view's orientation, as a quaternion. Null to leave it to the viewer.")
    cross_section_scale: float | None = Field(validation_alias=AliasChoices('cross_section_scale', 'crossSectionScale'), serialization_alias='crossSectionScale', default=None, description="The flat view's zoom, in world units per screen pixel. Null to leave it to the viewer.")
    projection_orientation: tuple[float, ...] | None = Field(validation_alias=AliasChoices('projection_orientation', 'projectionOrientation'), serialization_alias='projectionOrientation', default=None, description="The volumetric view's orientation, as a quaternion. Null to leave it to the viewer.")
    projection_scale: float | None = Field(validation_alias=AliasChoices('projection_scale', 'projectionScale'), serialization_alias='projectionScale', default=None, description="The volumetric view's zoom, in world units per screen pixel. Null to leave it to the viewer.")

    @_signature_only
    def __init__(self, *, position: 'Any', cross_section_orientation: 'Iterable[float] | None'=None, cross_section_scale: 'float | None'=None, projection_orientation: 'Iterable[float] | None'=None, projection_scale: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
AnimationWaypointInput.model_rebuild()
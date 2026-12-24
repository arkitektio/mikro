from pydantic import ConfigDict
from .base import _DeferredModel

class EulerInput(_DeferredModel):
    """Euler angles representing rotation in 3D space."""
    rx: float | None = None
    ry: float | None = None
    rz: float | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class Pose3DInput(_DeferredModel):
    """A frame placed in its parent's: position in mm, then XYZ Euler angles in degrees. An element's frame has its origin at its first surface's vertex (its centre without one) and light leaving along +z."""
    position: 'Vec3Input | None' = None
    orientation: EulerInput | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class Vec3Input(_DeferredModel):
    """A 3D vector representing a point or offset in space."""
    x: float | None = None
    y: float | None = None
    z: float | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
from pydantic import BaseModel, ConfigDict

class EulerInput(BaseModel):
    """Euler angles representing rotation in 3D space."""
    rx: float | None = None
    ry: float | None = None
    rz: float | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class Pose3DInput(BaseModel):
    """A frame placed in its parent's: position in mm, then XYZ Euler angles in degrees. An element's frame has its origin at its first surface's vertex (its centre without one) and light leaving along +z."""
    position: 'Vec3Input | None' = None
    orientation: EulerInput | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class Vec3Input(BaseModel):
    """A 3D vector representing a point or offset in space."""
    x: float | None = None
    y: float | None = None
    z: float | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
Pose3DInput.model_rebuild()
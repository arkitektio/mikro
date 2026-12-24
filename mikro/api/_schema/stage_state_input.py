from kanne.scalars import Length, LengthCoercible
from pydantic import BaseModel, ConfigDict
from .base import _signature_only

class StageStateInput(BaseModel):
    """Where the stage was, per axis, as physical lengths (e.g. '100.5 um')"""
    x: Length | None = None
    y: Length | None = None
    z: Length | None = None

    @_signature_only
    def __init__(self, *, x: 'LengthCoercible | None'=None, y: 'LengthCoercible | None'=None, z: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
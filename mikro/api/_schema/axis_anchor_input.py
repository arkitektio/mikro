from pydantic import ConfigDict
from .base import _DeferredModel

class AxisAnchorInput(_DeferredModel):
    """Input type for an axis anchor, which pins one axis to one discrete position"""
    axis: str
    value: int
    model_config = ConfigDict(frozen=True, extra='forbid')
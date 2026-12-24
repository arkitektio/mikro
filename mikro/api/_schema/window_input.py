from pydantic import ConfigDict
from .base import _DeferredModel

class WindowInput(_DeferredModel):
    """Input type for a window along one axis of a container that is not an array: the positions kept, by value"""
    axis: str
    min: float | None = None
    max: float | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
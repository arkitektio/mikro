from pydantic import ConfigDict
from .base import _DeferredModel

class CoordinateInput(_DeferredModel):
    """A discrete coordinate an annotation is pinned to, e.g. a timepoint or a channel"""
    name: str
    value: int
    model_config = ConfigDict(frozen=True, extra='forbid')
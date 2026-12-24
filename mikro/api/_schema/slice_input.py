from pydantic import ConfigDict
from .base import _DeferredModel

class SliceInput(_DeferredModel):
    """Input type for a slice along one axis of a dataset"""
    axis: str
    start: int | None = None
    stop: int | None = None
    step: int | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
from pydantic import ConfigDict
from .base import _DeferredModel

class KindStateInput(_DeferredModel):
    """A state a kind's molecules can be in: Dendra2 is `green` or `red`"""
    key: str
    label: str | None = None
    description: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
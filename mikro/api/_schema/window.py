from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_Window

class Window(MikroFetchable, _DeferredModel):
    """A value window along a named axis of a container that is not an array: the positions kept, by value, with an open side as null"""
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_Window
        name = 'Window'
        type = 'Window'
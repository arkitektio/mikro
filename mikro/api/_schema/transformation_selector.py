from pydantic import ConfigDict, Field
from typing import Literal
from .base import _DeferredModel

class TransformationSelector(_DeferredModel):
    """Where along one axis a transformation applies"""
    typename: Literal['Selector'] = Field(alias='__typename', default='Selector', exclude=True)
    axis: str
    'The axis of the input system this edge is scoped to'
    index: int
    'The position along that axis at which this map holds'
    model_config = ConfigDict(frozen=True)
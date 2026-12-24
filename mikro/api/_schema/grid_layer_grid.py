from mikro.traits import GridTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel

class GridLayerGrid(GridTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/grid']] = '@mikro/grid'
    typename: Literal['Grid'] = Field(alias='__typename', default='Grid', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)
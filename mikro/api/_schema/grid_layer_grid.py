from mikro.traits import GridTrait
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal

class GridLayerGrid(GridTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/grid']] = '@mikro/grid'
    typename: Literal['Grid'] = Field(alias='__typename', default='Grid', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)
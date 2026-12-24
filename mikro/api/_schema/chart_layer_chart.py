from mikro.traits import ChartTrait
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal

class ChartLayerChart(ChartTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/chart']] = '@mikro/chart'
    typename: Literal['Chart'] = Field(alias='__typename', default='Chart', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)
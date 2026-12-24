from mikro.traits import ChartTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel

class ChartLayerChart(ChartTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/chart']] = '@mikro/chart'
    typename: Literal['Chart'] = Field(alias='__typename', default='Chart', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)
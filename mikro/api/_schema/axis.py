from kanne.scalars import Unit
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_Axis
from .enums import AxisType

class Axis(MikroFetchable, _DeferredModel):
    """One named, typed dimension of a coordinate system. Its `order` is its index into the array shape"""
    typename: Literal['Axis'] = Field(alias='__typename', default='Axis', exclude=True)
    id: ID
    order: int
    name: str
    type: AxisType
    unit: Unit | None = Field(default=None)
    long_name: str | None = Field(default=None, alias='longName')
    metric_group: str | None = Field(default=None, alias='metricGroup')
    "The metric group this axis is in: the axes that share one distance with it. What it declared, else 'space' for a SPACE axis, else null -- an axis that shares a distance with nothing. A rotation, a distance and a scene's render axes need one group; a per-axis scale, an offset and an affine map do not"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_Axis
        name = 'Axis'
        type = 'Axis'
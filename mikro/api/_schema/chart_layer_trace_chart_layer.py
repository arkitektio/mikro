from mikro.traits import DatasetTrait, Lensable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .chart_layer_base import ChartLayerBase
from .enums import ChartMark, ChartMarkerShape

class ChartLayerLensDataset(DatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ChartLayerLens(Lensable, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    id: ID
    dataset: ChartLayerLensDataset
    model_config = ConfigDict(frozen=True)

class ChartLayerTraceChartLayer(ChartLayerBase, _DeferredModel):
    """A layer that reads an array along one axis. Its lens leaves one metric axis free -- `alongAxis`, laid along the chart -- and optionally one enumerating axis, `seriesAxis`, drawn as one line per position. Whether it is drawn as a line, markers, both or steps is `mark`"""
    typename: Literal['TraceChartLayer'] = Field(alias='__typename', default='TraceChartLayer', exclude=True)
    lens: ChartLayerLens
    'The array lens whose values are read'
    series_axis: str | None = Field(default=None, alias='seriesAxis')
    "The CHANNEL or INDEX axis the lens leaves free beside `alongAxis`, drawn as one line per position along it. Null when the lens is a single line. Read from the lens' shape, not stored"
    mark: ChartMark
    'How the values are drawn: a line, markers, both, or steps'
    line_width: float | None = Field(default=None, alias='lineWidth')
    "How thick lines are, as a multiple of the chart's default: 1 is the default, 2 twice as thick, 0.5 half. Never pixels -- what the default is on screen is the viewer's. Null lets the viewer choose"
    marker_size: float | None = Field(default=None, alias='markerSize')
    "How big markers are, as a multiple of the chart's default: 1 is the default, 2 twice as big, 0.5 half. Never pixels -- what the default is on screen is the viewer's. Null lets the viewer choose"
    marker_shape: ChartMarkerShape | None = Field(default=None, alias='markerShape')
    'The symbol a marker is drawn as. Null lets the viewer choose (a circle)'
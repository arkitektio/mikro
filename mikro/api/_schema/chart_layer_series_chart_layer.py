from kanne.scalars import Unit
from mikro.traits import HasParquestStoreTrait, TableDatasetLensTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .chart_layer_base import ChartLayerBase
from .enums import ChartMark, ChartMarkerShape

class ChartLayerTableLensWindows(_DeferredModel):
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class ChartLayerTableLens(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[ChartLayerTableLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class ChartLayerTableDataset(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ChartLayerSeriesChartLayer(ChartLayerBase, _DeferredModel):
    """A layer that reads one numeric column of a table against a coordinate column. The value column is the layer's; the coordinate column is the graph's -- whichever of the table's coordinate columns its registration lays along the chart's axis"""
    typename: Literal['SeriesChartLayer'] = Field(alias='__typename', default='SeriesChartLayer', exclude=True)
    table_lens: ChartLayerTableLens = Field(alias='tableLens')
    'The table lens this series reads through: the rows its windows keep'
    table_dataset: ChartLayerTableDataset = Field(alias='tableDataset')
    'The table dataset whose columns are read: the container of the lens'
    value_column: str = Field(alias='valueColumn')
    'The numeric attribute column read as the value'
    coordinate_column: str | None = Field(default=None, alias='coordinateColumn')
    "The coordinate column the values are read against: the same name as `alongAxis`, since a table's coordinate columns are its space's axes. Null when the table is no longer placed"
    value_unit: Unit | None = Field(default=None, alias='valueUnit')
    "The unit the value column's values are in, as the table declares it. Null when the column declares none. A chart may hold layers in several units: it commits only to its axis"
    mark: ChartMark
    'How the values are drawn: a line, markers, both, or steps'
    line_width: float | None = Field(default=None, alias='lineWidth')
    "How thick lines are, as a multiple of the chart's default: 1 is the default, 2 twice as thick, 0.5 half. Never pixels -- what the default is on screen is the viewer's. Null lets the viewer choose"
    marker_size: float | None = Field(default=None, alias='markerSize')
    "How big markers are, as a multiple of the chart's default: 1 is the default, 2 twice as big, 0.5 half. Never pixels -- what the default is on screen is the viewer's. Null lets the viewer choose"
    marker_shape: ChartMarkerShape | None = Field(default=None, alias='markerShape')
    'The symbol a marker is drawn as. Null lets the viewer choose (a circle)'
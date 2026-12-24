from kanne.scalars import Unit
from mikro.traits import HasParquestStoreTrait, TableDatasetLensTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .chart_layer_base import ChartLayerBase
from .enums import ChartMark, ChartMarkerShape

class ChartLayerPointsLensWindows(_DeferredModel):
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class ChartLayerPointsLens(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[ChartLayerPointsLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class ChartLayerPointsTable(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ChartLayerPointsChartLayer(ChartLayerBase, _DeferredModel):
    """A layer that draws a table lens' rows at the values of its columns: each row a point at (`xColumn`, `yColumn`), and at `zColumn` too for depth -- a scatter. The rows are placed in the chart's world -- whose rows -- and drawn at their values: the position is the measurement, read from the row. A row with a null in a named column is not drawn. MARKERS, or a LINE through the rows sorted along x. Example: nuclei at (`area`, `volume`), through a lens that keeps `area >= 50`"""
    typename: Literal['PointsChartLayer'] = Field(alias='__typename', default='PointsChartLayer', exclude=True)
    points_lens: ChartLayerPointsLens = Field(alias='pointsLens')
    'The table lens whose rows are drawn: the rows its selection keeps'
    points_table: ChartLayerPointsTable = Field(alias='pointsTable')
    'The table dataset whose columns are read: the container of the lens'
    x_column: str = Field(alias='xColumn')
    "The numeric column whose value is a row's horizontal position"
    y_column: str = Field(alias='yColumn')
    "The numeric column whose value is a row's vertical position"
    z_column: str | None = Field(default=None, alias='zColumn')
    "The numeric column whose value is a row's depth, for a three-dimensional scatter. Null for a flat one"
    x_unit: Unit | None = Field(default=None, alias='xUnit')
    "The unit of `xColumn`, as the table declares it: the chart's horizontal axis. Null when the column declares none"
    y_unit: Unit | None = Field(default=None, alias='yUnit')
    "The unit of `yColumn`, as the table declares it: the chart's vertical axis. Null when the column declares none"
    z_unit: Unit | None = Field(default=None, alias='zUnit')
    'The unit of `zColumn`, as the table declares it. Null for a flat scatter or a column that declares none'
    points_mark: ChartMark = Field(alias='pointsMark')
    'How the rows are drawn: MARKERS, or a LINE through them sorted along x'
    points_line_width: float | None = Field(default=None, alias='pointsLineWidth')
    "How thick lines are, as a multiple of the chart's default: 1 is the default, 2 twice as thick, 0.5 half. Never pixels -- what the default is on screen is the viewer's. Null lets the viewer choose"
    points_marker_size: float | None = Field(default=None, alias='pointsMarkerSize')
    "How big markers are, as a multiple of the chart's default: 1 is the default, 2 twice as big, 0.5 half. Never pixels -- what the default is on screen is the viewer's. Null lets the viewer choose"
    points_marker_shape: ChartMarkerShape | None = Field(default=None, alias='pointsMarkerShape')
    'The symbol a marker is drawn as. Null lets the viewer choose (a circle)'
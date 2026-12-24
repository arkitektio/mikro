from kanne.scalars import Unit
from mikro.traits import HasParquestStoreTrait, TableDatasetLensTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .chart_layer_base import ChartLayerBase
from .enums import ChartMark

class ChartLayerDistributionLensWindows(_DeferredModel):
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class ChartLayerDistributionLens(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[ChartLayerDistributionLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class ChartLayerDistributionTable(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ChartLayerDistributionChartLayer(ChartLayerBase, _DeferredModel):
    """A layer that summarises the values of one column of a table lens' rows: a HISTOGRAM (`bins`) or a BOX, over every row or once per value of `groupColumn` -- a condition, a cluster, a long-form channel. The rows are placed in the chart's world; their values are the horizontal axis. Example: the `area` of nuclei, one histogram per `condition`"""
    typename: Literal['DistributionChartLayer'] = Field(alias='__typename', default='DistributionChartLayer', exclude=True)
    distribution_lens: ChartLayerDistributionLens = Field(alias='distributionLens')
    'The table lens whose rows are summarised: the rows its selection keeps'
    distribution_table: ChartLayerDistributionTable = Field(alias='distributionTable')
    'The table dataset whose columns are read: the container of the lens'
    distribution_value_column: str = Field(alias='distributionValueColumn')
    "The numeric column whose values are summarised: the chart's horizontal axis"
    distribution_line_width: float | None = Field(default=None, alias='distributionLineWidth')
    "How thick the outlines are, as a multiple of the chart's default: 1 is the default, 2 twice as thick, 0.5 half. Never pixels -- what the default is on screen is the viewer's. Null lets the viewer choose"
    group_column: str | None = Field(default=None, alias='groupColumn')
    'The column whose values split the rows into one summary each: a text or boolean attribute, a label, a group id, or a long-form CHANNEL coordinate. Null for one summary over every row'
    bins: int | None = Field(default=None)
    'How many bins a HISTOGRAM is cut into. Null lets the viewer choose'
    distribution_value_unit: Unit | None = Field(default=None, alias='distributionValueUnit')
    "The unit of `valueColumn`, as the table declares it: the chart's horizontal axis. Null when the column declares none"
    distribution_mark: ChartMark = Field(alias='distributionMark')
    'How the values are summarised: a HISTOGRAM or a BOX'
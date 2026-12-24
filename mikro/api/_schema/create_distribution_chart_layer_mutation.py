from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .chart_layer_distribution_chart_layer import ChartLayerDistributionChartLayer
from .documents import _fragment_ChartLayer
from .enums import ChartMark

class CreateDistributionChartLayerInput(_DeferredModel):
    """Input for summarising the values of one column of a table's rows in a chart: a HISTOGRAM or a BOX, over every row or once per value of `groupColumn` -- the `area` of nuclei, one histogram per `condition`. The rows are placed in the chart's world (whose rows). Writes no edge"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    color: tuple[float, ...] | None = None
    mark: ChartMark | None = None
    chart: ID
    lens: ID
    value_column: str = Field(validation_alias=AliasChoices('value_column', 'valueColumn'), serialization_alias='valueColumn')
    group_column: str | None = Field(validation_alias=AliasChoices('group_column', 'groupColumn'), serialization_alias='groupColumn', default=None)
    bins: int | None = None

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, chart: 'IDCoercible', lens: 'IDCoercible', value_column: 'str', group_column: 'str | None'=None, bins: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDistributionChartLayerMutation(_DeferredModel):
    """ A chart of values: the values of one column summarised as a histogram or a box, once per
 value of a grouping column."""
    create_distribution_chart_layer: ChartLayerDistributionChartLayer = Field(alias='createDistributionChartLayer')
    "Summarise the values of one column of a table lens' rows in a chart: a histogram or a box, over every row or once per value of a grouping column such as a condition"

    class Arguments(_DeferredModel):
        input: CreateDistributionChartLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_ChartLayer, 'mutation CreateDistributionChartLayer($input: CreateDistributionChartLayerInput!) {\n  createDistributionChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'))
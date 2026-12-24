from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .chart import Chart
from .documents import _fragment_Axis, _fragment_Chart, _fragment_ChartLayer, _fragment_CoordinateSystem
from .enums import ChartLayout

class UpdateChartInput(_DeferredModel):
    """Input for renaming, re-describing or re-laying-out a chart. Its world is not editable: a chart over another space is another chart"""
    id: ID
    name: str | None = None
    description: str | None = None
    layout: ChartLayout | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None, layout: 'ChartLayout | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateChartMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_chart: Chart = Field(alias='updateChart')
    'Rename or re-describe a chart. Its world is fixed'

    class Arguments(_DeferredModel):
        input: UpdateChartInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_ChartLayer, _fragment_CoordinateSystem, _fragment_Chart, 'mutation UpdateChart($input: UpdateChartInput!) {\n  updateChart(input: $input) {\n    ...Chart\n    __typename\n  }\n}'))
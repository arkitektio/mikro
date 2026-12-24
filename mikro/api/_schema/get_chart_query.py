from rath.scalars import ID
from .base import _DeferredModel
from .chart import Chart
from .documents import _fragment_Axis, _fragment_Chart, _fragment_ChartLayer, _fragment_CoordinateSystem

class GetChartQuery(_DeferredModel):
    """No documentation found for this operation."""
    chart: Chart
    'Get a single chart by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_ChartLayer, _fragment_CoordinateSystem, _fragment_Chart, 'query GetChart($id: ID!) {\n  chart(id: $id) {\n    ...Chart\n    __typename\n  }\n}'))
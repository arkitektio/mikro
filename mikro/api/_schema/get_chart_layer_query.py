from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Literal
from .base import _DeferredModel
from .chart_layer_annotation_chart_layer import ChartLayerAnnotationChartLayer
from .chart_layer_catch import ChartLayerCatch
from .chart_layer_distribution_chart_layer import ChartLayerDistributionChartLayer
from .chart_layer_points_chart_layer import ChartLayerPointsChartLayer
from .chart_layer_series_chart_layer import ChartLayerSeriesChartLayer
from .chart_layer_trace_chart_layer import ChartLayerTraceChartLayer
from .documents import _fragment_ChartLayer

class GetChartLayerQueryChartLayerBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class GetChartLayerQueryChartLayerBaseAnnotationChartLayer(ChartLayerAnnotationChartLayer, GetChartLayerQueryChartLayerBase, _DeferredModel):
    typename: Literal['AnnotationChartLayer'] = Field(alias='__typename', default='AnnotationChartLayer', exclude=True)

class GetChartLayerQueryChartLayerBaseDistributionChartLayer(ChartLayerDistributionChartLayer, GetChartLayerQueryChartLayerBase, _DeferredModel):
    typename: Literal['DistributionChartLayer'] = Field(alias='__typename', default='DistributionChartLayer', exclude=True)

class GetChartLayerQueryChartLayerBasePointsChartLayer(ChartLayerPointsChartLayer, GetChartLayerQueryChartLayerBase, _DeferredModel):
    typename: Literal['PointsChartLayer'] = Field(alias='__typename', default='PointsChartLayer', exclude=True)

class GetChartLayerQueryChartLayerBaseSeriesChartLayer(ChartLayerSeriesChartLayer, GetChartLayerQueryChartLayerBase, _DeferredModel):
    typename: Literal['SeriesChartLayer'] = Field(alias='__typename', default='SeriesChartLayer', exclude=True)

class GetChartLayerQueryChartLayerBaseTraceChartLayer(ChartLayerTraceChartLayer, GetChartLayerQueryChartLayerBase, _DeferredModel):
    typename: Literal['TraceChartLayer'] = Field(alias='__typename', default='TraceChartLayer', exclude=True)

class GetChartLayerQueryChartLayerBaseCatchAll(ChartLayerCatch, GetChartLayerQueryChartLayerBase, _DeferredModel):
    """Catch all class for GetChartLayerQueryChartLayerBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetChartLayerQuery(_DeferredModel):
    """No documentation found for this operation."""
    chart_layer: Annotated[GetChartLayerQueryChartLayerBaseAnnotationChartLayer | GetChartLayerQueryChartLayerBaseDistributionChartLayer | GetChartLayerQueryChartLayerBasePointsChartLayer | GetChartLayerQueryChartLayerBaseSeriesChartLayer | GetChartLayerQueryChartLayerBaseTraceChartLayer, Field(discriminator='typename')] | GetChartLayerQueryChartLayerBaseCatchAll = Field(alias='chartLayer')
    'Get a single chart layer by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_ChartLayer, 'query GetChartLayer($id: ID!) {\n  chartLayer(id: $id) {\n    ...ChartLayer\n    __typename\n  }\n}'))
from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import _DeferredModel, _signature_only
from .chart_layer_annotation_chart_layer import ChartLayerAnnotationChartLayer
from .chart_layer_catch import ChartLayerCatch
from .chart_layer_distribution_chart_layer import ChartLayerDistributionChartLayer
from .chart_layer_points_chart_layer import ChartLayerPointsChartLayer
from .chart_layer_series_chart_layer import ChartLayerSeriesChartLayer
from .chart_layer_trace_chart_layer import ChartLayerTraceChartLayer
from .documents import _fragment_ChartLayer
from .enums import ChartLayerKindChoices
from .offset_pagination_input import OffsetPaginationInput

class ChartLayerFilter(_DeferredModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    id: ID | None = None
    kind: ChartLayerKindChoices | None = None
    and_: 'ChartLayerFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'ChartLayerFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'ChartLayerFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    chart: ID | None = Field(default=None, description='Filter by the chart this layer is drawn in')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, id: 'IDCoercible | None'=None, kind: 'ChartLayerKindChoices | None'=None, and_: 'ChartLayerFilter | None'=None, or_: 'ChartLayerFilter | None'=None, not_: 'ChartLayerFilter | None'=None, distinct: 'bool | None'=None, chart: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChartLayersQueryChartLayersBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class ChartLayersQueryChartLayersBaseAnnotationChartLayer(ChartLayerAnnotationChartLayer, ChartLayersQueryChartLayersBase, _DeferredModel):
    typename: Literal['AnnotationChartLayer'] = Field(alias='__typename', default='AnnotationChartLayer', exclude=True)

class ChartLayersQueryChartLayersBaseDistributionChartLayer(ChartLayerDistributionChartLayer, ChartLayersQueryChartLayersBase, _DeferredModel):
    typename: Literal['DistributionChartLayer'] = Field(alias='__typename', default='DistributionChartLayer', exclude=True)

class ChartLayersQueryChartLayersBasePointsChartLayer(ChartLayerPointsChartLayer, ChartLayersQueryChartLayersBase, _DeferredModel):
    typename: Literal['PointsChartLayer'] = Field(alias='__typename', default='PointsChartLayer', exclude=True)

class ChartLayersQueryChartLayersBaseSeriesChartLayer(ChartLayerSeriesChartLayer, ChartLayersQueryChartLayersBase, _DeferredModel):
    typename: Literal['SeriesChartLayer'] = Field(alias='__typename', default='SeriesChartLayer', exclude=True)

class ChartLayersQueryChartLayersBaseTraceChartLayer(ChartLayerTraceChartLayer, ChartLayersQueryChartLayersBase, _DeferredModel):
    typename: Literal['TraceChartLayer'] = Field(alias='__typename', default='TraceChartLayer', exclude=True)

class ChartLayersQueryChartLayersBaseCatchAll(ChartLayerCatch, ChartLayersQueryChartLayersBase, _DeferredModel):
    """Catch all class for ChartLayersQueryChartLayersBase"""
    typename: str = Field(alias='__typename', exclude=True)

class ChartLayersQuery(_DeferredModel):
    """No documentation found for this operation."""
    chart_layers: tuple[Annotated[ChartLayersQueryChartLayersBaseAnnotationChartLayer | ChartLayersQueryChartLayersBaseDistributionChartLayer | ChartLayersQueryChartLayersBasePointsChartLayer | ChartLayersQueryChartLayersBaseSeriesChartLayer | ChartLayersQueryChartLayersBaseTraceChartLayer, Field(discriminator='typename')] | ChartLayersQueryChartLayersBaseCatchAll, ...] = Field(alias='chartLayers')
    'List layers drawn in charts (a heterogeneous list of layer kinds)'

    class Arguments(_DeferredModel):
        filters: ChartLayerFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_ChartLayer, 'query ChartLayers($filters: ChartLayerFilter, $pagination: OffsetPaginationInput) {\n  chartLayers(filters: $filters, pagination: $pagination) {\n    ...ChartLayer\n    __typename\n  }\n}'))
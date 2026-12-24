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
from .enums import ChartMark, ChartMarkerShape

class UpdateChartLayerInput(_DeferredModel):
    """Input for restyling a chart layer of any kind: view state only. What a layer reads -- its lens and its columns -- is changed by its kind's own update (updateTraceChartLayer, updateSeriesChartLayer, updatePointsChartLayer, updateDistributionChartLayer); where its data sits along the chart's axis is the graph's, changed by editing the registration"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    color: tuple[float, ...] | None = None
    mark: ChartMark | None = None
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    marker_size: float | None = Field(validation_alias=AliasChoices('marker_size', 'markerSize'), serialization_alias='markerSize', default=None)
    marker_shape: ChartMarkerShape | None = Field(validation_alias=AliasChoices('marker_shape', 'markerShape'), serialization_alias='markerShape', default=None)
    value_min: float | None = Field(validation_alias=AliasChoices('value_min', 'valueMin'), serialization_alias='valueMin', default=None)
    value_max: float | None = Field(validation_alias=AliasChoices('value_max', 'valueMax'), serialization_alias='valueMax', default=None)
    autoscale: bool | None = None
    id: ID

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, marker_size: 'float | None'=None, marker_shape: 'ChartMarkerShape | None'=None, value_min: 'float | None'=None, value_max: 'float | None'=None, autoscale: 'bool | None'=None, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateChartLayerMutationUpdateChartLayerBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class UpdateChartLayerMutationUpdateChartLayerBaseAnnotationChartLayer(ChartLayerAnnotationChartLayer, UpdateChartLayerMutationUpdateChartLayerBase, _DeferredModel):
    typename: Literal['AnnotationChartLayer'] = Field(alias='__typename', default='AnnotationChartLayer', exclude=True)

class UpdateChartLayerMutationUpdateChartLayerBaseDistributionChartLayer(ChartLayerDistributionChartLayer, UpdateChartLayerMutationUpdateChartLayerBase, _DeferredModel):
    typename: Literal['DistributionChartLayer'] = Field(alias='__typename', default='DistributionChartLayer', exclude=True)

class UpdateChartLayerMutationUpdateChartLayerBasePointsChartLayer(ChartLayerPointsChartLayer, UpdateChartLayerMutationUpdateChartLayerBase, _DeferredModel):
    typename: Literal['PointsChartLayer'] = Field(alias='__typename', default='PointsChartLayer', exclude=True)

class UpdateChartLayerMutationUpdateChartLayerBaseSeriesChartLayer(ChartLayerSeriesChartLayer, UpdateChartLayerMutationUpdateChartLayerBase, _DeferredModel):
    typename: Literal['SeriesChartLayer'] = Field(alias='__typename', default='SeriesChartLayer', exclude=True)

class UpdateChartLayerMutationUpdateChartLayerBaseTraceChartLayer(ChartLayerTraceChartLayer, UpdateChartLayerMutationUpdateChartLayerBase, _DeferredModel):
    typename: Literal['TraceChartLayer'] = Field(alias='__typename', default='TraceChartLayer', exclude=True)

class UpdateChartLayerMutationUpdateChartLayerBaseCatchAll(ChartLayerCatch, UpdateChartLayerMutationUpdateChartLayerBase, _DeferredModel):
    """Catch all class for UpdateChartLayerMutationUpdateChartLayerBase"""
    typename: str = Field(alias='__typename', exclude=True)

class UpdateChartLayerMutation(_DeferredModel):
    """ View state only: a layer's kind and its source are fixed at creation."""
    update_chart_layer: Annotated[UpdateChartLayerMutationUpdateChartLayerBaseAnnotationChartLayer | UpdateChartLayerMutationUpdateChartLayerBaseDistributionChartLayer | UpdateChartLayerMutationUpdateChartLayerBasePointsChartLayer | UpdateChartLayerMutationUpdateChartLayerBaseSeriesChartLayer | UpdateChartLayerMutationUpdateChartLayerBaseTraceChartLayer, Field(discriminator='typename')] | UpdateChartLayerMutationUpdateChartLayerBaseCatchAll = Field(alias='updateChartLayer')
    'Restyle a chart layer of any kind: name, visibility, order, opacity, colour and its look'

    class Arguments(_DeferredModel):
        input: UpdateChartLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_ChartLayer, 'mutation UpdateChartLayer($input: UpdateChartLayerInput!) {\n  updateChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'))
from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .chart_layer_trace_chart_layer import ChartLayerTraceChartLayer
from .documents import _fragment_ChartLayer
from .enums import ChartMark, ChartMarkerShape

class UpdateTraceChartLayerInput(_DeferredModel):
    """Retune a trace: draw another array lens along the chart's axis, or change how it is drawn"""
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
    lens: ID | None = None

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, marker_size: 'float | None'=None, marker_shape: 'ChartMarkerShape | None'=None, value_min: 'float | None'=None, value_max: 'float | None'=None, autoscale: 'bool | None'=None, id: 'IDCoercible', lens: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateTraceChartLayerMutation(_DeferredModel):
    """ What a layer reads is its kind's own update, as for a scene's layers: another lens, other
 columns, another grouping or bin count. Each also takes the look."""
    update_trace_chart_layer: ChartLayerTraceChartLayer = Field(alias='updateTraceChartLayer')
    "Retune a trace: draw another array lens along the chart's axis, or restyle it"

    class Arguments(_DeferredModel):
        input: UpdateTraceChartLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_ChartLayer, 'mutation UpdateTraceChartLayer($input: UpdateTraceChartLayerInput!) {\n  updateTraceChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'))
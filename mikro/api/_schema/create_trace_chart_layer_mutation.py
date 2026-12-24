from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .chart_layer_trace_chart_layer import ChartLayerTraceChartLayer
from .documents import _fragment_ChartLayer
from .enums import ChartMark, ChartMarkerShape

class CreateTraceChartLayerInput(_DeferredModel):
    """Input for drawing an array as a trace in a chart. The lens must leave one metric axis free -- the one the graph lays along the chart's axis -- and may leave one CHANNEL or INDEX axis free beside it, drawn as one line per position; every other axis must be sliced to a single position. The lens' data must already be registered into the chart's world: this writes no edge"""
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
    chart: ID
    lens: ID

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, marker_size: 'float | None'=None, marker_shape: 'ChartMarkerShape | None'=None, value_min: 'float | None'=None, value_max: 'float | None'=None, chart: 'IDCoercible', lens: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateTraceChartLayerMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_trace_chart_layer: ChartLayerTraceChartLayer = Field(alias='createTraceChartLayer')
    "Draw an array as a trace in a chart: a lens with one metric axis free, laid along the chart's axis by the graph, and optionally one CHANNEL or INDEX axis free as one line per position"

    class Arguments(_DeferredModel):
        input: CreateTraceChartLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_ChartLayer, 'mutation CreateTraceChartLayer($input: CreateTraceChartLayerInput!) {\n  createTraceChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'))
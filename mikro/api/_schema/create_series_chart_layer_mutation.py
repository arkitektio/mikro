from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .chart_layer_series_chart_layer import ChartLayerSeriesChartLayer
from .documents import _fragment_ChartLayer
from .enums import ChartMark, ChartMarkerShape

class CreateSeriesChartLayerInput(_DeferredModel):
    """Input for drawing a table as a series in a chart: one numeric column read as the value against the coordinate column the graph lays along the chart's axis. The coordinate column is not named here -- it is whichever of the table's coordinate columns its registration maps onto the chart's axis. The table must already be registered into the chart's world: this writes no edge"""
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
    value_column: str | None = Field(validation_alias=AliasChoices('value_column', 'valueColumn'), serialization_alias='valueColumn', default=None)

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, marker_size: 'float | None'=None, marker_shape: 'ChartMarkerShape | None'=None, value_min: 'float | None'=None, value_max: 'float | None'=None, chart: 'IDCoercible', lens: 'IDCoercible', value_column: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSeriesChartLayerMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_series_chart_layer: ChartLayerSeriesChartLayer = Field(alias='createSeriesChartLayer')
    "Draw a table as a series in a chart: one numeric column as the value, against the coordinate column the graph lays along the chart's axis"

    class Arguments(_DeferredModel):
        input: CreateSeriesChartLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_ChartLayer, 'mutation CreateSeriesChartLayer($input: CreateSeriesChartLayerInput!) {\n  createSeriesChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'))
from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .chart_layer_points_chart_layer import ChartLayerPointsChartLayer
from .documents import _fragment_ChartLayer
from .enums import ChartMark, ChartMarkerShape

class CreatePointsChartLayerInput(_DeferredModel):
    """Input for drawing a table's rows as points in a chart: each row at the values of `xColumn` and `yColumn` (and `zColumn` for depth) -- nuclei at their `area` and `volume`. The rows are placed in the chart's world (whose rows); the columns' units are its drawn axes, and a second layer's must convert to them. Writes no edge"""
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
    x_column: str = Field(validation_alias=AliasChoices('x_column', 'xColumn'), serialization_alias='xColumn')
    y_column: str = Field(validation_alias=AliasChoices('y_column', 'yColumn'), serialization_alias='yColumn')
    z_column: str | None = Field(validation_alias=AliasChoices('z_column', 'zColumn'), serialization_alias='zColumn', default=None)

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, marker_size: 'float | None'=None, marker_shape: 'ChartMarkerShape | None'=None, value_min: 'float | None'=None, value_max: 'float | None'=None, chart: 'IDCoercible', lens: 'IDCoercible', x_column: 'str', y_column: 'str', z_column: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreatePointsChartLayerMutation(_DeferredModel):
    """ A value layer: a table lens' rows, placed in the chart's world, at
 the values of two or three columns -- a scatter."""
    create_points_chart_layer: ChartLayerPointsChartLayer = Field(alias='createPointsChartLayer')
    "Draw a table lens' rows as points in a chart: placed in its world (whose rows), each drawn at the values of two columns (a scatter), or three for depth"

    class Arguments(_DeferredModel):
        input: CreatePointsChartLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_ChartLayer, 'mutation CreatePointsChartLayer($input: CreatePointsChartLayerInput!) {\n  createPointsChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'))
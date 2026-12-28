from collections.abc import Iterable
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .chart_layer_points_chart_layer import ChartLayerPointsChartLayer
from .documents import _fragment_ChartLayer
from .enums import ChartMark, ChartMarkerShape

class UpdatePointsChartLayerInput(_DeferredModel):
    """Retune a points layer: plot other columns, or another table lens' rows, or change how they are drawn"""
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
    x_column: str | None = Field(validation_alias=AliasChoices('x_column', 'xColumn'), serialization_alias='xColumn', default=None)
    y_column: str | None = Field(validation_alias=AliasChoices('y_column', 'yColumn'), serialization_alias='yColumn', default=None)
    z_column: str | None = Field(validation_alias=AliasChoices('z_column', 'zColumn'), serialization_alias='zColumn', default=None)
    clear_z_column: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('clear_z_column', 'clearZColumn'), serialization_alias='clearZColumn', default=None)
    'Default: False'

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, marker_size: 'float | None'=None, marker_shape: 'ChartMarkerShape | None'=None, value_min: 'float | None'=None, value_max: 'float | None'=None, autoscale: 'bool | None'=None, id: 'IDCoercible', lens: 'IDCoercible | None'=None, x_column: 'str | None'=None, y_column: 'str | None'=None, z_column: 'str | None'=None, clear_z_column: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdatePointsChartLayerMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_points_chart_layer: ChartLayerPointsChartLayer = Field(alias='updatePointsChartLayer')
    "Retune a points layer: plot other columns or another table lens' rows, or restyle it"

    class Arguments(_DeferredModel):
        input: UpdatePointsChartLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_ChartLayer, 'mutation UpdatePointsChartLayer($input: UpdatePointsChartLayerInput!) {\n  updatePointsChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'))
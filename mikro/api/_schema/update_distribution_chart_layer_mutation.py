from collections.abc import Iterable
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .chart_layer_distribution_chart_layer import ChartLayerDistributionChartLayer
from .documents import _fragment_ChartLayer
from .enums import ChartMark

class UpdateDistributionChartLayerInput(_DeferredModel):
    """Retune a distribution: summarise another column, group it otherwise, bin it otherwise, or draw it as a histogram or a box"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    color: tuple[float, ...] | None = None
    mark: ChartMark | None = None
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    id: ID
    lens: ID | None = None
    value_column: str | None = Field(validation_alias=AliasChoices('value_column', 'valueColumn'), serialization_alias='valueColumn', default=None)
    group_column: str | None = Field(validation_alias=AliasChoices('group_column', 'groupColumn'), serialization_alias='groupColumn', default=None)
    bins: int | None = None
    clear_group_column: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('clear_group_column', 'clearGroupColumn'), serialization_alias='clearGroupColumn', default=None)
    'Default: False'
    clear_bins: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('clear_bins', 'clearBins'), serialization_alias='clearBins', default=None)
    'Default: False'

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, id: 'IDCoercible', lens: 'IDCoercible | None'=None, value_column: 'str | None'=None, group_column: 'str | None'=None, bins: 'int | None'=None, clear_group_column: 'bool'=..., clear_bins: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateDistributionChartLayerMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_distribution_chart_layer: ChartLayerDistributionChartLayer = Field(alias='updateDistributionChartLayer')
    'Retune a distribution: summarise another column, regroup or rebin it, switch between histogram and box, or restyle it'

    class Arguments(_DeferredModel):
        input: UpdateDistributionChartLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_ChartLayer, 'mutation UpdateDistributionChartLayer($input: UpdateDistributionChartLayerInput!) {\n  updateDistributionChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'))
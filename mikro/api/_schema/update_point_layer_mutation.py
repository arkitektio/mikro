from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Layer
from .enums import ColorMap
from .label_color_by_input import LabelColorByInput
from .label_filter_by_input import LabelFilterByInput
from .layer_point_layer import LayerPointLayer

class UpdatePointLayerInput(_DeferredModel):
    """Retune a point layer after creation -- above all, switch or republish its colour picker"""
    id: ID
    color_bys: tuple[LabelColorByInput, ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None)
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None)
    filter_bys: tuple[LabelFilterByInput, ...] | None = Field(validation_alias=AliasChoices('filter_bys', 'filterBys'), serialization_alias='filterBys', default=None)
    active_filter_bys: tuple[int, ...] | None = Field(validation_alias=AliasChoices('active_filter_bys', 'activeFilterBys'), serialization_alias='activeFilterBys', default=None)
    size_column: str | None = Field(validation_alias=AliasChoices('size_column', 'sizeColumn'), serialization_alias='sizeColumn', default=None)
    point_size: float | None = Field(validation_alias=AliasChoices('point_size', 'pointSize'), serialization_alias='pointSize', default=None)
    colormap: ColorMap | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', color_bys: 'Iterable[LabelColorByInput] | None'=None, active_color_by: 'int | None'=None, filter_bys: 'Iterable[LabelFilterByInput] | None'=None, active_filter_bys: 'Iterable[int] | None'=None, size_column: 'str | None'=None, point_size: 'float | None'=None, colormap: 'ColorMap | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdatePointLayerMutation(_DeferredModel):
    """ Retune it afterwards — above all, switch or republish its colour picker. The
 pickers are replaced wholesale: `[]` clears, an omitted field leaves alone."""
    update_point_layer: LayerPointLayer = Field(alias='updatePointLayer')
    'Retune a point layer after creation -- above all, switch or republish its colour picker.'

    class Arguments(_DeferredModel):
        input: UpdatePointLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation UpdatePointLayer($input: UpdatePointLayerInput!) {\n  updatePointLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
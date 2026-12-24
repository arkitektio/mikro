from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_Layer
from .enums import Blending, ColorMap
from .label_color_by_input import LabelColorByInput
from .label_filter_by_input import LabelFilterByInput
from .layer_point_layer import LayerPointLayer

class CreatePointLayerInput(BaseModel):
    """Create a layer that renders a point cloud (e.g. SMLM localisations, centroids) from a table dataset"""
    scene: ID
    lens: ID
    color_bys: tuple['LabelColorByInput', ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None)
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None)
    filter_bys: tuple['LabelFilterByInput', ...] | None = Field(validation_alias=AliasChoices('filter_bys', 'filterBys'), serialization_alias='filterBys', default=None)
    active_filter_bys: tuple[int, ...] | None = Field(validation_alias=AliasChoices('active_filter_bys', 'activeFilterBys'), serialization_alias='activeFilterBys', default=None)
    size_column: str | None = Field(validation_alias=AliasChoices('size_column', 'sizeColumn'), serialization_alias='sizeColumn', default=None)
    point_size: float | None = Field(validation_alias=AliasChoices('point_size', 'pointSize'), serialization_alias='pointSize', default=None)
    colormap: ColorMap | None = None
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', lens: 'IDCoercible', color_bys: 'Iterable[LabelColorByInput] | None'=None, active_color_by: 'int | None'=None, filter_bys: 'Iterable[LabelFilterByInput] | None'=None, active_filter_bys: 'Iterable[int] | None'=None, size_column: 'str | None'=None, point_size: 'float | None'=None, colormap: 'ColorMap | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreatePointLayerMutation(BaseModel):
    """ A point cloud drawn from a table dataset's coordinate columns. Its objects ARE
 rows of that table, so a colouring by one of its own columns needs no FIELD
 edge — which is the one way this layer differs from the other two kinds."""
    create_point_layer: LayerPointLayer = Field(alias='createPointLayer')
    'Create a layer that renders a point cloud (e.g. SMLM localisations, centroids) from columns of a table'

    class Arguments(BaseModel):
        input: CreatePointLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation CreatePointLayer($input: CreatePointLayerInput!) {\n  createPointLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
CreatePointLayerInput.model_rebuild()
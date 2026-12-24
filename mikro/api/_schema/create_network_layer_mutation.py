from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_Layer
from .enums import Blending
from .layer_network_layer import LayerNetworkLayer
from .network_color_by_input import NetworkColorByInput
from .network_filter_by_input import NetworkFilterByInput

class CreateNetworkLayerInput(BaseModel):
    """Input for drawing a network collection -- a traced arbor, a vessel tree, a connectome -- in a scene. Its segments are drawn as camera-facing quads rather than GL lines, which is what makes a width in scene units meaningful at all"""
    scene: ID
    lens: ID
    material_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('material_color', 'materialColor'), serialization_alias='materialColor', default=None)
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    node_size_column: str | None = Field(validation_alias=AliasChoices('node_size_column', 'nodeSizeColumn'), serialization_alias='nodeSizeColumn', default=None)
    edge_width_column: str | None = Field(validation_alias=AliasChoices('edge_width_column', 'edgeWidthColumn'), serialization_alias='edgeWidthColumn', default=None)
    directed: bool | None = None
    show_nodes: bool | None = Field(validation_alias=AliasChoices('show_nodes', 'showNodes'), serialization_alias='showNodes', default=None)
    max_level: int | None = Field(validation_alias=AliasChoices('max_level', 'maxLevel'), serialization_alias='maxLevel', default=None)
    color_bys: tuple['NetworkColorByInput', ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None)
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None)
    filter_bys: tuple['NetworkFilterByInput', ...] | None = Field(validation_alias=AliasChoices('filter_bys', 'filterBys'), serialization_alias='filterBys', default=None)
    active_filter_bys: tuple[int, ...] | None = Field(validation_alias=AliasChoices('active_filter_bys', 'activeFilterBys'), serialization_alias='activeFilterBys', default=None)
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', lens: 'IDCoercible', material_color: 'Iterable[int] | None'=None, line_width: 'float | None'=None, node_size_column: 'str | None'=None, edge_width_column: 'str | None'=None, directed: 'bool | None'=None, show_nodes: 'bool | None'=None, max_level: 'int | None'=None, color_bys: 'Iterable[NetworkColorByInput] | None'=None, active_color_by: 'int | None'=None, filter_bys: 'Iterable[NetworkFilterByInput] | None'=None, active_filter_bys: 'Iterable[int] | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateNetworkLayerMutation(BaseModel):
    """ A node/edge network -- a traced arbor, a vessel tree, a connectome -- rather than a surface.
 Its own mutation and not a mesh layer with a flag, for the reason the two collections are two
 stores: konnektion holds a segment list and fabriks a triangle list, and nothing about either
 blob distinguishes them once they are the same field."""
    create_network_layer: LayerNetworkLayer = Field(alias='createNetworkLayer')
    'Create a layer that renders a node/edge network -- a traced arbor, a vessel tree, a connectome -- in a scene'

    class Arguments(BaseModel):
        input: CreateNetworkLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation CreateNetworkLayer($input: CreateNetworkLayerInput!) {\n  createNetworkLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
CreateNetworkLayerInput.model_rebuild()
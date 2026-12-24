from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_Layer
from .enums import Blending, MeshShading
from .layer_mesh_layer import LayerMeshLayer
from .mesh_color_by_input import MeshColorByInput
from .mesh_filter_by_input import MeshFilterByInput

class CreateMeshLayerInput(BaseModel):
    """Create a layer that renders a mesh collection (surface reconstructions / isosurfaces) in a scene. The collection's own coordinate system is the layer's space, so it must already have a path to the scene's world"""
    scene: ID
    lens: ID
    material_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('material_color', 'materialColor'), serialization_alias='materialColor', default=None)
    wireframe: bool | None = None
    shading: MeshShading | None = None
    max_level: int | None = Field(validation_alias=AliasChoices('max_level', 'maxLevel'), serialization_alias='maxLevel', default=None)
    color_bys: tuple['MeshColorByInput', ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None)
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None)
    filter_bys: tuple['MeshFilterByInput', ...] | None = Field(validation_alias=AliasChoices('filter_bys', 'filterBys'), serialization_alias='filterBys', default=None)
    active_filter_bys: tuple[int, ...] | None = Field(validation_alias=AliasChoices('active_filter_bys', 'activeFilterBys'), serialization_alias='activeFilterBys', default=None)
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', lens: 'IDCoercible', material_color: 'Iterable[int] | None'=None, wireframe: 'bool | None'=None, shading: 'MeshShading | None'=None, max_level: 'int | None'=None, color_bys: 'Iterable[MeshColorByInput] | None'=None, active_color_by: 'int | None'=None, filter_bys: 'Iterable[MeshFilterByInput] | None'=None, active_filter_bys: 'Iterable[int] | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateMeshLayerMutation(BaseModel):
    """No documentation found for this operation."""
    create_mesh_layer: LayerMeshLayer = Field(alias='createMeshLayer')
    'Create a layer that renders a 3D mesh (surface reconstruction / isosurface) in a scene'

    class Arguments(BaseModel):
        input: CreateMeshLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation CreateMeshLayer($input: CreateMeshLayerInput!) {\n  createMeshLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
CreateMeshLayerInput.model_rebuild()
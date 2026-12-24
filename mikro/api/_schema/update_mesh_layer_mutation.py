from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Layer
from .enums import Blending, MeshShading
from .layer_mesh_layer import LayerMeshLayer
from .mesh_color_by_input import MeshColorByInput
from .mesh_filter_by_input import MeshFilterByInput

class UpdateMeshLayerInput(_DeferredModel):
    """Retune how a mesh layer is drawn. A patch: an OMITTED field keeps its current value, so switching the colouring cannot silently drop the material or the wireframe -- while an explicit `null` CLEARS the fields whose null means something. The collection and the scene are not editable -- a layer renders what it was created to render"""
    id: ID = Field(description='The ID of the mesh layer to update')
    material_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('material_color', 'materialColor'), serialization_alias='materialColor', default=None, description='Material (surface) color of the mesh, as RGBA')
    wireframe: bool | None = Field(default=None, description='Whether to render the mesh as a wireframe')
    shading: MeshShading | None = Field(default=None, description='How the surface is lit')
    max_level: int | None = Field(validation_alias=AliasChoices('max_level', 'maxLevel'), serialization_alias='maxLevel', default=None, description="The deepest octree level this layer may load, capping detail against the collection's declared `grid.levels`. A budget, not a choice of level: which level a viewer fetches still follows from the zoom. Null lets the viewer decide. Raising, lowering AND removing all work now: an omitted field keeps the cap, an explicit `null` removes it. That distinction used to be unavailable to a scalar -- the pickers escaped it by being lists, where `[]` is a value that says 'none'")
    color_bys: tuple[MeshColorByInput, ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None, description='The colourings this layer offers, in the order a picker should show them -- volume through a continuous colormap, cell type through a qualitative one -- instead of the flat `materialColor`. Each names a table reachable from this collection by a FIELD edge (author it with `createTableDataset(keyedBy: {kind: MESH_COLLECTION})`) and a column that table declares, because a colorBy naming an unrelated table is not a preference to hold onto until the edge shows up, it is a join nothing can execute. Which entry is drawn is `activeColorBy`; publishing a picker is not the same as choosing within it. Replaces the published picker wholesale: its order is the display order, so there is nothing to merge on. Pass `[]` to remove every colouring and fall back to `materialColor`')
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None, description='Which entry of `colorBys` is drawn, as an index into it. Null draws the flat `materialColor` -- what having no colouring has always meant. Pass `null` to publish the picker and draw none of it; omit to leave the choice alone. Re-checked against the picker being written, never the stored one. If a new `colorBys` no longer holds the entry that was active, the layer falls back to `materialColor` -- name `activeColorBy` in the same call to point at another entry instead')
    filter_bys: tuple[MeshFilterByInput, ...] | None = Field(validation_alias=AliasChoices('filter_bys', 'filterBys'), serialization_alias='filterBys', default=None, description="The filters this layer offers, in the order a picker should show them -- 'large cells', 'not debris' -- each keeping or dropping objects by a column of a table this collection's FIELD edge keys into. Which half of the rule applies follows from the column's declared role: `min`/`max` bounds over a measure column, an explicit `values` set over a categorical one. Two entries may share a column, because two ranges over one measure are two different rules. Which of them are actually applied is `activeFilterBys`. Replaces the published filters wholesale, as `colorBys` does. Pass `[]` to remove every rule and draw all objects")
    active_filter_bys: tuple[int, ...] | None = Field(validation_alias=AliasChoices('active_filter_bys', 'activeFilterBys'), serialization_alias='activeFilterBys', default=None, description='Which entries of `filterBys` are applied, as indices into it. Several at once is the normal case -- they combine with AND, and an object is drawn when every active rule keeps it. Empty applies none of them, so everything draws. Re-checked against the filters being written: a new `filterBys` that no longer holds an applied rule drops it from this set rather than leaving it dangling')
    blending: Blending | None = Field(default=None, description='Layer-level blend mode')
    opacity: float | None = Field(default=None, description='Layer alpha for alpha-over compositing, from 0 (transparent) to 1 (opaque)')
    visible: bool | None = Field(default=None, description='Whether the layer participates in compositing')
    order: int | None = Field(default=None, description='Explicit z-index for back-to-front compositing')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', material_color: 'Iterable[int] | None'=None, wireframe: 'bool | None'=None, shading: 'MeshShading | None'=None, max_level: 'int | None'=None, color_bys: 'Iterable[MeshColorByInput] | None'=None, active_color_by: 'int | None'=None, filter_bys: 'Iterable[MeshFilterByInput] | None'=None, active_filter_bys: 'Iterable[int] | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateMeshLayerMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_mesh_layer: LayerMeshLayer = Field(alias='updateMeshLayer')
    'Retune how a mesh layer is drawn: its material, wireframe, compositing, and which table column colours its objects. A patch -- an omitted field keeps its value'

    class Arguments(_DeferredModel):
        input: UpdateMeshLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation UpdateMeshLayer($input: UpdateMeshLayerInput!) {\n  updateMeshLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
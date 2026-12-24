from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Layer
from .enums import Blending
from .layer_network_layer import LayerNetworkLayer
from .network_color_by_input import NetworkColorByInput
from .network_filter_by_input import NetworkFilterByInput

class UpdateNetworkLayerInput(_DeferredModel):
    """Retune how a network layer is drawn. A patch: an OMITTED field keeps its current value. The collection and the scene are not editable -- a layer renders what it was created to render"""
    id: ID = Field(description='The ID of the network layer to update')
    material_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('material_color', 'materialColor'), serialization_alias='materialColor', default=None, description='The flat colour of every segment, as RGBA')
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None, description="The flat width of every segment, in scene units -- the world's spatial-axis unit, which is a well-defined length for a layer only when its `placementInvariance` is SIMILARITY or better (RFC-8). The fallback: `nodeSizeColumn` and `edgeWidthColumn` override it where they are set. An explicit `null` clears it")
    node_size_column: str | None = Field(validation_alias=AliasChoices('node_size_column', 'nodeSizeColumn'), serialization_alias='nodeSizeColumn', default=None, description="The per-node column giving each node's radius, so a segment **tapers** between its endpoints. This is the shape traced morphology actually has -- a dendrite's calibre is a measurement per node, not per branch -- and it is why this wins over `edgeWidthColumn` when both are given: a per-node profile is strictly the more specific statement. An explicit `null` clears it, falling back to `edgeWidthColumn` and then to `lineWidth`")
    edge_width_column: str | None = Field(validation_alias=AliasChoices('edge_width_column', 'edgeWidthColumn'), serialization_alias='edgeWidthColumn', default=None, description="The per-edge column giving each segment one uniform width -- a connectome's weight, a vessel segment's calibre where the tracer recorded one per segment rather than per node. Ignored when `nodeSizeColumn` is set. An explicit `null` clears it")
    directed: bool | None = Field(default=None, description="Whether to draw each edge's direction, e.g. as arrowheads. **A render setting, never a fact about the graph**: an edge is always stored source-to-target, so the direction is in the data whether or not it is drawn. A traced arbor is directed away from the soma and usually drawn without arrows; a connectome usually with them")
    show_nodes: bool | None = Field(validation_alias=AliasChoices('show_nodes', 'showNodes'), serialization_alias='showNodes', default=None, description='Whether to draw a glyph at each node as well as the segments')
    max_level: int | None = Field(validation_alias=AliasChoices('max_level', 'maxLevel'), serialization_alias='maxLevel', default=None, description="The deepest octree level this layer may load, capping detail against the collection's declared `grid.levels`. A budget, not a choice of level: which level a viewer fetches still follows from the zoom. Null lets the viewer decide. Commonly moot here -- a traced arbor is usually a single-level collection, because konnektion picks its depth from the data. An omitted field keeps the cap, an explicit `null` removes it")
    color_bys: tuple[NetworkColorByInput, ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None, description="The colourings this layer offers, in the order a picker should show them, instead of the flat `materialColor`. Three entry kinds: a COLUMN entry colours whole objects by a table reachable from this collection by a FIELD edge (author it with `createTableDataset(keyedBy: {kind: NETWORK_COLLECTION})` -- the table's rows are keyed by **object** ids, one per filament or arbor); a SPARSE entry colours objects by one slice of a matrix those ids index; and a GRAPH entry -- this kind's own -- colours per **node**, by a value the collection itself carries: Strahler order, degree, depth, component, a stored radius, or a writer's own column, exactly the set the collection's manifest declares and `networkColorByOptions` offers. Which entry is drawn is `activeColorBy`; publishing a picker is not the same as choosing within it. Replaces the published picker wholesale: its order is the display order, so there is nothing to merge on. Pass `[]` to remove every colouring and fall back to `materialColor`")
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None, description='Which entry of `colorBys` is drawn, as an index into it. Null draws the flat `materialColor` -- what having no colouring has always meant. Pass `null` to publish the picker and draw none of it; omit to leave the choice alone. Re-checked against the picker being written, never the stored one. If a new `colorBys` no longer holds the entry that was active, the layer falls back to `materialColor` -- name `activeColorBy` in the same call to point at another entry instead')
    filter_bys: tuple[NetworkFilterByInput, ...] | None = Field(validation_alias=AliasChoices('filter_bys', 'filterBys'), serialization_alias='filterBys', default=None, description="The filters this layer offers, in the order a picker should show them. A COLUMN or SPARSE rule keeps or drops whole objects; a GRAPH rule -- always `min`/`max` bounds over a per-node value the collection carries -- hides individual nodes and segments, which is what 'trunk only' (Strahler order at least 3) means on an arbor. Which of them are actually applied is `activeFilterBys`. Replaces the published filters wholesale, as `colorBys` does. Pass `[]` to remove every rule and draw everything")
    active_filter_bys: tuple[int, ...] | None = Field(validation_alias=AliasChoices('active_filter_bys', 'activeFilterBys'), serialization_alias='activeFilterBys', default=None, description='Which entries of `filterBys` are applied, as indices into it. Several at once is the normal case -- they combine with AND, and something is drawn when every active rule keeps it. Empty applies none of them, so everything draws. Re-checked against the filters being written: a new `filterBys` that no longer holds an applied rule drops it from this set rather than leaving it dangling')
    blending: Blending | None = Field(default=None, description='Layer-level blend mode')
    opacity: float | None = Field(default=None, description='Layer alpha, from 0 to 1')
    visible: bool | None = Field(default=None, description='Whether the layer participates in compositing')
    order: int | None = Field(default=None, description='Explicit z-index for back-to-front compositing')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', material_color: 'Iterable[int] | None'=None, line_width: 'float | None'=None, node_size_column: 'str | None'=None, edge_width_column: 'str | None'=None, directed: 'bool | None'=None, show_nodes: 'bool | None'=None, max_level: 'int | None'=None, color_bys: 'Iterable[NetworkColorByInput] | None'=None, active_color_by: 'int | None'=None, filter_bys: 'Iterable[NetworkFilterByInput] | None'=None, active_filter_bys: 'Iterable[int] | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateNetworkLayerMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_network_layer: LayerNetworkLayer = Field(alias='updateNetworkLayer')
    'Retune how a network layer is drawn: its colour, its widths, whether direction and nodes are drawn, and the compositing it takes part in. A patch -- an omitted field keeps its value'

    class Arguments(_DeferredModel):
        input: UpdateNetworkLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation UpdateNetworkLayer($input: UpdateNetworkLayerInput!) {\n  updateNetworkLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
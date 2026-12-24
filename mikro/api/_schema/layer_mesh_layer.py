from mikro.traits import MeshCollectionTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .enums import ColorMap, ColorSourceKind, MeshShading, PlacementState, PlacementValidity
from .layer_base import LayerBase

class LayerMeshLensWindows(_DeferredModel):
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class LayerMeshLens(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[LayerMeshLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class LayerCollection(MeshCollectionTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/meshcollection']] = '@mikro/meshcollection'
    typename: Literal['MeshCollection'] = Field(alias='__typename', default='MeshCollection', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    label: str
    "What to call this collection: its name, or its store's key when it has none"
    model_config = ConfigDict(frozen=True)

class LayerColorBysJoinPath(_DeferredModel):
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerColorBys(_DeferredModel):
    """One entry of a mesh layer's picker: color the collection's objects by a column of the table its FIELD edge keys into, instead of by the layer's flat material color. The same shape `LabelColorBy` carries, and the same relation -- a collection's ids reach a table exactly as a mask's pixel values do -- plus the caption a picker needs"""
    typename: Literal['MeshColorBy'] = Field(alias='__typename', default='MeshColorBy', exclude=True)
    kind: ColorSourceKind
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    lens: ID | None = Field(default=None)
    join_path: tuple[LayerColorBysJoinPath, ...] = Field(alias='joinPath')
    colormap: ColorMap | None = Field(default=None)
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerFilterBysJoinPath(_DeferredModel):
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerFilterBys(_DeferredModel):
    """One entry of a mesh layer's filter picker: draw only the objects whose row in the keyed table satisfies this rule. The sibling of `MeshColorBy` over the same FIELD edge -- same table, same column check -- deciding whether an object is drawn rather than what colour it takes"""
    typename: Literal['MeshFilterBy'] = Field(alias='__typename', default='MeshFilterBy', exclude=True)
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    join_path: tuple[LayerFilterBysJoinPath, ...] = Field(alias='joinPath')
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    values: tuple[str, ...] | None = Field(default=None)
    exclude: bool
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerMeshLayer(LayerBase, _DeferredModel):
    """A layer that renders a 3D mesh (surface reconstruction / isosurface) placed and styled in a scene."""
    typename: Literal['MeshLayer'] = Field(alias='__typename', default='MeshLayer', exclude=True)
    mesh_lens: LayerMeshLens = Field(alias='meshLens')
    'The mesh lens this layer draws through'
    collection: LayerCollection | None = Field(default=None)
    "The immutable, coordinate-system-anchored mesh collection this layer renders: the container of the lens. Its geometry is fetched from the collection's Parquet catalog, not through this API"
    material_color: tuple[int, ...] | None = Field(default=None, alias='materialColor')
    wireframe: bool
    shading: MeshShading
    max_level: int | None = Field(default=None, alias='maxLevel')
    color_bys: tuple[LayerColorBys, ...] = Field(alias='colorBys')
    "The colourings this layer offers, in the order a picker should show them. Each is a column of a table this collection's FIELD edge keys into, already checked to be reachable and to exist. Empty means there is nothing to pick and the material color is the rendering"
    active_color_by: int | None = Field(default=None, alias='activeColorBy')
    'Which entry of `colorBys` is drawn, as an index into it. Null means the flat `materialColor` is what is drawn -- the distinction between a surface and a measurement rendered on one'
    filter_bys: tuple[LayerFilterBys, ...] = Field(alias='filterBys')
    "The filters this layer offers, in the order a picker should show them. Each keeps or drops objects by a column of a table this collection's FIELD edge keys into, already checked to be reachable and to exist. Empty means nothing is offered and every object draws"
    active_filter_bys: tuple[int, ...] = Field(alias='activeFilterBys')
    'Which entries of `filterBys` are applied, as indices into it. They combine with AND: an object is drawn when every active rule keeps it. Empty applies none of them, so everything draws'
    placement: PlacementState
    "Whether this layer has a place in its scene's world, and if not, why not. A null `pathToWorld` means three different things -- nobody has registered this data yet, its geometry did not survive the operation that produced it and it can never be placed, or it is registered per index and you have not said which index -- and a client should not have to guess which. UNREGISTERED is a gap to close; UNMAPPABLE is a fact to badge; CONDITIONAL is a placement to ask again for with `at`. Pass the same `at` you would pass `pathToWorld` to be told about that coordinate. Derived, never stored"
    placement_validity: PlacementValidity = Field(alias='placementValidity')
    "How much this layer's placement is actually known: the weakest edge on its path to world. UNKNOWN while the path rests on an edge a client marked as guessed, and when there is no path at all; MANUAL once someone authored the registration; VALIDATED once it was checked, and by construction when the path is empty -- data in its own space is placed exactly. A layer placed per index reports one of its scoped routes rather than UNKNOWN; pass `at` for that coordinate's exact answer. Derived, never stored -- and distinct from a single edge's `validity`: this is the minimum over the whole path"
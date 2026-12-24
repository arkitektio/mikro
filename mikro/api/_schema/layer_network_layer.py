from mikro.traits import NetworkCollectionTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .enums import ColorMap, ColorSourceKind, FrameRelation, GraphTarget, PlacementState, PlacementValidity, TransformInvariance
from .layer_base import LayerBase

class LayerNetworkLensWindows(_DeferredModel):
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class LayerNetworkLens(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[LayerNetworkLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class LayerNetworkCollection(NetworkCollectionTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networkcollection']] = '@mikro/networkcollection'
    typename: Literal['NetworkCollection'] = Field(alias='__typename', default='NetworkCollection', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class LayerNetworkColorBysJoinPath(_DeferredModel):
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerNetworkColorBys(_DeferredModel):
    """One entry of a network layer's colour picker. Three kinds where the other pickers have two: COLUMN and SPARSE colour whole objects exactly as a mesh's do, and GRAPH -- this layer kind's own -- colours per node, by a value the collection itself carries (Strahler order, degree, depth, component, a stored radius, a writer's own column). Computed once on the full level-0 graph and only ever subset, so the value is the same at every level a node survives to"""
    typename: Literal['NetworkColorBy'] = Field(alias='__typename', default='NetworkColorBy', exclude=True)
    kind: ColorSourceKind
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    lens: ID | None = Field(default=None)
    attribute: str | None = Field(default=None)
    target: GraphTarget | None = Field(default=None)
    join_path: tuple[LayerNetworkColorBysJoinPath, ...] = Field(alias='joinPath')
    colormap: ColorMap | None = Field(default=None)
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerNetworkFilterBysJoinPath(_DeferredModel):
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerNetworkFilterBys(_DeferredModel):
    """One entry of a network layer's filter picker. A COLUMN or SPARSE rule keeps or drops whole objects, exactly as a mesh's does; a GRAPH rule -- always `min`/`max` bounds over a per-node value the collection carries -- hides individual nodes and segments, which is what 'trunk only' means on an arbor"""
    typename: Literal['NetworkFilterBy'] = Field(alias='__typename', default='NetworkFilterBy', exclude=True)
    kind: ColorSourceKind
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    lens: ID | None = Field(default=None)
    attribute: str | None = Field(default=None)
    target: GraphTarget | None = Field(default=None)
    join_path: tuple[LayerNetworkFilterBysJoinPath, ...] = Field(alias='joinPath')
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    values: tuple[str, ...] | None = Field(default=None)
    exclude: bool
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerNetworkLayer(LayerBase, _DeferredModel):
    """A layer that renders a node/edge network -- a traced arbor, a vessel tree, a connectome -- placed and styled in a scene. Its segments are drawn as camera-facing quads rather than GL lines, which is what makes a width in scene units meaningful."""
    typename: Literal['NetworkLayer'] = Field(alias='__typename', default='NetworkLayer', exclude=True)
    network_lens: LayerNetworkLens = Field(alias='networkLens')
    'The network lens this layer draws through'
    network_collection: LayerNetworkCollection | None = Field(default=None, alias='networkCollection')
    "The immutable, coordinate-system-anchored network collection this layer renders: the container of the lens. Its nodes and edges are fetched from the collection's Parquet catalog, not through this API"
    material_color: tuple[int, ...] | None = Field(default=None, alias='materialColor')
    network_line_width: float | None = Field(default=None, alias='networkLineWidth')
    'The flat width of every segment, in scene units. A well-defined length only from `placementInvariance` SIMILARITY up. Overridden where `nodeSizeColumn` or `edgeWidthColumn` is set'
    node_size_column: str | None = Field(default=None, alias='nodeSizeColumn')
    "The per-node column giving each node's radius, so a segment tapers between its endpoints -- the shape traced morphology actually has. Wins over `edgeWidthColumn`, being the more specific statement"
    edge_width_column: str | None = Field(default=None, alias='edgeWidthColumn')
    'The per-edge column giving each segment one uniform width. Ignored when `nodeSizeColumn` is set'
    directed: bool
    'Whether the edge direction is drawn, e.g. as arrowheads. A render setting, never a fact about the graph: an edge is always stored source-to-target'
    show_nodes: bool = Field(alias='showNodes')
    'Whether a glyph is drawn at each node as well as the segments between them'
    network_max_level: int | None = Field(default=None, alias='networkMaxLevel')
    network_color_bys: tuple[LayerNetworkColorBys, ...] = Field(alias='networkColorBys')
    'The colourings this layer offers, in the order a picker should show them. A COLUMN or SPARSE entry colours whole objects, already checked reachable; a GRAPH entry colours per node, by a value the collection itself carries, already checked against its manifest. Empty means there is nothing to pick and the material color is the rendering'
    network_active_color_by: int | None = Field(default=None, alias='networkActiveColorBy')
    'Which entry of `colorBys` is drawn, as an index into it. Null means the flat `materialColor` is what is drawn'
    network_filter_bys: tuple[LayerNetworkFilterBys, ...] = Field(alias='networkFilterBys')
    'The filters this layer offers, in the order a picker should show them. A COLUMN or SPARSE rule keeps or drops whole objects; a GRAPH rule hides individual nodes and segments by a per-node value the collection carries. Empty means nothing is offered and everything draws'
    network_active_filter_bys: tuple[int, ...] = Field(alias='networkActiveFilterBys')
    'Which entries of `filterBys` are applied, as indices into it. They combine with AND: something is drawn when every active rule keeps it. Empty applies none of them, so everything draws'
    placement: PlacementState
    "Whether this layer has a place in its scene's world, and if not, why not. A null `pathToWorld` means three different things -- nobody has registered this data yet, its geometry did not survive the operation that produced it and it can never be placed, or it is registered per index and you have not said which index -- and a client should not have to guess which. UNREGISTERED is a gap to close; UNMAPPABLE is a fact to badge; CONDITIONAL is a placement to ask again for with `at`. Pass the same `at` you would pass `pathToWorld` to be told about that coordinate. Derived, never stored"
    placement_validity: PlacementValidity = Field(alias='placementValidity')
    "How much this layer's placement is actually known: the weakest edge on its path to world. UNKNOWN while the path rests on an edge a client marked as guessed, and when there is no path at all; MANUAL once someone authored the registration; VALIDATED once it was checked, and by construction when the path is empty -- data in its own space is placed exactly. A layer placed per index reports one of its scoped routes rather than UNKNOWN; pass `at` for that coordinate's exact answer. Derived, never stored -- and distinct from a single edge's `validity`: this is the minimum over the whole path"
    placement_invariance: TransformInvariance = Field(alias='placementInvariance')
    "Which geometric properties survive the whole walk from this layer's data to its scene's world: the weakest edge on its path. ISOMETRY means a distance measured in the data IS that distance in world; SIMILARITY means shapes and angles transfer and every length needs one common factor; AFFINE means only parallelism and area ratios do, so an angle or a distance read in the data means nothing in world; DIFFEOMORPHIC means nothing metric survives anywhere; NONE means there is no path at all. This is what says whether a scalar length in scene units (`pointSize`, `lineWidth`, a stroke width, a camera zoom) is well defined for this layer: it is, from SIMILARITY up. A layer placed per index reports one of its scoped routes rather than NONE; pass `at` for that coordinate's exact answer. Derived, never stored -- and distinct from a single edge's `invariance`, this being the minimum over the whole path. `placement` says which of the reasons a NONE layer has"
    placement_relation: FrameRelation | None = Field(default=None, alias='placementRelation')
    "Who this layer shows against whose frame its scene's world is: the first and last owned frames on its placement path compared. WITHIN (the same specimen: its own measurement), NORMALIZING (into an atlas), ACROSS (another specimen). UNKNOWN through a frame no one owns. Null without a path. With `placementInvariance`: a length is the specimen's own only WITHIN and from SIMILARITY up"
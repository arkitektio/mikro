from mikro.traits import CoordinateSystemTrait, DataArrayTrait, DatasetTrait, HasParquestStoreTrait, HasParquetStoreAccesor, HasZarrStoreAccessor, SparseDatasetTrait, TableDatasetLensTrait, TransformationTrait
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null
from .documents import _fragment_FabriksStore, _fragment_KonnektionStore, _fragment_ZarrStore
from .enums import HopCardinality, PlacementValidity, TransformKind
from .fabriks_store import FabriksStore
from .konnektion_store import KonnektionStore
from .zarr_store import ZarrStore

class AttributePlansQueryAttributePlansEdgeInput(CoordinateSystemTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansEdgeOutput(CoordinateSystemTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansEdge(TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)
    id: ID
    kind: TransformKind
    name: str | None = Field(default=None)
    version: int
    "How many times this edge has been written, counting the row that created it -- so a new edge reads 1. Only comparison is meaningful: this and the edge's `id` together are the cache key for anything derived from the edge, and a change means refetch. It counts the same provenance rows `provenanceEntries` lists, so the audit trail and the token cannot disagree; a rename moves it too, which errs towards refetching something that did not change rather than trusting something that did"
    validity: PlacementValidity
    "How much this map is actually known: VALIDATED for a map the server derived (or one someone checked), INFERRED for numbers read from metadata, MANUAL for an authored registration, UNKNOWN for one its author marked as a guess. A layer's validity is the weakest edge on its path to world"
    input_axes: tuple[str, ...] = Field(alias='inputAxes')
    "The names of the input axes this edge's parameters are ordered by. `scale`, `translation` and the columns of `affine` follow this order -- which is the input system's axis order, NOT the reading layer's axis names, and the two differ often enough that indexing the arrays against them silently misplaces them. A BY_DIMENSION's are its parts' input axes, in part order; an axis it does not name is one it says nothing about"
    output_axes: tuple[str, ...] = Field(alias='outputAxes')
    "The names of the output axes this edge produces. A BY_DIMENSION's are its parts' output axes, in part order: placing a (c,y,x) dataset into a (t,z,y,x) world names y and x, and says nothing about t and z"
    input: AttributePlansQueryAttributePlansEdgeInput
    'The system this edge maps from'
    output: AttributePlansQueryAttributePlansEdgeOutput
    'The system this edge maps to'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansPathTransformationBase(_DeferredModel):
    id: ID
    kind: TransformKind
    version: int
    "How many times this edge has been written, counting the row that created it -- so a new edge reads 1. Only comparison is meaningful: this and the edge's `id` together are the cache key for anything derived from the edge, and a change means refetch. It counts the same provenance rows `provenanceEntries` lists, so the audit trail and the token cannot disagree; a rename moves it too, which errs towards refetching something that did not change rather than trusting something that did"
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansPathTransformationBaseAffineTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseByDimensionTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseIdentityTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseMapAxisTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseRotationTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseScaleTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseSequenceTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseTranslationTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseUnmappableTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseCatchAll(AttributePlansQueryAttributePlansPathTransformationBase, _DeferredModel):
    """Catch all class for AttributePlansQueryAttributePlansPathTransformationBase"""
    typename: str = Field(alias='__typename', exclude=True)

class AttributePlansQueryAttributePlansPath(_DeferredModel):
    typename: Literal['PlacementStep'] = Field(alias='__typename', default='PlacementStep', exclude=True)
    inverted: bool
    'True when the edge is traversed output-to-input, so its map must be inverted before composing. Only ever set on a step that has an inverse -- a rank-changing edge and a warp field are never offered backwards'
    transformation: Annotated[AttributePlansQueryAttributePlansPathTransformationBaseAffineTransformation | AttributePlansQueryAttributePlansPathTransformationBaseByDimensionTransformation | AttributePlansQueryAttributePlansPathTransformationBaseIdentityTransformation | AttributePlansQueryAttributePlansPathTransformationBaseMapAxisTransformation | AttributePlansQueryAttributePlansPathTransformationBaseRotationTransformation | AttributePlansQueryAttributePlansPathTransformationBaseScaleTransformation | AttributePlansQueryAttributePlansPathTransformationBaseSequenceTransformation | AttributePlansQueryAttributePlansPathTransformationBaseTranslationTransformation | AttributePlansQueryAttributePlansPathTransformationBaseUnmappableTransformation, Field(discriminator='typename')] | AttributePlansQueryAttributePlansPathTransformationBaseCatchAll
    'The transformation edge this step walks along'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansSampleSystem(CoordinateSystemTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansSampleBase(_DeferredModel):
    """The first half of a plan: where the id comes from. Two substrates implement it, and they differ only in where the answer was materialised -- per pixel in an array, or per geometry row in a mesh collection. Everything a worker needs to bind the lookup is here on the interface; only the store differs, so select it through an `... on ArraySample` / `... on MeshSample` fragment. Either way the plan never says what the id *is* -- the client owns that, because it already has it"""
    consumes: tuple[str, ...]
    "The axes the point is resolved against, in the field system's axis order, e.g. ['y', 'x'] -- what you index an array with, or what your pick resolved for a collection"
    produces: tuple[str, ...]
    "The axis names the resulting id produces, per-edge: two sibling edges off one mask may name their produced axis differently (`i`, `label_id`), so always zip the value against THIS edge's names, never a shared key set"
    passthrough: tuple[str, ...]
    "The axes the edge did not consume, e.g. ['t']: their coordinates pass through by name and join the produced values as lookup keys"
    system: AttributePlansQueryAttributePlansSampleSystem
    "The coordinate system whose contents are the map. Equal to the queried system when the thing's own contents are the map (a label mask, a mesh collection); a different, array-backed system when the map is a separate field. `consumes` is stated in this system's axis order"
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansSampleCollection(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotationcollection']] = '@mikro/annotationcollection'
    typename: Literal['AnnotationCollection'] = Field(alias='__typename', default='AnnotationCollection', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansSampleBaseAnnotationSample(AttributePlansQueryAttributePlansSampleBase, _DeferredModel):
    """An annotation collection whose shapes carry the ids. **Nothing is sampled at a coordinate here**: the id is the picked shape's `index` -- never its `id`, which addresses the row in the server, not the position along the keyed axis. Only shapes with an area carry one. A headless worker reads the shapes from `collection`"""
    typename: Literal['AnnotationSample'] = Field(alias='__typename', default='AnnotationSample', exclude=True)
    collection: AttributePlansQueryAttributePlansSampleCollection
    'The annotation collection whose shapes are the map. Their `index` is the id'

class AttributePlansQueryAttributePlansSampleBaseArraySample(AttributePlansQueryAttributePlansSampleBase, _DeferredModel):
    """An array whose values are the map: sample it at the point's coordinates. The client that is already rendering the array reads the value from the chunk it already has; a headless worker fetches it through the store's access grant. Either way the plan never says what is in the array -- the client owns pixels"""
    typename: Literal['ArraySample'] = Field(alias='__typename', default='ArraySample', exclude=True)
    store: ZarrStore
    'The zarr store holding the array (the level-0 store for an intrinsic system). Ask it for an accessGrant to actually read chunks -- credentials never appear in a plan'

class AttributePlansQueryAttributePlansSampleBaseMeshSample(AttributePlansQueryAttributePlansSampleBase, _DeferredModel):
    """A mesh collection whose geometry carries the ids. **Nothing is sampled at a coordinate here**: an id rides on the geometry row, so a client that picked a surface is already holding one and goes straight to the lookup -- the mesh case of the rule that makes a plan worth caching, that it never costs a round-trip. `consumes` names the axes that pick resolved rather than axes to index anything with. The store is named for a headless worker that did not do the picking and must read the object catalog itself"""
    typename: Literal['MeshSample'] = Field(alias='__typename', default='MeshSample', exclude=True)
    store: FabriksStore
    'The fabriks store holding the collection -- its manifest, both catalogs and every octree level. Ask it for an accessGrant; one grant covers the whole prefix'

class AttributePlansQueryAttributePlansSampleBaseNetworkSample(AttributePlansQueryAttributePlansSampleBase, _DeferredModel):
    """A network collection whose geometry carries the ids -- `MeshSample`'s sentence over a wireframe. **Nothing is sampled at a coordinate here**: an OBJECT id (one per traced filament or arbor, never per node) rides on the geometry rows and the object catalog, so a client that picked a segment is already holding one and goes straight to the lookup. The store is named for a headless worker that did not do the picking and must read the object catalog itself"""
    typename: Literal['NetworkSample'] = Field(alias='__typename', default='NetworkSample', exclude=True)
    store: KonnektionStore
    'The konnektion store holding the collection -- its manifest, both catalogs and every octree level. Ask it for an accessGrant; one grant covers the whole prefix'

class AttributePlansQueryAttributePlansSampleBaseCatchAll(AttributePlansQueryAttributePlansSampleBase, _DeferredModel):
    """Catch all class for AttributePlansQueryAttributePlansSampleBase"""
    typename: str = Field(alias='__typename', exclude=True)

class AttributePlansQueryAttributePlansHopsViaColumn(_DeferredModel):
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    name: str
    dtype: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsVia(_DeferredModel):
    """The schema fact one hop crosses. `column`: a `Column.references` hop -- the parent row's column whose values are row ids of the next table -- or, on a hop into a matrix, or a dense array, the parent table's INDEX column whose values are positions along `axis`. `axis`: the matrix axis crossed, in either direction, or the array axis entered. Whichever is set, its name is the name the hop's lookup binds under (`keyColumns[].axis` / `keyHeld`)"""
    typename: Literal['HopVia'] = Field(alias='__typename', default='HopVia', exclude=True)
    column: AttributePlansQueryAttributePlansHopsViaColumn | None = Field(default=None)
    "The column whose values are bound: the parent row's reference column, or its INDEX column when the hop enters a matrix or a dense array"
    axis: str | None = Field(default=None)
    "The axis crossed: the parent slice's value axis when the hop leaves a matrix, the target's indexed axis when it enters one, the array's key axis when it enters a dense array"
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsTable(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsSparseDataset(SparseDatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparsedataset']] = '@mikro/sparsedataset'
    typename: Literal['SparseDataset'] = Field(alias='__typename', default='SparseDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsArrayDatasetDataArraysStore(HasZarrStoreAccessor, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/zarrstore']] = '@mikro/zarrstore'
    typename: Literal['ZarrStore'] = Field(alias='__typename', default='ZarrStore', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsArrayDatasetDataArrays(DataArrayTrait, _DeferredModel):
    typename: Literal['DataArray'] = Field(alias='__typename', default='DataArray', exclude=True)
    id: ID
    level: int
    store: AttributePlansQueryAttributePlansHopsArrayDatasetDataArraysStore
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsArrayDataset(DatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    name: str
    data_arrays: tuple[AttributePlansQueryAttributePlansHopsArrayDatasetDataArrays, ...] = Field(alias='dataArrays')
    'The multiscale data arrays belonging to this dataset'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookupStore(HasParquetStoreAccesor, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/parquetstore']] = '@mikro/parquetstore'
    typename: Literal['ParquetStore'] = Field(alias='__typename', default='ParquetStore', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookupSparseArrayStore(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparsestore']] = '@mikro/sparsestore'
    typename: Literal['SparseStore'] = Field(alias='__typename', default='SparseStore', exclude=True)
    id: ID
    key: str
    spec: str | None = Field(default=None)
    'The version of the `sporadik` block this store was accepted under. A spec selects how every byte in the prefix is read, so an unknown one is refused rather than guessed at'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookupSparseArray(_DeferredModel):
    typename: Literal['SparseArray'] = Field(alias='__typename', default='SparseArray', exclude=True)
    id: ID
    path: str
    "Where this layout sits inside the store's prefix, e.g. `layouts/csr_matrix`. Open the group at this path, not at the store root"
    indexed_axis: int = Field(alias='indexedAxis')
    "Which axis of the dataset this layout's `indptr` indexes, as a position in the declared axis order. Selecting one position along it is a single contiguous read; selecting along the other axis is a scan of everything, which is why a dataset that must answer both questions holds two of these"
    store: AttributePlansQueryAttributePlansHopsLookupSparseArrayStore
    'The store holding this layout. Both layouts of one matrix share it -- one matrix is one upload -- so `path` is what says which of them this is. Ask the store for an access grant and read the three arrays directly'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookupKeyMap(_DeferredModel):
    """A held id as a position along a dense array's axis: `position = held * scale + offset`. The inverse of the derivation edge that relates the array to the table whose rows the ids are. Computed in floating point, so round to the nearest position; one that is not a whole number within a small tolerance, or lies outside the axis, identifies nothing in the array: the object has no row there"""
    typename: Literal['KeyMap'] = Field(alias='__typename', default='KeyMap', exclude=True)
    scale: float
    'What the held id is multiplied by'
    offset: float
    'What is added after scaling'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookupKeyColumnsColumn(_DeferredModel):
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    name: str
    dtype: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookupKeyColumns(_DeferredModel):
    """One key binding of a lookup: the sampled or passthrough value named `axis` binds the parquet column `column`. For a depth-1 plan the two names coincide by construction (a coordinate column and its derived axis are the same fact), but the worker should always bind by this pair: values live under axis names, columns live in a file, and the plan is the bridge"""
    typename: Literal['PlanKeyColumn'] = Field(alias='__typename', default='PlanKeyColumn', exclude=True)
    axis: str
    'The name the worker holds the value under: a passthrough axis of the sampled array (e.g. `t`) or an axis the sample produced (e.g. `i`)'
    column: AttributePlansQueryAttributePlansHopsLookupKeyColumnsColumn
    'The declared coordinate column this value binds, carrying the parquet column name and its dtype'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookupAttributes(_DeferredModel):
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    name: str
    dtype: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookup(_DeferredModel):
    """The lookup half of a hop: read the rows (TABLE), the slice (SPARSE) or the dense row (ARRAY) the held value identifies. There is no statement here, deliberately -- a TABLE lookup is `keyColumns` and `attributes`, and the DuckDB statement is derived from them by the worker (`core/logic/plan_sql.py`, a standard-library-only module the client carries unchanged): `SELECT <attributes> FROM read_parquet(?) WHERE <key> = ? ...`, bound with the parquet path/URL first (from the worker's own access grant) and then the key values in `keyColumns` order; a MANY hop binds lists and selects the keys too. Do not assume one row per point: (t, i) uniqueness is a convention no unique index backs, so the worker gets rows, plural"""
    typename: Literal['LookupStep'] = Field(alias='__typename', default='LookupStep', exclude=True)
    kind: str
    'Which shape this lookup is: `TABLE` for a row of a parquet, `SPARSE` for a slice of a matrix, `ARRAY` for one position of a dense array along `keyAxis`. The fields of the other shapes are null -- a flat discriminator rather than an interface, which over these would carry nothing in common'
    store: AttributePlansQueryAttributePlansHopsLookupStore | None = Field(default=None)
    '(TABLE) The parquet store holding the rows. Ask it for an accessGrant to actually read it -- credentials and locations never appear in a plan'
    sparse_array: AttributePlansQueryAttributePlansHopsLookupSparseArray | None = Field(default=None, alias='sparseArray')
    '(SPARSE) The layout to read. Ask its `store` for an accessGrant, open the group at its `path` -- both layouts of a matrix live in one prefix, so the store alone does not say which -- then make two reads: `indptr[i:i+2]` at the id, and the range those two offsets name in `indices` and `data`. There is no SQL and no database in the path'
    key_axis: str | None = Field(default=None, alias='keyAxis')
    "(SPARSE, ARRAY) The axis the held id is bound to -- what `keyColumns` is for a table. SPARSE: **always the axis that layout's `indptr` indexes**, which is what makes the read one contiguous range; a plan is published over a layout where that holds, or not at all. ARRAY: an INDEX or CHANNEL axis of the hop's `arrayDataset`, the same at every level because such an axis is never downsampled"
    key_held: str | None = Field(default=None, alias='keyHeld')
    "(SPARSE, ARRAY) The name the worker holds the value bound to `keyAxis` under -- what `keyColumns[].axis` is for a table. Equal to `keyAxis` on a landing, where the sample produced it under the axis' name; the parent row's column name on a hop into a matrix or an array"
    value_axes: tuple[str, ...] = Field(alias='valueAxes')
    "(SPARSE) What comes back is indexed by: every position along these axes that carries a value. **Not keys** -- the client supplies nothing for them and receives all of them, which is what makes this one object's whole profile. One axis at rank two, so a returned position is a single coordinate and a row of the table that axis references; two at rank three, where a position is raveled and unravels through `sparseArray.indexOrder` into one coordinate per entry here, in order. (ARRAY) Every other axis of the array, in its own order: read all of each, at the one position along `keyAxis`"
    key_map: AttributePlansQueryAttributePlansHopsLookupKeyMap | None = Field(default=None, alias='keyMap')
    "(ARRAY) The held id as a position along `keyAxis`. A matrix axis *is* the row ids; a dense array's positions relate to them by whatever its derivation edge states (`cell_id = cell + 1`), and this is that edge already inverted. Do not re-derive it from the edge's steps. (TABLE, a SAME_ROWS hop) The held id as the target's INDEX value, when the edge between the two frames relabels it; null when the id is the same in both tables"
    key_columns: tuple[AttributePlansQueryAttributePlansHopsLookupKeyColumns, ...] = Field(alias='keyColumns')
    "(TABLE) The key bindings, in bind order: each names the value the worker holds (by axis name, or by the parent hop's column or axis name) and the parquet column it binds"
    attributes: tuple[AttributePlansQueryAttributePlansHopsLookupAttributes, ...]
    "(TABLE) What the statement selects -- every declared non-coordinate column, never `*`. A column whose `references` names another table holds row ids of that table; the plan's later hops say where they lead"
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsJoinPathTable(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsJoinPathColumn(_DeferredModel):
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    name: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsJoinPath(_DeferredModel):
    typename: Literal['ColumnOptionJoinStep'] = Field(alias='__typename', default='ColumnOptionJoinStep', exclude=True)
    table: AttributePlansQueryAttributePlansHopsJoinPathTable
    'The table this hop stands in'
    column: AttributePlansQueryAttributePlansHopsJoinPathColumn
    'The column of it whose `references` identifies rows of the next table'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHops(_DeferredModel):
    """One step of a plan's chain through record-land. `hops[0]` is the landing -- the key's own target, bound from `sample` -- and every later hop binds from the rows or slice its `parent` returned, under the name `via` states, and lands one declared reference further: a `Column.references`, a matrix axis a table identifies, the same axis walked into the matrix, or a dense array derived from a table with one of its enumerating axes mapped onto the table's row ids. Nothing hops out of an array. Execute in list order; a hop's parent always precedes it. `cardinality` says whether to bind a scalar or a list. The server describes the chain and reads nothing; the client runs it hop by hop with grants it already holds"""
    typename: Literal['Hop'] = Field(alias='__typename', default='Hop', exclude=True)
    index: int
    "This hop's position in `hops`, what a child names as its `parent`"
    parent: int | None = Field(default=None)
    'The hop whose result this one binds from. Null only on `hops[0]`, which binds from `sample`'
    cardinality: HopCardinality
    'ONE: bind each key as a scalar. MANY: bind each as a list (every position a SPARSE parent returned) and expect the keys back per row. A floor: a ONE lookup may still return several rows'
    via: AttributePlansQueryAttributePlansHopsVia | None = Field(default=None)
    "The declared reference this hop crosses. Null on `hops[0]`, whose crossing is the plan's `edge`"
    table: AttributePlansQueryAttributePlansHopsTable | None = Field(default=None)
    'The table this hop lands in: the home of its attributes and their `references`. Exactly one of `table`, `sparseDataset` and `arrayDataset` is set'
    sparse_dataset: AttributePlansQueryAttributePlansHopsSparseDataset | None = Field(default=None, alias='sparseDataset')
    'The matrix this hop lands in, when `lookup.kind` is SPARSE'
    array_dataset: AttributePlansQueryAttributePlansHopsArrayDataset | None = Field(default=None, alias='arrayDataset')
    'The dense array this hop lands in, when `lookup.kind` is ARRAY. Its `dataArrays` are the levels to read from, each with its own `store`; level 0 always has one'
    lookup: AttributePlansQueryAttributePlansHopsLookup
    'How to read what this hop lands in: the rows of a parquet, a slice of a matrix or one position of a dense array'
    join_path: tuple[AttributePlansQueryAttributePlansHopsJoinPath, ...] = Field(alias='joinPath')
    "The picker's name for this hop: the `(table, column)` reference steps from the landing table to here, exactly what a layer's `colorBys[].joinPath` stores -- so a stored colouring finds the hop that resolves it, and its key column, here. Empty on `hops[0]`, and empty once the chain has crossed a matrix, which no `joinPath` can name"
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlans(_DeferredModel):
    """One executable answer to 'what is under this point?': map the point along `path` if the plan is not rooted where you probed, sample the field array, then run the hops -- the landing first, then every declared reference reachable from it, each bound from the one before. Plans are discovered across the fact component -- probe a source image and the plans of the instance mask derived from it are found through the derivation edge -- but never through a registration: which claims compose is a scene's say-so, and this query has no scene. A plan takes no coordinate -- it is the same plan for every point, so fetch it once, cache it, and execute per hover locally with zero round-trips. attributePlans returns instructions, never attributes: anything that wants values runs the plan"""
    typename: Literal['AttributePlan'] = Field(alias='__typename', default='AttributePlan', exclude=True)
    edge: AttributePlansQueryAttributePlansEdge
    "The key this plan was built from: the edge whose dereferencing FIELD part gives the id. The plan's cache key is this edge's (id, version) together with every `path` step's transformation (id, version): the stores and columns of a table are written once, so a deleted or version-bumped edge -- the key, or any step on the way to it -- is the only thing that can stale what a cached plan already says. What it can *reach* still grows: a matrix or a derived array created later extends the chain without touching any of these edges, so refetch when such data arrives"
    path: tuple[AttributePlansQueryAttributePlansPath, ...]
    "The steps from the PROBED system to this plan's root (the key's input system -- equal to `sample.system` when the mask's own pixels are the map). Empty when the plan is rooted where you probed. Compose in order, inverting the flagged steps, to map a probed-space point into the space `consumes` and `passthrough` are stated in -- the same contract as `pathToWorld`. The path crosses derivations, levels, lenses and physical spaces, never a registration"
    sample: Annotated[AttributePlansQueryAttributePlansSampleBaseAnnotationSample | AttributePlansQueryAttributePlansSampleBaseArraySample | AttributePlansQueryAttributePlansSampleBaseMeshSample | AttributePlansQueryAttributePlansSampleBaseNetworkSample, Field(discriminator='typename')] | AttributePlansQueryAttributePlansSampleBaseCatchAll
    'Where the id comes from: an `ArraySample` to read at the (path-mapped) point, or a `MeshSample`/`NetworkSample`/`AnnotationSample` whose id the client already picked'
    hops: tuple[AttributePlansQueryAttributePlansHops, ...]
    "The chain, in execution order. `hops[0]` is the landing: the table or matrix the key's id keys, bound from `sample`. Each later hop crosses one declared reference from a parent hop, up to the query's `maxJoinDepth`. A client that only wants the landing reads `hops[0]`"
    model_config = ConfigDict(frozen=True)

class AttributePlansQuery(_DeferredModel):
    """ Every attribute plan reachable from one system: one per FIELD edge landing on a table.

 A plan is instructions, never attributes -- map along `path`, get the id from the sample
 step (read the array for an ArraySample, use the picked mesh id for a MeshSample), then
 run the `hops`: the landing first, then every declared reference reachable from it, each
 bound from the one before -- and it takes no coordinate, so a client fetches it once and
 executes it per hover locally. This selection is deliberately lean: the ids and axis
 lists that say *which* map was found, plus the key columns and attributes a worker needs
 to run each hop. Anything wanting the full table metadata queries it by id. The sample
 step is the one exception -- it spreads the whole store fragment, for the codegen reason
 noted below."""
    attribute_plans: tuple[AttributePlansQueryAttributePlans, ...] = Field(alias='attributePlans')
    'Every attribute plan reachable from one system: one per FIELD edge landing on a table, discovered across the fact component -- probe a source image and the plans of the instance mask derived from it come back, each carrying the `path` of steps from the probed system to its root. Registrations are never crossed (no scene, no world). A plan is instructions, never attributes -- map along the path, sample this array, look the value up in this parquet -- and takes no coordinate, so a client fetches it once and executes it per hover against the chunks it is already rendering. Cache it against the FIELD edge plus every path step (ids and versions); `maxDepth` bounds the discovery. Each plan is a chain of `hops`: the landing, then every declared reference reachable from it -- `Column.references` into another table, a matrix axis a table identifies, or the same axis walked into the matrix -- up to `maxJoinDepth` (default 1, at most 4; 0 is the landing alone), each bound from the hop before and executed by the client in order. `tables` keeps only the plans landing on those tables: several runs can key one source, and only the reader can say which it reads. The server reads no store and composes nothing'

    class Arguments(_DeferredModel):
        system: ID
        max_depth: int | None = Field(validation_alias=AliasChoices('max_depth', 'maxDepth'), serialization_alias='maxDepth', default=None)
        max_join_depth: Annotated[int | None, GraphQLDefault('1'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('max_join_depth', 'maxJoinDepth'), serialization_alias='maxJoinDepth', default=None)
        tables: list[ID] | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_FabriksStore, _fragment_KonnektionStore, _fragment_ZarrStore, 'query AttributePlans($system: ID!, $maxDepth: Int, $maxJoinDepth: Int! = 1, $tables: [ID!]) {\n  attributePlans(\n    system: $system\n    maxDepth: $maxDepth\n    maxJoinDepth: $maxJoinDepth\n    tables: $tables\n  ) {\n    edge {\n      id\n      kind\n      name\n      version\n      validity\n      inputAxes\n      outputAxes\n      input {\n        id\n        name\n        __typename\n      }\n      output {\n        id\n        name\n        __typename\n      }\n      __typename\n    }\n    path {\n      inverted\n      transformation {\n        id\n        kind\n        version\n        __typename\n      }\n      __typename\n    }\n    sample {\n      consumes\n      produces\n      passthrough\n      system {\n        id\n        name\n        __typename\n      }\n      ... on ArraySample {\n        store {\n          ...ZarrStore\n        }\n      }\n      ... on MeshSample {\n        store {\n          ...FabriksStore\n        }\n      }\n      ... on NetworkSample {\n        store {\n          ...KonnektionStore\n        }\n      }\n      ... on AnnotationSample {\n        collection {\n          id\n        }\n      }\n      __typename\n    }\n    hops {\n      index\n      parent\n      cardinality\n      via {\n        column {\n          name\n          dtype\n          __typename\n        }\n        axis\n        __typename\n      }\n      table {\n        id\n        name\n        __typename\n      }\n      sparseDataset {\n        id\n        name\n        __typename\n      }\n      arrayDataset {\n        id\n        name\n        dataArrays {\n          id\n          level\n          store {\n            id\n            key\n            __typename\n          }\n          __typename\n        }\n        __typename\n      }\n      lookup {\n        kind\n        store {\n          id\n          key\n          __typename\n        }\n        sparseArray {\n          id\n          path\n          indexedAxis\n          store {\n            id\n            key\n            spec\n            __typename\n          }\n          __typename\n        }\n        keyAxis\n        keyHeld\n        valueAxes\n        keyMap {\n          scale\n          offset\n          __typename\n        }\n        keyColumns {\n          axis\n          column {\n            name\n            dtype\n            __typename\n          }\n          __typename\n        }\n        attributes {\n          name\n          dtype\n          __typename\n        }\n        __typename\n      }\n      joinPath {\n        table {\n          id\n          __typename\n        }\n        column {\n          name\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n}'))
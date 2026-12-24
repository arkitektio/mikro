from kanne.scalars import Unit
from mikro.scalars import DerivationKey
from mikro.traits import ChartTrait, GridTrait, HasParquestStoreTrait, MikroFetchable, NetworkCollectionTrait, SceneTrait, TableDatasetLensTrait, TransformationTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Any, ClassVar, Literal
from .base import _DeferredModel
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_TableDataset, _fragment_Transformation, _fragment_TransformationPart
from .enums import AxisType, BoundSide, ColumnRole
from .parquet_store import ParquetStore
from .transformation_affine_transformation import TransformationAffineTransformation
from .transformation_by_dimension_transformation import TransformationByDimensionTransformation
from .transformation_catch import TransformationCatch
from .transformation_identity_transformation import TransformationIdentityTransformation
from .transformation_map_axis_transformation import TransformationMapAxisTransformation
from .transformation_rotation_transformation import TransformationRotationTransformation
from .transformation_scale_transformation import TransformationScaleTransformation
from .transformation_sequence_transformation import TransformationSequenceTransformation
from .transformation_translation_transformation import TransformationTranslationTransformation
from .transformation_unmappable_transformation import TransformationUnmappableTransformation

class TableDatasetColumnsReferences(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class TableDatasetColumnsNodeReferences(NetworkCollectionTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networkcollection']] = '@mikro/networkcollection'
    typename: Literal['NetworkCollection'] = Field(alias='__typename', default='NetworkCollection', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class TableDatasetColumnsBounds(_DeferredModel):
    """Which side of the row's box a BOUND column holds, along an axis of the keying mask"""
    typename: Literal['ColumnBounds'] = Field(alias='__typename', default='ColumnBounds', exclude=True)
    axis: str
    side: BoundSide
    model_config = ConfigDict(frozen=True)

class TableDatasetColumns(_DeferredModel):
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    id: ID
    order: int
    name: str
    dtype: str
    role: ColumnRole
    axis_type: AxisType | None = Field(default=None, alias='axisType')
    unit: Unit | None = Field(default=None)
    long_name: str | None = Field(default=None, alias='longName')
    references: TableDatasetColumnsReferences | None = Field(default=None)
    "The table whose rows this column's values identify -- a declared foreign key, e.g. an `instance_id` column referencing a table of tracks. The target is keyed by its single INDEX coordinate column; look a value up there. Null for a column that identifies nothing"
    node_references: TableDatasetColumnsNodeReferences | None = Field(default=None, alias='nodeReferences')
    "The network collection whose NODE ids this INDEX coordinate column's values are, scoped by the sibling INDEX axis keyed by the same collection's object ids. One such column makes the table per-node, two make it per-edge -- (source, target), in axis declaration order -- which is what a client resolving a per-node picker entry reads the key columns from. Null for every column of every other table"
    varies_over: tuple[str, ...] | None = Field(default=None, alias='variesOver')
    "For a long-form table, the CHANNEL coordinate columns this column's value changes along, as declared. In a `(cell, c, volume, mean)` table a per-cell `volume` varies over nothing and is read once per cell; a per-channel `mean` varies over `c`. Null when undeclared: read as varying over every CHANNEL coordinate, which counts nothing twice that should not be"
    bounds: TableDatasetColumnsBounds | None = Field(default=None)
    "For a BOUND column: the keying mask's axis it bounds and which side, in level-0 voxels (MIN inclusive, MAX exclusive)"
    model_config = ConfigDict(frozen=True)

class TableDatasetDerivedFromBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class TableDatasetDerivedFromBaseAffineTransformation(TransformationAffineTransformation, TableDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class TableDatasetDerivedFromBaseByDimensionTransformation(TransformationByDimensionTransformation, TableDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class TableDatasetDerivedFromBaseIdentityTransformation(TransformationIdentityTransformation, TableDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class TableDatasetDerivedFromBaseMapAxisTransformation(TransformationMapAxisTransformation, TableDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class TableDatasetDerivedFromBaseRotationTransformation(TransformationRotationTransformation, TableDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class TableDatasetDerivedFromBaseScaleTransformation(TransformationScaleTransformation, TableDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class TableDatasetDerivedFromBaseSequenceTransformation(TransformationSequenceTransformation, TableDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class TableDatasetDerivedFromBaseTranslationTransformation(TransformationTranslationTransformation, TableDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class TableDatasetDerivedFromBaseUnmappableTransformation(TransformationUnmappableTransformation, TableDatasetDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class TableDatasetDerivedFromBaseCatchAll(TransformationCatch, TableDatasetDerivedFromBase, _DeferredModel):
    """Catch all class for TableDatasetDerivedFromBase"""
    typename: str = Field(alias='__typename', exclude=True)

class TableDatasetVisualizationsBase(_DeferredModel):
    """A composition: something that draws data through lenses, names it by id and owns none of it. A **scene** shows *where* -- every screen axis is an axis of its world, data is placed there by the graph's edges, and values are drawn as appearance (colour, size). A **chart** shows *how much* -- values are drawn as position, and at most one axis is drawn from its world: an AXIS chart draws its one axis (intensity against `t`), a VALUES chart draws its rows at the values of their columns (nuclei at `area` against `volume`), its world saying whose rows. Only what every kind has is here -- the layers differ per kind, so select them on the concrete type"""
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class TableDatasetVisualizationsBaseChart(TableDatasetVisualizationsBase, ChartTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/chart']] = '@mikro/chart'
    typename: Literal['Chart'] = Field(alias='__typename', default='Chart', exclude=True)

class TableDatasetVisualizationsBaseGrid(TableDatasetVisualizationsBase, GridTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/grid']] = '@mikro/grid'
    typename: Literal['Grid'] = Field(alias='__typename', default='Grid', exclude=True)

class TableDatasetVisualizationsBaseScene(TableDatasetVisualizationsBase, SceneTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/scene']] = '@mikro/scene'
    typename: Literal['Scene'] = Field(alias='__typename', default='Scene', exclude=True)

class TableDatasetVisualizationsBaseCatchAll(TableDatasetVisualizationsBase, _DeferredModel):
    """Catch all class for TableDatasetVisualizationsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class TableDataset(HasParquestStoreTrait, TableDatasetLensTrait, MikroFetchable, _DeferredModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    key: DerivationKey
    'What the app that made it calls this output (`mask`); `root` on a root. See `DerivationKey`'
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    description: str | None = Field(default=None)
    store: ParquetStore
    'The Parquet store holding the rows. Request an access grant from it and read the Parquet directly'
    columns: tuple[TableDatasetColumns, ...]
    "The declared column schema, in order. The COORDINATE columns are the axes of this table's coordinate system"
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    "The coordinate system this table owns. Its axes are the table's coordinate columns (or a single INDEX axis for a pure measurement table)"
    derived_from: tuple[Annotated[TableDatasetDerivedFromBaseAffineTransformation | TableDatasetDerivedFromBaseByDimensionTransformation | TableDatasetDerivedFromBaseIdentityTransformation | TableDatasetDerivedFromBaseMapAxisTransformation | TableDatasetDerivedFromBaseRotationTransformation | TableDatasetDerivedFromBaseScaleTransformation | TableDatasetDerivedFromBaseSequenceTransformation | TableDatasetDerivedFromBaseTranslationTransformation | TableDatasetDerivedFromBaseUnmappableTransformation, Field(discriminator='typename')] | TableDatasetDerivedFromBaseCatchAll, ...] = Field(alias='derivedFrom')
    "Every edge from this table's space back into data it was computed from, in declared order -- the first is the primary parent, the one that places it. UNMAPPABLE where the lineage is recorded but no geometry is claimed; empty for a freestanding table. The same relation a derived dataset's `derivedFrom` records"
    axis_names: tuple[str, ...] = Field(alias='axisNames')
    "The table's axis names, in order. Derived from the coordinate columns"
    provenance_metadata: Any = Field(alias='provenanceMetadata')
    'How this table was produced: the run, its parameters and its inputs'
    visualizations: tuple[Annotated[TableDatasetVisualizationsBaseChart | TableDatasetVisualizationsBaseGrid | TableDatasetVisualizationsBaseScene, Field(discriminator='typename')] | TableDatasetVisualizationsBaseCatchAll, ...]
    'The compositions that draw this table: every scene and chart with a layer through any lens of it -- its whole lens or a window of it. Derived, never stored, kind by kind in registration order and oldest first within a kind'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_Transformation, _fragment_TableDataset))
        name = 'TableDataset'
        type = 'TableDataset'
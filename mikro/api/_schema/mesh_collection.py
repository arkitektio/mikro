from mikro.scalars import DerivationKey
from mikro.traits import MeshCollectionTrait, MikroFetchable, TransformationTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Any, ClassVar, Literal
from .base import _DeferredModel
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_FabriksStore, _fragment_MeshCollection, _fragment_Transformation, _fragment_TransformationPart
from .fabriks_store import FabriksStore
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

class MeshCollectionDerivedFromBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class MeshCollectionDerivedFromBaseAffineTransformation(TransformationAffineTransformation, MeshCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class MeshCollectionDerivedFromBaseByDimensionTransformation(TransformationByDimensionTransformation, MeshCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class MeshCollectionDerivedFromBaseIdentityTransformation(TransformationIdentityTransformation, MeshCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class MeshCollectionDerivedFromBaseMapAxisTransformation(TransformationMapAxisTransformation, MeshCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class MeshCollectionDerivedFromBaseRotationTransformation(TransformationRotationTransformation, MeshCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class MeshCollectionDerivedFromBaseScaleTransformation(TransformationScaleTransformation, MeshCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class MeshCollectionDerivedFromBaseSequenceTransformation(TransformationSequenceTransformation, MeshCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class MeshCollectionDerivedFromBaseTranslationTransformation(TransformationTranslationTransformation, MeshCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class MeshCollectionDerivedFromBaseUnmappableTransformation(TransformationUnmappableTransformation, MeshCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class MeshCollectionDerivedFromBaseCatchAll(TransformationCatch, MeshCollectionDerivedFromBase, _DeferredModel):
    """Catch all class for MeshCollectionDerivedFromBase"""
    typename: str = Field(alias='__typename', exclude=True)

class MeshCollection(MeshCollectionTrait, MikroFetchable, _DeferredModel):
    """An immutable collection of meshes, stored as one fabriks prefix. Ask its `store` for an access grant and query the Parquet directly (e.g. with DuckDB) rather than paginating meshes through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/meshcollection']] = '@mikro/meshcollection'
    typename: Literal['MeshCollection'] = Field(alias='__typename', default='MeshCollection', exclude=True)
    key: DerivationKey
    'What the app that made it calls this output (`mask`); `root` on a root. See `DerivationKey`'
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    label: str
    "What to call this collection: its name, or its store's key when it has none"
    spec_version: str | None = Field(default=None, alias='specVersion')
    "The format version this collection's store conforms to, read off the store's manifest and namespaced (`fabriks/1`). Null while the store has not been read"
    grid: Any
    "The octree grid, as read from the store's manifest. Its `cellSize` is in voxels, one size per vertex component -- the same order the catalog's bbox columns use, which is not necessarily the coordinate system's axis order"
    encoding: Any
    'The geometry encoding: how positions, normals and indices are quantized and compressed'
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    "The coordinate system the collection's vertices are expressed in. The collection owns it; `derivedFrom` relates it to the data the meshes were extracted from"
    store: FabriksStore
    'The **fabriks store** holding this collection: one prefix with `fabriks.json`, both catalogs and every octree level. Ask it for a single access grant and you can read all of it -- the manifest, the indexes and the geometry. Its `grid` and `encoding` were read from that manifest rather than declared through this API, so they describe what was actually written. Never null: a collection whose bytes are not addressable is not a collection'
    derived_from: tuple[Annotated[MeshCollectionDerivedFromBaseAffineTransformation | MeshCollectionDerivedFromBaseByDimensionTransformation | MeshCollectionDerivedFromBaseIdentityTransformation | MeshCollectionDerivedFromBaseMapAxisTransformation | MeshCollectionDerivedFromBaseRotationTransformation | MeshCollectionDerivedFromBaseScaleTransformation | MeshCollectionDerivedFromBaseSequenceTransformation | MeshCollectionDerivedFromBaseTranslationTransformation | MeshCollectionDerivedFromBaseUnmappableTransformation, Field(discriminator='typename')] | MeshCollectionDerivedFromBaseCatchAll, ...] = Field(alias='derivedFrom')
    "Every edge from this collection's space back into data the meshes were extracted from, in declared order -- the first is the primary parent, the one that places it. An identity when the meshes are in that grid as-is, a scale when they came off a downsampled one, UNMAPPABLE where the lineage is recorded but no geometry is claimed. Empty for a mesh derived from no data at all. The same relation a derived dataset's `derivedFrom` records"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_FabriksStore, _fragment_Transformation, _fragment_MeshCollection))
        name = 'MeshCollection'
        type = 'MeshCollection'
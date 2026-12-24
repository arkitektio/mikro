from mikro.scalars import DerivationKey
from mikro.traits import MikroFetchable, NetworkCollectionTrait, TransformationTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Any, ClassVar, Literal
from .base import _DeferredModel
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_KonnektionStore, _fragment_NetworkCollection, _fragment_Transformation, _fragment_TransformationPart
from .konnektion_store import KonnektionStore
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

class NetworkCollectionDerivedFromBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class NetworkCollectionDerivedFromBaseAffineTransformation(TransformationAffineTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseByDimensionTransformation(TransformationByDimensionTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseIdentityTransformation(TransformationIdentityTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseMapAxisTransformation(TransformationMapAxisTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseRotationTransformation(TransformationRotationTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseScaleTransformation(TransformationScaleTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseSequenceTransformation(TransformationSequenceTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseTranslationTransformation(TransformationTranslationTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseUnmappableTransformation(TransformationUnmappableTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseCatchAll(TransformationCatch, NetworkCollectionDerivedFromBase, _DeferredModel):
    """Catch all class for NetworkCollectionDerivedFromBase"""
    typename: str = Field(alias='__typename', exclude=True)

class NetworkCollection(NetworkCollectionTrait, MikroFetchable, _DeferredModel):
    """An immutable collection of networks, stored as one konnektion prefix. Ask its `store` for an access grant and query the Parquet directly (e.g. with DuckDB) rather than paginating nodes through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/networkcollection']] = '@mikro/networkcollection'
    typename: Literal['NetworkCollection'] = Field(alias='__typename', default='NetworkCollection', exclude=True)
    key: DerivationKey
    'What the app that made it calls this output (`mask`); `root` on a root. See `DerivationKey`'
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    label: str
    "What to call this collection: its name, or its store's key when it has none"
    spec_version: str | None = Field(default=None, alias='specVersion')
    "The format version this collection's store conforms to, read off the store's manifest and namespaced (`konnektion/1`). Null while the store has not been read"
    grid: Any
    "The octree grid, as read from the store's manifest. Its `cellSize` is in voxels, one size per position component -- the same order the catalog's bbox columns use, which is not necessarily the coordinate system's axis order"
    encoding: Any
    'The geometry encoding: how positions, edges, node ids, radii and ghosts are quantized and compressed, and which coarsening operations each level ran'
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    "The coordinate system the collection's node positions are expressed in. The collection owns it; `derivedFrom` relates it to the data the network was traced in"
    store: KonnektionStore
    'The **konnektion store** holding this collection: one prefix with `konnektion.json`, both catalogs and every octree level. Ask it for a single access grant and you can read all of it -- the manifest, the indexes and the geometry. Its `grid` and `encoding` were read from that manifest rather than declared through this API, so they describe what was actually written. Never null: a collection whose bytes are not addressable is not a collection'
    derived_from: tuple[Annotated[NetworkCollectionDerivedFromBaseAffineTransformation | NetworkCollectionDerivedFromBaseByDimensionTransformation | NetworkCollectionDerivedFromBaseIdentityTransformation | NetworkCollectionDerivedFromBaseMapAxisTransformation | NetworkCollectionDerivedFromBaseRotationTransformation | NetworkCollectionDerivedFromBaseScaleTransformation | NetworkCollectionDerivedFromBaseSequenceTransformation | NetworkCollectionDerivedFromBaseTranslationTransformation | NetworkCollectionDerivedFromBaseUnmappableTransformation, Field(discriminator='typename')] | NetworkCollectionDerivedFromBaseCatchAll, ...] = Field(alias='derivedFrom')
    "Every edge from this collection's space back into data the network was traced in, in declared order -- the first is the primary parent, the one that places it. An identity when the network is in that grid as-is, a scale when it was traced on a downsampled one, UNMAPPABLE where the lineage is recorded but no geometry is claimed. Empty for a network derived from no data at all. The same relation a derived dataset's `derivedFrom` records"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_KonnektionStore, _fragment_Transformation, _fragment_NetworkCollection))
        name = 'NetworkCollection'
        type = 'NetworkCollection'
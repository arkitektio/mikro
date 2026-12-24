from mikro.traits import AnnotationTrait, Lensable, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Any, ClassVar, Literal
from .base import _DeferredModel
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Annotation, _fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_CoordinateSystem
from .enums import AnnotationKind, Origin

class AnnotationCollectionRef(MikroFetchable, _DeferredModel):
    """A named set of human-drawn annotations, owning the coordinate system they are drawn in. The CRUD counterpart of a table dataset's machine-produced rows: shapes a person draws and edits, sharing one drawing space and one registration story"""
    __identifier__: ClassVar[Literal['@mikro/annotationcollection']] = '@mikro/annotationcollection'
    typename: Literal['AnnotationCollection'] = Field(alias='__typename', default='AnnotationCollection', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_AnnotationCollectionRef
        name = 'AnnotationCollectionRef'
        type = 'AnnotationCollection'

class AnnotationCoordinates(_DeferredModel):
    """A discrete coordinate an annotation is pinned to, e.g. a timepoint or a channel"""
    typename: Literal['Coordinate'] = Field(alias='__typename', default='Coordinate', exclude=True)
    name: str
    "The name of the coordinate, e.g. 't' or 'c'"
    value: int
    'The value along that coordinate'
    model_config = ConfigDict(frozen=True)

class AnnotationIntrinsicBbox(_DeferredModel):
    """An axis-aligned bounding box, as a min and a max corner"""
    typename: Literal['BoundingBox'] = Field(alias='__typename', default='BoundingBox', exclude=True)
    min: tuple[float, ...]
    'The lower corner, in the coordinate order of the coordinate system'
    max: tuple[float, ...]
    'The upper corner, in the coordinate order of the coordinate system'
    model_config = ConfigDict(frozen=True)

class AnnotationJudgedOnBase(_DeferredModel):
    id: ID
    model_config = ConfigDict(frozen=True)

class AnnotationJudgedOnBaseAnnotationLens(AnnotationJudgedOnBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class AnnotationJudgedOnBaseArrayLens(AnnotationJudgedOnBase, Lensable, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class AnnotationJudgedOnBaseFixtureLens(AnnotationJudgedOnBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class AnnotationJudgedOnBaseMeshLens(AnnotationJudgedOnBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class AnnotationJudgedOnBaseNetworkLens(AnnotationJudgedOnBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class AnnotationJudgedOnBaseSparseLens(AnnotationJudgedOnBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class AnnotationJudgedOnBaseTableLens(AnnotationJudgedOnBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class AnnotationJudgedOnBaseCatchAll(AnnotationJudgedOnBase, _DeferredModel):
    """Catch all class for AnnotationJudgedOnBase"""
    typename: str = Field(alias='__typename', exclude=True)

class Annotation(AnnotationTrait, MikroFetchable, _DeferredModel):
    """A human-drawn shape in an annotation collection's coordinate system. It belongs to the collection, not to a scene: delete the scene and the annotation survives"""
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    index: int | None = Field(default=None)
    "The shape's index in its collection: positive, unique there, never handed out twice. A table keyed by the collection is looked up by it, never by `id`. Null only for a shape no mutation drew"
    name: str
    kind: AnnotationKind
    vectors: tuple[tuple[float, ...], ...]
    coordinates: tuple[AnnotationCoordinates, ...]
    'The discrete coordinates this annotation is pinned to. A coordinate the annotation does not pin is one it spans'
    coordinate_system: CoordinateSystem | None = Field(default=None, alias='coordinateSystem')
    "The coordinate system this annotation's vectors are expressed in: its collection's own system"
    intrinsic_bbox: AnnotationIntrinsicBbox | None = Field(default=None, alias='intrinsicBbox')
    "The annotation's bounding box in the nearest intrinsic space its collection's chain reaches, derived from every corner of its geometry (an affine-transformed box is not a box: min/max alone gives a strictly too-small answer under rotation or shear). Intrinsic, not world: world is scene-owned, and one collection can sit in two scenes under two registrations. **Not always a dataset's pixel grid**: a registration, or a derivation that changes rank, is not something a box can be pushed across -- it says nothing about the axes it does not name, so there is no extent to give them -- and the box then stays in the collection's own drawing space. Boxes compare only within one frame, which is why the spatial filters require a collection or coordinate system alongside"
    stroke_color: tuple[int, ...] | None = Field(default=None, alias='strokeColor')
    'The stroke (outline) color of the geometry, as RGBA'
    fill_color: tuple[int, ...] | None = Field(default=None, alias='fillColor')
    'The fill color of the geometry, as RGBA, or null for no fill'
    stroke_width: float = Field(alias='strokeWidth')
    "The stroke width of the geometry, in the drawing space's units. One number for every direction, so it is a well-defined length only where that space's axes share a scale"
    filled: bool
    'Whether the geometry is filled with fill_color'
    source_ids: tuple[ID, ...] = Field(alias='sourceIds')
    "The ids of the shapes this one was made from, in declared order: `derivedFrom` without the links, cheap enough for every shape of a scene's list. Empty for a shape drawn from nothing. What a viewer reads to tell a refinement from the shape it refines"
    origin: Origin
    'JUDGED: a person drew it, looking at `judgedOn` (and any `derivedFrom` shapes). COMPUTED: a function made it'
    judged_on: tuple[Annotated[AnnotationJudgedOnBaseAnnotationLens | AnnotationJudgedOnBaseArrayLens | AnnotationJudgedOnBaseFixtureLens | AnnotationJudgedOnBaseMeshLens | AnnotationJudgedOnBaseNetworkLens | AnnotationJudgedOnBaseSparseLens | AnnotationJudgedOnBaseTableLens, Field(discriminator='typename')] | AnnotationJudgedOnBaseCatchAll, ...] = Field(alias='judgedOn')
    "(JUDGED shapes) The lenses the person judged the shape on, in declared order: the channels or layers they looked at, e.g. the marker a neurite was traced in. Metadata only: it neither pins the shape (`coordinates`) nor places it (the collection's own edges)"
    collection: AnnotationCollectionRef
    "The collection this annotation belongs to; its vectors are expressed in the collection's own coordinate system"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_AnnotationCollectionRef, _fragment_CoordinateSystem, _fragment_Annotation))
        name = 'Annotation'
        type = 'Annotation'
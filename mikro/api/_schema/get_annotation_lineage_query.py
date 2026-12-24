from datetime import datetime
from mikro.traits import AnnotationTrait, Lensable, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .annotation import Annotation
from .base import _DeferredModel
from .documents import _fragment_Annotation, _fragment_AnnotationCollectionRef, _fragment_AnnotationSource, _fragment_Axis, _fragment_CoordinateSystem
from .enums import AnnotationKind, AnnotationRelation

class AnnotationSourceLensBase(_DeferredModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    id: ID
    model_config = ConfigDict(frozen=True)

class AnnotationSourceLensBaseAnnotationLens(AnnotationSourceLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class AnnotationSourceLensBaseArrayLens(AnnotationSourceLensBase, Lensable, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class AnnotationSourceLensBaseFixtureLens(AnnotationSourceLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class AnnotationSourceLensBaseMeshLens(AnnotationSourceLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class AnnotationSourceLensBaseNetworkLens(AnnotationSourceLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class AnnotationSourceLensBaseSparseLens(AnnotationSourceLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class AnnotationSourceLensBaseTableLens(AnnotationSourceLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class AnnotationSourceLensBaseCatchAll(AnnotationSourceLensBase, _DeferredModel):
    """Catch all class for AnnotationSourceLensBase"""
    typename: str = Field(alias='__typename', exclude=True)

class AnnotationSourceSource(AnnotationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    id: ID
    name: str
    kind: AnnotationKind
    model_config = ConfigDict(frozen=True)

class AnnotationSourceChild(AnnotationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    id: ID
    name: str
    kind: AnnotationKind
    model_config = ConfigDict(frozen=True)

class AnnotationSource(MikroFetchable, _DeferredModel):
    """One thing a shape was made from: a shape (refined, converted, split, merged) or, for a JUDGED shape, a lens the person looked at. A record of the act, never an edge in space -- both shapes are placed by their collections, and editing either afterwards changes nothing here"""
    typename: Literal['AnnotationSource'] = Field(alias='__typename', default='AnnotationSource', exclude=True)
    id: ID
    relation: AnnotationRelation | None = Field(default=None)
    'How the child came from the source shape. Null on a lens source'
    lens: Annotated[AnnotationSourceLensBaseAnnotationLens | AnnotationSourceLensBaseArrayLens | AnnotationSourceLensBaseFixtureLens | AnnotationSourceLensBaseMeshLens | AnnotationSourceLensBaseNetworkLens | AnnotationSourceLensBaseSparseLens | AnnotationSourceLensBaseTableLens, Field(discriminator='typename')] | AnnotationSourceLensBaseCatchAll | None = Field(default=None)
    '(JUDGED shapes) The lens the person judged the shape on: the channel or layer they looked at'
    reason: str | None = Field(default=None)
    'A free-form note on why or how, if one was given'
    created_at: datetime = Field(alias='createdAt')
    'When the child was made from the source'
    source: AnnotationSourceSource | None = Field(default=None)
    'The shape it was made from. It cannot be deleted while this shape stands, unless the delete cascades to it. Null on a lens source'
    child: AnnotationSourceChild
    'The shape that was made'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_AnnotationSource
        name = 'AnnotationSource'
        type = 'AnnotationSource'

class GetAnnotationLineageQueryAnnotation(AnnotationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    id: ID
    derived_from: tuple[AnnotationSource, ...] = Field(alias='derivedFrom')
    "The shapes this one was made from, and how, in the order its creator named them: the other end of `derivedAnnotations`. Empty for a shape drawn from nothing. Shape to shape only -- what *data* a shape was computed from is its collection's `derivedFrom`, and what was computed from it is `derivedResidents`"
    derived_annotations: tuple[Annotation, ...] = Field(alias='derivedAnnotations')
    'The shapes made from this one -- refined, converted, split out of it or merged from it -- oldest first, in any collection. How each was made is on its own `derivedFrom`. Shapes, never containers: data computed from this shape is `derivedResidents`'
    model_config = ConfigDict(frozen=True)

class GetAnnotationLineageQuery(_DeferredModel):
    """ A shape's own lineage: the shapes it was made from (and how), and the shapes made from it."""
    annotation: GetAnnotationLineageQueryAnnotation
    'Get a single annotation by ID (or by the UUID that was its ID before shapes got integer ids)'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_AnnotationCollectionRef, _fragment_CoordinateSystem, _fragment_Annotation, _fragment_AnnotationSource, 'query GetAnnotationLineage($id: ID!) {\n  annotation(id: $id) {\n    id\n    derivedFrom {\n      ...AnnotationSource\n      __typename\n    }\n    derivedAnnotations {\n      ...Annotation\n      __typename\n    }\n    __typename\n  }\n}'))
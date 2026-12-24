from mikro.traits import AnnotationTrait, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_ClassMention
from .enums import ClassVerb

class ClassMentionKind(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ClassMentionAnchor(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/coordinateanchor']] = '@mikro/coordinateanchor'
    typename: Literal['CoordinateAnchor'] = Field(alias='__typename', default='CoordinateAnchor', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class ClassMentionAnnotation(AnnotationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class ClassMentionSegmentation(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/coordinateanchor']] = '@mikro/coordinateanchor'
    typename: Literal['CoordinateAnchor'] = Field(alias='__typename', default='CoordinateAnchor', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class ClassMention(MikroFetchable, _DeferredModel):
    """Data pointing at a kind: LABELS (a channel shows it) or CLASSIFIES (a shape or a semantic-mask label is one of it)"""
    typename: Literal['ClassMention'] = Field(alias='__typename', default='ClassMention', exclude=True)
    id: ID
    verb: ClassVerb
    kind: ClassMentionKind
    anchor: ClassMentionAnchor | None = Field(default=None)
    annotation: ClassMentionAnnotation | None = Field(default=None)
    segmentation: ClassMentionSegmentation | None = Field(default=None)
    label: int | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ClassMention
        name = 'ClassMention'
        type = 'ClassMention'
from datetime import datetime
from mikro.traits import AnnotationTrait, MikroFetchable
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .documents import _fragment_InstanceMention
from .enums import InstanceVerb

class InstanceMentionEntity(BaseModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class InstanceMentionAnchor(BaseModel):
    __identifier__: ClassVar[Literal['@mikro/coordinateanchor']] = '@mikro/coordinateanchor'
    typename: Literal['CoordinateAnchor'] = Field(alias='__typename', default='CoordinateAnchor', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class InstanceMentionAnnotation(AnnotationTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class InstanceMentionSegmentation(BaseModel):
    __identifier__: ClassVar[Literal['@mikro/coordinateanchor']] = '@mikro/coordinateanchor'
    typename: Literal['CoordinateAnchor'] = Field(alias='__typename', default='CoordinateAnchor', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class InstanceMentionScalar(BaseModel):
    __identifier__: ClassVar[Literal['@mikro/scalardataset']] = '@mikro/scalardataset'
    typename: Literal['ScalarDataset'] = Field(alias='__typename', default='ScalarDataset', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class InstanceMentionMeasurement(BaseModel):
    __identifier__: ClassVar[Literal['@mikro/event']] = '@mikro/event'
    typename: Literal['Event'] = Field(alias='__typename', default='Event', exclude=True)
    id: ID
    start: datetime | None = Field(default=None)
    'When it began; null when no one knows'
    model_config = ConfigDict(frozen=True)

class InstanceMention(MikroFetchable, BaseModel):
    """Data pointing at one thing: MEASURES (an anchor or a scalar is about it) or MARKS (a shape or an instance-mask label shows where it is)"""
    typename: Literal['InstanceMention'] = Field(alias='__typename', default='InstanceMention', exclude=True)
    id: ID
    verb: InstanceVerb
    entity: InstanceMentionEntity
    anchor: InstanceMentionAnchor | None = Field(default=None)
    annotation: InstanceMentionAnnotation | None = Field(default=None)
    segmentation: InstanceMentionSegmentation | None = Field(default=None)
    'The anchor carrying the mask; `label` is the value'
    label: int | None = Field(default=None)
    scalar: InstanceMentionScalar | None = Field(default=None)
    measurement: InstanceMentionMeasurement | None = Field(default=None)
    'The measurement that acquired the data: (MEASURES) its own; (MARKS) that of the data under the shape or mask label (the images a shape OVERLAPS), the latest when several. Null when never recorded'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_InstanceMention
        name = 'InstanceMention'
        type = 'InstanceMention'
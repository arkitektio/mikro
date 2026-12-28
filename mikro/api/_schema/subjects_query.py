from mikro.traits import MikroFetchable
from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null
from .documents import _fragment_InstanceMention, _fragment_Subject
from .enums import LineageNodeKind
from .instance_mention import InstanceMention
from .lineage_root_input import LineageRootInput

class SubjectVia(_DeferredModel):
    typename: Literal['LineageRef'] = Field(alias='__typename', default='LineageRef', exclude=True)
    key: ID
    '`<kind>:<id>`, the key `lineage` gives it'
    kind: LineageNodeKind
    'What it is'
    id: ID
    'Its ID, as its own query takes it'
    name: str
    'Its name'
    model_config = ConfigDict(frozen=True)

class Subject(MikroFetchable, _DeferredModel):
    """An entity some data is about: a MEASURES mention of the data itself, or (`depth` > 0) of something it was made from, named in `via`"""
    typename: Literal['Subject'] = Field(alias='__typename', default='Subject', exclude=True)
    mention: InstanceMention
    'The MEASURES mention: the entity, which of its features, the measurement that acquired it'
    depth: int
    '0 when the data itself says it; else how many lineage hops up the container saying it is'
    via: SubjectVia | None = Field(default=None)
    'The container the mention is of, when it is not the data itself: the image a mask was segmented from, the image a shape is drawn over'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_InstanceMention, _fragment_Subject))
        name = 'Subject'
        type = 'Subject'

class SubjectsQuery(_DeferredModel):
    """ What data is about, through what it was made from: nearest first."""
    subjects: tuple[Subject, ...]
    "What some data is about, through what it was made from: the MEASURES mentions of `start` and of every container `up` hops up its lineage, nearest first, each with `depth` and the container it was said of (`via`). A mask, a table or a crop says nothing of its own and answers with its image's; a shape (or a collection, by its newest shapes) answers with what the images it OVERLAPS measure, one hop up, wherever both are registered. Computed on every read; nothing is stored"

    class Arguments(_DeferredModel):
        start: LineageRootInput
        up: Annotated[int | None, GraphQLDefault('4'), BeforeValidator(_not_null)] = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_InstanceMention, _fragment_Subject, 'query Subjects($start: LineageRootInput!, $up: Int! = 4) {\n  subjects(start: $start, up: $up) {\n    ...Subject\n    __typename\n  }\n}'))
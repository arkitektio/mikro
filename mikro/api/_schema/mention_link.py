from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_MentionLink
from .enums import InstanceVerb

class MentionLinkEntityKind(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class MentionLinkEntity(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    kind: MentionLinkEntityKind
    model_config = ConfigDict(frozen=True)

class MentionLink(MikroFetchable, _DeferredModel):
    """Data pointing at one thing: MEASURES (an anchor or a scalar is about it) or MARKS (a shape or an instance-mask label shows where it is)"""
    typename: Literal['InstanceMention'] = Field(alias='__typename', default='InstanceMention', exclude=True)
    id: ID
    verb: InstanceVerb
    feature: str
    'Which feature of the entity: `general` (the whole thing), `soma`, `ais.start`'
    entity: MentionLinkEntity
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_MentionLink
        name = 'MentionLink'
        type = 'InstanceMention'
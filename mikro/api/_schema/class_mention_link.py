from mikro.traits import MikroFetchable
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .documents import _fragment_ClassMentionLink
from .enums import ClassVerb

class ClassMentionLinkKind(BaseModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ClassMentionLink(MikroFetchable, BaseModel):
    """Data pointing at a kind: LABELS (a channel shows it) or CLASSIFIES (a shape or a semantic-mask label is one of it)"""
    typename: Literal['ClassMention'] = Field(alias='__typename', default='ClassMention', exclude=True)
    id: ID
    verb: ClassVerb
    feature: str
    'Which feature of the kind: `general` (one of it), `soma` (a soma of one)'
    kind: ClassMentionLinkKind
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ClassMentionLink
        name = 'ClassMentionLink'
        type = 'ClassMention'
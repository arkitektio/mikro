from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .class_mention import ClassMention
from .documents import _fragment_ClassMention
from .enums import ClassVerb
from .mention_source_input import MentionSourceInput

class CreateClassMentionInput(_DeferredModel):
    """Data showing a kind (LABELS: an anchor) or one of it (CLASSIFIES: a shape or a semantic-mask label)"""
    verb: ClassVerb
    source: 'MentionSourceInput'
    kind: ID | None = None
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None)
    feature: Annotated[str | None, GraphQLDefault('general'), BeforeValidator(_not_null)] = Field(default=None, description='Which feature: `general` (the whole thing), or one the kind declares (`soma`, `ais.start`)')
    'Which feature: `general` (the whole thing), or one the kind declares (`soma`, `ais.start`)\nDefault: general'

    @_signature_only
    def __init__(self, *, verb: 'ClassVerb', source: 'MentionSourceInput', kind: 'IDCoercible | None'=None, kind_key: 'str | None'=None, feature: 'str'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateClassMentionMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_class_mention: ClassMention = Field(alias='createClassMention')
    'Say data shows a kind (LABELS) or one of it (CLASSIFIES)'

    class Arguments(_DeferredModel):
        input: CreateClassMentionInput

    class Meta:
        document = '\n\n'.join((_fragment_ClassMention, 'mutation CreateClassMention($input: CreateClassMentionInput!) {\n  createClassMention(input: $input) {\n    ...ClassMention\n    __typename\n  }\n}'))
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .class_mention_link import ClassMentionLink
from .documents import _fragment_ClassMentionLink

class MoveClassMentionInput(_DeferredModel):
    """Re-point a class mention: its id and who made it stay"""
    id: ID
    kind: ID | None = Field(default=None, description='The kind it now shows; left out, the same')
    feature: str | None = Field(default=None, description='The feature of it; left out, the same')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', kind: 'IDCoercible | None'=None, feature: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MoveClassMentionMutation(_DeferredModel):
    """No documentation found for this operation."""
    move_class_mention: ClassMentionLink = Field(alias='moveClassMention')
    'Re-point a class mention to another kind or feature (curators), checked as if made there; its id and provenance stay'

    class Arguments(_DeferredModel):
        input: MoveClassMentionInput

    class Meta:
        document = '\n\n'.join((_fragment_ClassMentionLink, 'mutation MoveClassMention($input: MoveClassMentionInput!) {\n  moveClassMention(input: $input) {\n    ...ClassMentionLink\n    __typename\n  }\n}'))
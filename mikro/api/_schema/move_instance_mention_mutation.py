from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_MentionLink
from .mention_link import MentionLink

class MoveInstanceMentionInput(BaseModel):
    """Re-point an instance mention: its id and who made it stay"""
    id: ID
    entity: ID | None = Field(default=None, description='The thing it now is or is about; left out, the same')
    feature: str | None = Field(default=None, description='The feature of it; left out, the same')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', entity: 'IDCoercible | None'=None, feature: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MoveInstanceMentionMutation(BaseModel):
    """No documentation found for this operation."""
    move_instance_mention: MentionLink = Field(alias='moveInstanceMention')
    'Re-point an instance mention to another thing or feature (curators), checked as if made there; its id and provenance stay'

    class Arguments(BaseModel):
        input: MoveInstanceMentionInput

    class Meta:
        document = '\n\n'.join((_fragment_MentionLink, 'mutation MoveInstanceMention($input: MoveInstanceMentionInput!) {\n  moveInstanceMention(input: $input) {\n    ...MentionLink\n    __typename\n  }\n}'))
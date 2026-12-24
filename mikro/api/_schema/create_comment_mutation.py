from kursiv import Descendants, DescendantsCoercible
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .comment import Comment
from .documents import _fragment_Comment

class CreateCommentInput(_DeferredModel):
    """A comment on an object, or a reply to one on it"""
    identifier: str = Field(description='The structure of the object: @mikro/entity')
    object: ID = Field(description="The object's id")
    descendants: Descendants = Field(description='The body: paragraphs and quotes of text, links and mentions')
    parent: ID | None = Field(default=None, description='The comment it answers, on the same object')

    @_signature_only
    def __init__(self, *, identifier: 'str', object: 'IDCoercible', descendants: 'DescendantsCoercible', parent: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateCommentMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_comment: Comment = Field(alias='createComment')
    'Comment on an object, or answer a comment on it: paragraphs and quotes of text, links, and mentions of people and objects'

    class Arguments(_DeferredModel):
        input: CreateCommentInput

    class Meta:
        document = '\n\n'.join((_fragment_Comment, 'mutation CreateComment($input: CreateCommentInput!) {\n  createComment(input: $input) {\n    ...Comment\n    __typename\n  }\n}'))
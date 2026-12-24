from kursiv import Descendants, DescendantsCoercible
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .comment import Comment
from .documents import _fragment_Comment

class UpdateCommentInput(_DeferredModel):
    """A new body for one's own comment"""
    id: ID
    descendants: Descendants

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', descendants: 'DescendantsCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateCommentMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_comment: Comment = Field(alias='updateComment')
    "Change a comment's body: its author's (curators and admins: anyone's)"

    class Arguments(_DeferredModel):
        input: UpdateCommentInput

    class Meta:
        document = '\n\n'.join((_fragment_Comment, 'mutation UpdateComment($input: UpdateCommentInput!) {\n  updateComment(input: $input) {\n    ...Comment\n    __typename\n  }\n}'))
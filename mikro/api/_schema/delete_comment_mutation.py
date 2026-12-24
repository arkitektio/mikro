from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel

class DeleteCommentMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_comment: ID = Field(alias='deleteComment')
    "Trash a comment with its replies: its author's (curators and admins: anyone's); restorable until purged"

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = 'mutation DeleteComment($id: ID!) {\n  deleteComment(id: $id)\n}'
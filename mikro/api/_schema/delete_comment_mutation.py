from pydantic import BaseModel, Field
from rath.scalars import ID

class DeleteCommentMutation(BaseModel):
    """No documentation found for this operation."""
    delete_comment: ID = Field(alias='deleteComment')
    "Trash a comment with its replies: its author's (curators and admins: anyone's); restorable until purged"

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = 'mutation DeleteComment($id: ID!) {\n  deleteComment(id: $id)\n}'
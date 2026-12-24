from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _signature_only
from .comment import Comment
from .documents import _fragment_Comment

class ResolveCommentInput(BaseModel):
    """Resolve a comment, or reopen it"""
    id: ID
    resolved: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', resolved: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ResolveCommentMutation(BaseModel):
    """No documentation found for this operation."""
    resolve_comment: Comment = Field(alias='resolveComment')
    'Resolve a comment, or reopen it (`resolved: false`)'

    class Arguments(BaseModel):
        input: ResolveCommentInput

    class Meta:
        document = '\n\n'.join((_fragment_Comment, 'mutation ResolveComment($input: ResolveCommentInput!) {\n  resolveComment(input: $input) {\n    ...Comment\n    __typename\n  }\n}'))
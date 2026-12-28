from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .comment import Comment
from .documents import _fragment_Comment

class ResolveCommentInput(_DeferredModel):
    """Resolve a comment, or reopen it"""
    id: ID
    resolved: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = None
    'Default: True'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', resolved: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ResolveCommentMutation(_DeferredModel):
    """No documentation found for this operation."""
    resolve_comment: Comment = Field(alias='resolveComment')
    'Resolve a comment, or reopen it (`resolved: false`)'

    class Arguments(_DeferredModel):
        input: ResolveCommentInput

    class Meta:
        document = '\n\n'.join((_fragment_Comment, 'mutation ResolveComment($input: ResolveCommentInput!) {\n  resolveComment(input: $input) {\n    ...Comment\n    __typename\n  }\n}'))
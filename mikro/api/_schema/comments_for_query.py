from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .comment import Comment
from .documents import _fragment_Comment, _fragment_CommentThread
from .offset_pagination_input import OffsetPaginationInput

class CommentThread(Comment, MikroFetchable, _DeferredModel):
    """A remark on an object; a thread is the comments on one object, replies under what they answer."""
    typename: Literal['Comment'] = Field(alias='__typename', default='Comment', exclude=True)
    replies: tuple[Comment, ...]
    'The comments answering it, oldest first'
    model_config = ConfigDict(frozen=True)

    class Meta(Comment.Meta):
        document = '\n\n'.join((_fragment_Comment, _fragment_CommentThread))
        name = 'CommentThread'
        type = 'Comment'

class CommentsForQuery(_DeferredModel):
    """No documentation found for this operation."""
    comments_for: tuple[CommentThread, ...] = Field(alias='commentsFor')
    'The threads on an object (an entity, kind, event, protocol, project, dataset, annotation or collection), oldest first: comments answering none, each with its replies. `resolved` keeps open (false) or resolved (true) ones'

    class Arguments(_DeferredModel):
        identifier: str
        object: ID
        resolved: bool | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Comment, _fragment_CommentThread, 'query CommentsFor($identifier: String!, $object: ID!, $resolved: Boolean, $pagination: OffsetPaginationInput) {\n  commentsFor(\n    identifier: $identifier\n    object: $object\n    resolved: $resolved\n    pagination: $pagination\n  ) {\n    ...CommentThread\n    __typename\n  }\n}'))
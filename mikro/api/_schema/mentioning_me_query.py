from pydantic import Field
from .base import _DeferredModel
from .comment import Comment
from .documents import _fragment_Comment
from .offset_pagination_input import OffsetPaginationInput

class MentioningMeQuery(_DeferredModel):
    """No documentation found for this operation."""
    mentioning_me: tuple[Comment, ...] = Field(alias='mentioningMe')
    'The comments mentioning the caller, newest first'

    class Arguments(_DeferredModel):
        resolved: bool | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Comment, 'query MentioningMe($resolved: Boolean, $pagination: OffsetPaginationInput) {\n  mentioningMe(resolved: $resolved, pagination: $pagination) {\n    ...Comment\n    __typename\n  }\n}'))
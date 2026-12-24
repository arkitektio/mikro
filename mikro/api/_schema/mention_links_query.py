from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_MentionLink
from .instance_mention_filter import InstanceMentionFilter
from .mention_link import MentionLink
from .offset_pagination_input import OffsetPaginationInput

class MentionLinksQuery(_DeferredModel):
    """No documentation found for this operation."""
    instance_mentions: tuple[MentionLink, ...] = Field(alias='instanceMentions')
    'List instance mentions: data about a thing (MEASURES) or showing where it is (MARKS)'

    class Arguments(_DeferredModel):
        filters: InstanceMentionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_MentionLink, 'query MentionLinks($filters: InstanceMentionFilter, $pagination: OffsetPaginationInput) {\n  instanceMentions(filters: $filters, pagination: $pagination) {\n    ...MentionLink\n    __typename\n  }\n}'))
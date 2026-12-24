from pydantic import BaseModel, Field
from .documents import _fragment_InstanceMention
from .instance_mention import InstanceMention
from .instance_mention_filter import InstanceMentionFilter
from .offset_pagination_input import OffsetPaginationInput

class ListInstanceMentionsQuery(BaseModel):
    """No documentation found for this operation."""
    instance_mentions: tuple[InstanceMention, ...] = Field(alias='instanceMentions')
    'List instance mentions: data about a thing (MEASURES) or showing where it is (MARKS)'

    class Arguments(BaseModel):
        filters: InstanceMentionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_InstanceMention, 'query ListInstanceMentions($filters: InstanceMentionFilter, $pagination: OffsetPaginationInput) {\n  instanceMentions(filters: $filters, pagination: $pagination) {\n    ...InstanceMention\n    __typename\n  }\n}'))
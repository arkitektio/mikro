from pydantic import Field
from .base import _DeferredModel
from .class_mention import ClassMention
from .class_mention_filter import ClassMentionFilter
from .documents import _fragment_ClassMention
from .offset_pagination_input import OffsetPaginationInput

class ListClassMentionsQuery(_DeferredModel):
    """No documentation found for this operation."""
    class_mentions: tuple[ClassMention, ...] = Field(alias='classMentions')
    'List class mentions: data showing a kind (LABELS) or one of it (CLASSIFIES)'

    class Arguments(_DeferredModel):
        filters: ClassMentionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_ClassMention, 'query ListClassMentions($filters: ClassMentionFilter, $pagination: OffsetPaginationInput) {\n  classMentions(filters: $filters, pagination: $pagination) {\n    ...ClassMention\n    __typename\n  }\n}'))
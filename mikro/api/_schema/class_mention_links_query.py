from pydantic import Field
from .base import _DeferredModel
from .class_mention_filter import ClassMentionFilter
from .class_mention_link import ClassMentionLink
from .documents import _fragment_ClassMentionLink
from .offset_pagination_input import OffsetPaginationInput

class ClassMentionLinksQuery(_DeferredModel):
    """No documentation found for this operation."""
    class_mentions: tuple[ClassMentionLink, ...] = Field(alias='classMentions')
    'List class mentions: data showing a kind (LABELS) or one of it (CLASSIFIES)'

    class Arguments(_DeferredModel):
        filters: ClassMentionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_ClassMentionLink, 'query ClassMentionLinks($filters: ClassMentionFilter, $pagination: OffsetPaginationInput) {\n  classMentions(filters: $filters, pagination: $pagination) {\n    ...ClassMentionLink\n    __typename\n  }\n}'))
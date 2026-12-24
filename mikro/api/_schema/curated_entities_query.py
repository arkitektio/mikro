from pydantic import Field
from .base import _DeferredModel
from .curated_entity import CuratedEntity
from .documents import _fragment_CuratedEntity
from .entity_filter import EntityFilter
from .offset_pagination_input import OffsetPaginationInput

class CuratedEntitiesQuery(_DeferredModel):
    """No documentation found for this operation."""
    entities: tuple[CuratedEntity, ...]
    'List entities: the things data is about and protocols happen to'

    class Arguments(_DeferredModel):
        filters: EntityFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_CuratedEntity, 'query CuratedEntities($filters: EntityFilter, $pagination: OffsetPaginationInput) {\n  entities(filters: $filters, pagination: $pagination) {\n    ...CuratedEntity\n    __typename\n  }\n}'))
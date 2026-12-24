from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_Entity, _fragment_EntityKind, _fragment_Parameter
from .entity import Entity
from .entity_filter import EntityFilter
from .offset_pagination_input import OffsetPaginationInput

class ListEntitiesQuery(_DeferredModel):
    """No documentation found for this operation."""
    entities: tuple[Entity, ...]
    'List entities: the things data is about and protocols happen to'

    class Arguments(_DeferredModel):
        filters: EntityFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_EntityKind, _fragment_Entity, 'query ListEntities($filters: EntityFilter, $pagination: OffsetPaginationInput) {\n  entities(filters: $filters, pagination: $pagination) {\n    ...Entity\n    __typename\n  }\n}'))
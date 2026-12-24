from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_EntityKind, _fragment_Parameter
from .entity_kind import EntityKind
from .entity_kind_filter import EntityKindFilter
from .offset_pagination_input import OffsetPaginationInput

class ListEntityKindsQuery(_DeferredModel):
    """No documentation found for this operation."""
    entity_kinds: tuple[EntityKind, ...] = Field(alias='entityKinds')
    'List the kinds of things (Animal, Cell, MAP2)'

    class Arguments(_DeferredModel):
        filters: EntityKindFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_EntityKind, 'query ListEntityKinds($filters: EntityKindFilter, $pagination: OffsetPaginationInput) {\n  entityKinds(filters: $filters, pagination: $pagination) {\n    ...EntityKind\n    __typename\n  }\n}'))
from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_KindFeature, _fragment_KindShape
from .entity_kind_filter import EntityKindFilter
from .kind_shape import KindShape
from .offset_pagination_input import OffsetPaginationInput

class KindShapesQuery(_DeferredModel):
    """No documentation found for this operation."""
    entity_kinds: tuple[KindShape, ...] = Field(alias='entityKinds')
    'List the kinds of things (Animal, Cell, MAP2)'

    class Arguments(_DeferredModel):
        filters: EntityKindFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_KindFeature, _fragment_KindShape, 'query KindShapes($filters: EntityKindFilter, $pagination: OffsetPaginationInput) {\n  entityKinds(filters: $filters, pagination: $pagination) {\n    ...KindShape\n    __typename\n  }\n}'))
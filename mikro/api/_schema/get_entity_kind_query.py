from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_EntityKind, _fragment_Parameter
from .entity_kind import EntityKind

class GetEntityKindQuery(_DeferredModel):
    """No documentation found for this operation."""
    entity_kind: EntityKind = Field(alias='entityKind')
    'Get a kind by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_EntityKind, 'query GetEntityKind($id: ID!) {\n  entityKind(id: $id) {\n    ...EntityKind\n    __typename\n  }\n}'))
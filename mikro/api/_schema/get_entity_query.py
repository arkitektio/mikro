from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_Entity, _fragment_EntityKind, _fragment_Parameter
from .entity import Entity

class GetEntityQuery(_DeferredModel):
    """No documentation found for this operation."""
    entity: Entity
    'Get an entity by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_EntityKind, _fragment_Entity, 'query GetEntity($id: ID!) {\n  entity(id: $id) {\n    ...Entity\n    __typename\n  }\n}'))
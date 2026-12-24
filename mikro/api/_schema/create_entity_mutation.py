from pydantic import Field
from .base import _DeferredModel
from .create_entity_input import CreateEntityInput
from .documents import _fragment_Entity, _fragment_EntityKind, _fragment_Parameter
from .entity import Entity

class CreateEntityMutation(_DeferredModel):
    """ With `reference`, get-or-create: the same reference names the same entity."""
    create_entity: Entity = Field(alias='createEntity')
    'Create an entity; with a `reference`, return the one holding it'

    class Arguments(_DeferredModel):
        input: CreateEntityInput

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_EntityKind, _fragment_Entity, 'mutation CreateEntity($input: CreateEntityInput!) {\n  createEntity(input: $input) {\n    ...Entity\n    __typename\n  }\n}'))
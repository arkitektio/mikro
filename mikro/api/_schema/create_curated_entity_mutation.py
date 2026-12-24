from pydantic import Field
from .base import _DeferredModel
from .create_entity_input import CreateEntityInput
from .curated_entity import CuratedEntity
from .documents import _fragment_CuratedEntity

class CreateCuratedEntityMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_entity: CuratedEntity = Field(alias='createEntity')
    'Create an entity; with a `reference`, return the one holding it'

    class Arguments(_DeferredModel):
        input: CreateEntityInput

    class Meta:
        document = '\n\n'.join((_fragment_CuratedEntity, 'mutation CreateCuratedEntity($input: CreateEntityInput!) {\n  createEntity(input: $input) {\n    ...CuratedEntity\n    __typename\n  }\n}'))
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_ScalarDataset
from .scalar_dataset import ScalarDataset

class EntityScalarsQueryEntity(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    scalars: tuple[ScalarDataset, ...]
    'Scalars about it: measuring it, or computed one hop from data that measures or marks it'
    model_config = ConfigDict(frozen=True)

class EntityScalarsQuery(_DeferredModel):
    """ Scalars about an entity: its own, and those one hop below data that measures or marks it."""
    entity: EntityScalarsQueryEntity
    'Get an entity by ID'

    class Arguments(_DeferredModel):
        id: ID
        key: str | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_ScalarDataset, 'query EntityScalars($id: ID!, $key: String) {\n  entity(id: $id) {\n    scalars(key: $key) {\n      ...ScalarDataset\n      __typename\n    }\n    __typename\n  }\n}'))
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_MeasuredNode
from .measured_node import MeasuredNode

class EntityMeasuredQueryEntity(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    measured: tuple[MeasuredNode, ...]
    'What was measured from the data pointing at it (MEASURED derivation edges), and from what was made from that data. Walked on every read, nothing stored; the first 100 pieces of data count'
    model_config = ConfigDict(frozen=True)

class EntityMeasuredQuery(_DeferredModel):
    """ What was measured from the data pointing at an entity (MEASURED edges), walked at query time."""
    entity: EntityMeasuredQueryEntity
    'Get an entity by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_MeasuredNode, 'query EntityMeasured($id: ID!) {\n  entity(id: $id) {\n    measured {\n      ...MeasuredNode\n      __typename\n    }\n    __typename\n  }\n}'))
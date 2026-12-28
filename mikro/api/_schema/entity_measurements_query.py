from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null
from .documents import _fragment_Event, _fragment_InstanceMention, _fragment_Participant
from .event import Event

class EntityMeasurementsQueryEntity(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    measurements: tuple[Event, ...]
    'Its measurements in time order, current records only; `inherited` adds those of what it is part of, `parts` those of what it is made of'
    model_config = ConfigDict(frozen=True)

class EntityMeasurementsQuery(_DeferredModel):
    """No documentation found for this operation."""
    entity: EntityMeasurementsQueryEntity
    'Get an entity by ID'

    class Arguments(_DeferredModel):
        id: ID
        inherited: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = Field(default=None)
        parts: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_InstanceMention, _fragment_Participant, _fragment_Event, 'query EntityMeasurements($id: ID!, $inherited: Boolean! = true, $parts: Boolean! = false) {\n  entity(id: $id) {\n    measurements(inherited: $inherited, parts: $parts) {\n      ...Event\n      __typename\n    }\n    __typename\n  }\n}'))
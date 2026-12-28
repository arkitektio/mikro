from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Any, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null
from .documents import _fragment_Event, _fragment_InstanceMention, _fragment_Participant
from .event import Event

class EntityHistoryQueryEntityHistory(_DeferredModel):
    typename: Literal['Participant'] = Field(alias='__typename', default='Participant', exclude=True)
    role: str
    parameters: Any
    "Its own parameter values (a reagent's volume); empty for a user blind to what was used"
    event: Event
    model_config = ConfigDict(frozen=True)

class EntityHistoryQueryEntity(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    history: tuple[EntityHistoryQueryEntityHistory, ...]
    'Its participations in procedures and occurrences, in time order; `inherited` adds those of what it is part of'
    model_config = ConfigDict(frozen=True)

class EntityHistoryQuery(_DeferredModel):
    """ Its participations in procedures and occurrences; `inherited` adds those of what it is part of."""
    entity: EntityHistoryQueryEntity
    'Get an entity by ID'

    class Arguments(_DeferredModel):
        id: ID
        inherited: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_InstanceMention, _fragment_Participant, _fragment_Event, 'query EntityHistory($id: ID!, $inherited: Boolean! = true) {\n  entity(id: $id) {\n    history(inherited: $inherited) {\n      role\n      parameters\n      event {\n        ...Event\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n}'))
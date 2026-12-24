from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_PlannedEvent, _fragment_PlannedParticipant
from .enums import EventCategory, PlanStatus

class PlannedParticipantEntity(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class PlannedParticipantKind(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class PlannedParticipant(MikroFetchable, _DeferredModel):
    """What a plan will involve: an entity, or a count of a kind still to be made"""
    typename: Literal['PlannedParticipant'] = Field(alias='__typename', default='PlannedParticipant', exclude=True)
    id: ID
    role: str
    count: int
    entity: PlannedParticipantEntity | None = Field(default=None)
    'One that exists'
    kind: PlannedParticipantKind | None = Field(default=None)
    'Of what still to be made: 4 slices'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_PlannedParticipant
        name = 'PlannedParticipant'
        type = 'PlannedParticipant'

class PlannedEventProtocol(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/protocol']] = '@mikro/protocol'
    typename: Literal['Protocol'] = Field(alias='__typename', default='Protocol', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class PlannedEventSetup(_DeferredModel):
    typename: Literal['Setup'] = Field(alias='__typename', default='Setup', exclude=True)
    id: ID
    name: str
    'What the facility calls it'
    model_config = ConfigDict(frozen=True)

class PlannedEventAssignee(_DeferredModel):
    typename: Literal['User'] = Field(alias='__typename', default='User', exclude=True)
    id: ID
    sub: str
    model_config = ConfigDict(frozen=True)

class PlannedEventEvent(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/event']] = '@mikro/event'
    typename: Literal['Event'] = Field(alias='__typename', default='Event', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class PlannedEventAfterPlan(_DeferredModel):
    typename: Literal['PlannedEvent'] = Field(alias='__typename', default='PlannedEvent', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class PlannedEventAfterEvent(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/event']] = '@mikro/event'
    typename: Literal['Event'] = Field(alias='__typename', default='Event', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class PlannedEvent(MikroFetchable, _DeferredModel):
    """An event still to happen, on the lab calendar. Recording an event with `plan` does it"""
    typename: Literal['PlannedEvent'] = Field(alias='__typename', default='PlannedEvent', exclude=True)
    id: ID
    category: EventCategory
    status: PlanStatus
    name: str | None = Field(default=None)
    start: datetime
    end: datetime | None = Field(default=None)
    parameters: Any
    'Values its event will start from'
    note: str | None = Field(default=None)
    reason: str | None = Field(default=None)
    'Why it was skipped or cancelled'
    series: ID | None = Field(default=None)
    'Shared by the plans of one repeat'
    offset_days: float | None = Field(default=None, alias='offsetDays')
    'Days after what it follows it starts'
    overdue: bool
    'Still to do, and its time is past'
    protocol: PlannedEventProtocol | None = Field(default=None)
    setup: PlannedEventSetup | None = Field(default=None)
    'The machine it is booked on'
    assignee: PlannedEventAssignee | None = Field(default=None)
    'Who will do it'
    event: PlannedEventEvent | None = Field(default=None)
    'The event that did it'
    after_plan: PlannedEventAfterPlan | None = Field(default=None, alias='afterPlan')
    'The plan it follows: it starts `offsetDays` after that one (its event, once done); null for a user blind to its protocol'
    after_event: PlannedEventAfterEvent | None = Field(default=None, alias='afterEvent')
    'The event it follows: it starts `offsetDays` after'
    participants: tuple[PlannedParticipant, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_PlannedParticipant, _fragment_PlannedEvent))
        name = 'PlannedEvent'
        type = 'PlannedEvent'
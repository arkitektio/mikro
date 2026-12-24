from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_PlannedEvent, _fragment_PlannedParticipant
from .enums import EventCategory, PlanStatus
from .offset_pagination_input import OffsetPaginationInput
from .planned_event import PlannedEvent

class PlannedEventFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    id: ID | None = None
    series: str | None = None
    and_: 'PlannedEventFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'PlannedEventFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'PlannedEventFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    from_: datetime | None = Field(default=None, description='Only plans still running at or after this time')
    to: datetime | None = Field(default=None, description='Only plans starting before this time')
    status: tuple[PlanStatus, ...] | None = Field(default=None, description='Only plans in these states')
    category: tuple[EventCategory, ...] | None = Field(default=None, description='Only plans of these categories')
    assignees: tuple[ID, ...] | None = Field(default=None, description='Only plans assigned to these users')
    setups: tuple[ID, ...] | None = Field(default=None, description='Only plans booked on these setups')
    projects: tuple[ID, ...] | None = Field(default=None, description='Only plans of these projects')
    protocols: tuple[ID, ...] | None = Field(default=None, description='Only plans following these protocols')
    needs_setup: bool | None = Field(validation_alias=AliasChoices('needs_setup', 'needsSetup'), serialization_alias='needsSetup', default=None, description='true: only plans still to book a setup for (open, its protocol runs on a setup, none booked); false: the others')
    entities: tuple[ID, ...] | None = Field(default=None, description='Only plans involving one of these entities')
    overdue: bool | None = Field(default=None, description='true: only plans still to do whose time is past; false: the others')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, id: 'IDCoercible | None'=None, series: 'str | None'=None, and_: 'PlannedEventFilter | None'=None, or_: 'PlannedEventFilter | None'=None, not_: 'PlannedEventFilter | None'=None, distinct: 'bool | None'=None, from_: 'datetime | None'=None, to: 'datetime | None'=None, status: 'Iterable[PlanStatus] | None'=None, category: 'Iterable[EventCategory] | None'=None, assignees: 'Iterable[IDCoercible] | None'=None, setups: 'Iterable[IDCoercible] | None'=None, projects: 'Iterable[IDCoercible] | None'=None, protocols: 'Iterable[IDCoercible] | None'=None, needs_setup: 'bool | None'=None, entities: 'Iterable[IDCoercible] | None'=None, overdue: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ListPlannedEventsQuery(BaseModel):
    """ The lab calendar, soonest first."""
    planned_events: tuple[PlannedEvent, ...] = Field(alias='plannedEvents')
    'The lab calendar: plans, soonest first unless ordered otherwise'

    class Arguments(BaseModel):
        filters: PlannedEventFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_PlannedParticipant, _fragment_PlannedEvent, 'query ListPlannedEvents($filters: PlannedEventFilter, $pagination: OffsetPaginationInput) {\n  plannedEvents(filters: $filters, pagination: $pagination) {\n    ...PlannedEvent\n    __typename\n  }\n}'))
PlannedEventFilter.model_rebuild()
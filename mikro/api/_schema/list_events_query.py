from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .descriptor_constraint_input import DescriptorConstraintInput
from .documents import _fragment_Event, _fragment_InstanceMention, _fragment_Participant
from .enums import EventCategory
from .event import Event
from .offset_pagination_input import OffsetPaginationInput

class EventFilter(_DeferredModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    id: ID | None = None
    and_: 'EventFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'EventFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'EventFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    category: tuple[EventCategory, ...] | None = Field(default=None, description='Only events of these categories')
    setups: tuple[ID, ...] | None = Field(default=None, description='Only events on one of these setups (their ids)')
    setup_category: str | None = Field(validation_alias=AliasChoices('setup_category', 'setupCategory'), serialization_alias='setupCategory', default=None, description="Only events on a setup of this category: 'vibratome', 'confocal'")
    search: str | None = Field(default=None, description="Search its name and its protocol's (case-insensitive substring)")
    after: datetime | None = Field(default=None, description='Only events that started at or after this')
    before: datetime | None = Field(default=None, description='Only events that started at or before this')
    kind: ID | None = Field(default=None, description="Only events an entity of this kind took part in, known or not, in any role (a kind's recent uses: with `ordering: [{start: DESC}]`)")
    protocol: ID | None = Field(default=None, description='Only events of this protocol, whichever version they followed')
    protocol_version: ID | None = Field(validation_alias=AliasChoices('protocol_version', 'protocolVersion'), serialization_alias='protocolVersion', default=None, description='Only events that followed this version (a `ProtocolVersion` id)')
    entity: ID | None = Field(default=None, description='Only events this entity took part in, and measurements of it or anything it is made of')
    project: ID | None = Field(default=None, description="Only events of a project's entities, their parts, and what its members are part of; and measurements of its entities and their parts")

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, and_: 'EventFilter | None'=None, or_: 'EventFilter | None'=None, not_: 'EventFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, category: 'Iterable[EventCategory] | None'=None, setups: 'Iterable[IDCoercible] | None'=None, setup_category: 'str | None'=None, search: 'str | None'=None, after: 'datetime | None'=None, before: 'datetime | None'=None, kind: 'IDCoercible | None'=None, protocol: 'IDCoercible | None'=None, protocol_version: 'IDCoercible | None'=None, entity: 'IDCoercible | None'=None, project: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ListEventsQuery(_DeferredModel):
    """No documentation found for this operation."""
    events: tuple[Event, ...]
    'List events: procedures done, measurements taken, and what happened on its own'

    class Arguments(_DeferredModel):
        filters: EventFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_InstanceMention, _fragment_Participant, _fragment_Event, 'query ListEvents($filters: EventFilter, $pagination: OffsetPaginationInput) {\n  events(filters: $filters, pagination: $pagination) {\n    ...Event\n    __typename\n  }\n}'))
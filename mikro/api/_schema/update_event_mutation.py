from collections.abc import Iterable
from datetime import datetime
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Any
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Event, _fragment_InstanceMention, _fragment_Participant
from .event import Event
from .participant_input import ParticipantInput

class UpdateEventInput(_DeferredModel):
    """Edit an event: what it leaves out stays, null clears; `participants` replaces the list; a measurement's data stays filed under it"""
    id: ID
    revision: int | None = Field(default=None, description='The revision you read: refused if someone edited it since')
    start: datetime | None = None
    end: datetime | None = None
    name: str | None = None
    protocol: ID | None = Field(default=None, description='(MEASUREMENT) another recipe, followed as it is today; null, none')
    parameters: Any | None = None
    participants: tuple[ParticipantInput, ...] | None = None
    note: str | None = None
    setup: ID | None = Field(default=None, description="The machine it happened on; null, none. A measurement's must be its data's")
    plan: ID | None = Field(default=None, description='The plan it did, linked afterwards: an uploaded measurement that was planned')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', revision: 'int | None'=None, start: 'datetime | None'=None, end: 'datetime | None'=None, name: 'str | None'=None, protocol: 'IDCoercible | None'=None, parameters: 'Any | None'=None, participants: 'Iterable[ParticipantInput] | None'=None, note: 'str | None'=None, setup: 'IDCoercible | None'=None, plan: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateEventMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_event: Event = Field(alias='updateEvent')
    'Edit an event in place; its history keeps what it was'

    class Arguments(_DeferredModel):
        input: UpdateEventInput

    class Meta:
        document = '\n\n'.join((_fragment_InstanceMention, _fragment_Participant, _fragment_Event, 'mutation UpdateEvent($input: UpdateEventInput!) {\n  updateEvent(input: $input) {\n    ...Event\n    __typename\n  }\n}'))
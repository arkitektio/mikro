from collections.abc import Iterable
from datetime import datetime
from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Any
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_Event, _fragment_InstanceMention, _fragment_Participant
from .enums import EventCategory
from .event import Event
from .mention_source_input import MentionSourceInput
from .participant_input import ParticipantInput

class MeasuredInput(_DeferredModel):
    """One piece of acquired data, and of what"""
    source: 'MentionSourceInput' = Field(description='The data: an anchor (a dataset, or a channel of it) or a scalar; acquired, never computed')
    entity: ID = Field(description='What it was taken of: a SPECIMEN')
    feature: Annotated[str | None, GraphQLDefault('general'), BeforeValidator(_not_null)] = Field(default=None, description='Which feature of it the data is about: `general` (the whole thing), `soma`')
    'Which feature of it the data is about: `general` (the whole thing), `soma`\nDefault: general'

    @_signature_only
    def __init__(self, *, source: 'MentionSourceInput', entity: 'IDCoercible', feature: 'str'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RecordEventInput(_DeferredModel):
    """One thing that happened: a procedure (`protocol`, `participants`), a measurement (`measured`), or an occurrence (`name`, `participants`)"""
    category: Annotated[EventCategory | None, GraphQLDefault('PROCEDURE'), BeforeValidator(_not_null)] = Field(default=None, description='PROCEDURE (default), MEASUREMENT or OCCURRENCE')
    'PROCEDURE (default), MEASUREMENT or OCCURRENCE\nDefault: PROCEDURE'
    protocol: ID | None = Field(default=None, description='The recipe it followed: required for a procedure, refused for an occurrence; `parameters` are checked against it')
    name: str | None = Field(default=None, description="What it was: Head CT, Death (required for an occurrence; else its protocol's name)")
    start: datetime | None = Field(default=None, description='When it began; left out, a measurement spans when its data was recorded, anything else is unknown')
    end: datetime | None = None
    parameters: Any | None = None
    participants: tuple[ParticipantInput, ...] | None = Field(default=None, description="Who took part (never in a measurement). An occurrence's participants name their own roles: OUT when new (a litter), else THROUGH; what it brought out is made from what went through it unless `madeFrom` says otherwise")
    measured: tuple[MeasuredInput, ...] | None = Field(default=None, description='(MEASUREMENT) The data it acquired, and of what')
    note: str | None = None
    plan: ID | None = Field(default=None, description='The plan it does: linked, set DONE, and the plans after it moved to its time')
    setup: ID | None = Field(default=None, description="The machine it happened on (a setup). Left out, a measurement takes the one its data's instrument is a revision of; another is refused")

    @_signature_only
    def __init__(self, *, category: 'EventCategory'=..., protocol: 'IDCoercible | None'=None, name: 'str | None'=None, start: 'datetime | None'=None, end: 'datetime | None'=None, parameters: 'Any | None'=None, participants: 'Iterable[ParticipantInput] | None'=None, measured: 'Iterable[MeasuredInput] | None'=None, note: 'str | None'=None, plan: 'IDCoercible | None'=None, setup: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RecordEventMutation(_DeferredModel):
    """No documentation found for this operation."""
    record_event: Event = Field(alias='recordEvent')
    'Record a procedure (its participants and the entities it brought out), a measurement (the data it acquired, and of what) or an occurrence'

    class Arguments(_DeferredModel):
        input: RecordEventInput

    class Meta:
        document = '\n\n'.join((_fragment_InstanceMention, _fragment_Participant, _fragment_Event, 'mutation RecordEvent($input: RecordEventInput!) {\n  recordEvent(input: $input) {\n    ...Event\n    __typename\n  }\n}'))
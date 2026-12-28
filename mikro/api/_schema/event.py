from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_Event, _fragment_InstanceMention, _fragment_Participant
from .enums import EventCategory, RoleDirection
from .instance_mention import InstanceMention

class ParticipantEntity(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class ParticipantKind(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    model_config = ConfigDict(frozen=True)

class ParticipantMadeFromEntity(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class ParticipantMadeFromKind(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    model_config = ConfigDict(frozen=True)

class ParticipantMadeFrom(_DeferredModel):
    typename: Literal['Participant'] = Field(alias='__typename', default='Participant', exclude=True)
    id: ID
    role: str
    entity: ParticipantMadeFromEntity | None = Field(default=None)
    'Null when no one knows which it was: its `kind` says what'
    kind: ParticipantMadeFromKind
    "What it was: its entity's kind, or an unknown one's"
    model_config = ConfigDict(frozen=True)

class Participant(MikroFetchable, _DeferredModel):
    """An entity in a role of an event"""
    typename: Literal['Participant'] = Field(alias='__typename', default='Participant', exclude=True)
    id: ID
    role: str
    direction: RoleDirection | None = Field(default=None)
    'How it took part: IN, THROUGH or OUT (made by the event)'
    parameters: Any
    "Its own parameter values (a reagent's volume); empty for a user blind to what was used"
    amount: float | None = Field(default=None)
    "(a QUANTIFIED kind) how much it used, in its kind's unit; null, not counted"
    entity: ParticipantEntity | None = Field(default=None)
    'Null when no one knows which it was: its `kind` says what'
    kind: ParticipantKind
    "What it was: its entity's kind, or an unknown one's"
    made_from: tuple[ParticipantMadeFrom, ...] = Field(alias='madeFrom')
    "(OUT, THROUGH) the participants of its event it was made from: a slice's brain, a pup's parents"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_Participant
        name = 'Participant'
        type = 'Participant'

class EventProtocol(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/protocol']] = '@mikro/protocol'
    typename: Literal['Protocol'] = Field(alias='__typename', default='Protocol', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class EventProtocolVersion(_DeferredModel):
    typename: Literal['ProtocolVersion'] = Field(alias='__typename', default='ProtocolVersion', exclude=True)
    id: ID
    "The history row's id"
    number: int
    '1 for the protocol as made, then one up per save'
    model_config = ConfigDict(frozen=True)

class EventSetup(_DeferredModel):
    typename: Literal['Setup'] = Field(alias='__typename', default='Setup', exclude=True)
    id: ID
    name: str
    'What the facility calls it'
    category: str | None = Field(default=None)
    "What kind of machine it is: 'vibratome', 'confocal'"
    model_config = ConfigDict(frozen=True)

class Event(MikroFetchable, _DeferredModel):
    """One thing that happened: a protocol done (PROCEDURE, with its participants), data acquired (MEASUREMENT, its `measured` data), or something no one did (OCCURRENCE: a birth, a death). Edited in place: `versions` and `participantChanges` keep what it was"""
    __identifier__: ClassVar[Literal['@mikro/event']] = '@mikro/event'
    typename: Literal['Event'] = Field(alias='__typename', default='Event', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    category: EventCategory
    name: str | None = Field(default=None)
    "What it was: Head CT, Death; null, its protocol's name"
    protocol: EventProtocol | None = Field(default=None)
    'The recipe it followed: a procedure always has one, an occurrence never'
    protocol_version: EventProtocolVersion | None = Field(default=None, alias='protocolVersion')
    'The version of its protocol it followed, pinned when it was recorded'
    start: datetime | None = Field(default=None)
    'When it began; null when no one knows'
    end: datetime | None = Field(default=None)
    note: str | None = Field(default=None)
    revision: int
    'One up per edit: send it with an edit, which is refused if it moved'
    parameters: Any
    'Its parameter values, keyed as the protocol declares them; empty for a user blind to what was used'
    setup: EventSetup | None = Field(default=None)
    'The machine it happened on: the vibratome, the confocal'
    participants: tuple[Participant, ...]
    'Who took part, in which role (never in a measurement); IN roles withheld from a user blind to what was used'
    measured: tuple[InstanceMention, ...]
    '(MEASUREMENT) The data it acquired, of what and where: its MEASURES mentions'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_InstanceMention, _fragment_Participant, _fragment_Event))
        name = 'Event'
        type = 'Event'
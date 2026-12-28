from kursiv import Descendants
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_Parameter, _fragment_Protocol
from .enums import KindCategory, RoleDirection
from .parameter import Parameter

class ProtocolSymbol(_DeferredModel):
    typename: Literal['KindSymbol'] = Field(alias='__typename', default='KindSymbol', exclude=True)
    hash: str
    '`sha256:` of what it draws: keep a drawing under it'
    source: str
    'The blok in BSX'
    model_config = ConfigDict(frozen=True)

class ProtocolRolesKinds(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    model_config = ConfigDict(frozen=True)

class ProtocolRoles(_DeferredModel):
    """A role a protocol's events fill"""
    typename: Literal['ProtocolRole'] = Field(alias='__typename', default='ProtocolRole', exclude=True)
    key: str
    direction: RoleDirection
    made_from: tuple[str, ...] = Field(alias='madeFrom')
    '(OUT, THROUGH) the roles it is made from, by key'
    allow_unknown: bool = Field(alias='allowUnknown')
    'Whether a participant may be only a kind, no one knowing which it was'
    kinds: tuple[ProtocolRolesKinds, ...]
    'The kinds it admits; with `categories` empty, any'
    categories: tuple[KindCategory, ...]
    min: int
    max: int | None = Field(default=None)
    parameters: tuple[Parameter, ...]
    'What each of its participants carries (a volume)'
    model_config = ConfigDict(frozen=True)

class ProtocolVersion(_DeferredModel):
    """A protocol as it read after one save: what an event that pinned it followed"""
    typename: Literal['ProtocolVersion'] = Field(alias='__typename', default='ProtocolVersion', exclude=True)
    id: ID
    "The history row's id"
    number: int
    '1 for the protocol as made, then one up per save'
    model_config = ConfigDict(frozen=True)

class Protocol(MikroFetchable, _DeferredModel):
    """A procedure: the roles its events fill, the parameters they carry, its written steps. Edited in place: every save is a version, and each event pins the version it followed"""
    __identifier__: ClassVar[Literal['@mikro/protocol']] = '@mikro/protocol'
    typename: Literal['Protocol'] = Field(alias='__typename', default='Protocol', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    symbol: ProtocolSymbol | None = Field(default=None)
    'What it is drawn as, as a kind is; null: drawn by its name'
    description: str | None = Field(default=None)
    document: Descendants | None = Field(default=None)
    'The written procedure: a rich-text document (Plate nodes); `description` holds its text'
    action: str | None = Field(default=None)
    roles: tuple[ProtocolRoles, ...]
    'The roles its events fill'
    parameters: tuple[Parameter, ...]
    'The parameters each event carries'
    version: ProtocolVersion
    'Its current version: what an event recorded now follows'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_Protocol))
        name = 'Protocol'
        type = 'Protocol'
from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_EventRule, _fragment_ProjectDesign
from .enums import AllocationStatus, BlindHide, KindCategory

class EventRuleWhere(_DeferredModel):
    """A parameter an event rule needs: this value, on the event or the participant"""
    typename: Literal['RuleCondition'] = Field(alias='__typename', default='RuleCondition', exclude=True)
    parameter: str
    equals: Any
    model_config = ConfigDict(frozen=True)

class EventRuleHas(_DeferredModel):
    """An attribute a rule's entities hold: this value"""
    typename: Literal['AttributeCondition'] = Field(alias='__typename', default='AttributeCondition', exclude=True)
    attribute: str
    equals: Any
    model_config = ConfigDict(frozen=True)

class EventRuleWithKind(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    model_config = ConfigDict(frozen=True)

class EventRule(MikroFetchable, _DeferredModel):
    """Whom a rule picks: who took part in a protocol's events (in a role, with a value, alongside a kind or an entity, in a time window), and who holds `has`"""
    typename: Literal['EventRule'] = Field(alias='__typename', default='EventRule', exclude=True)
    protocol: ID | None = Field(default=None)
    'Null: the rule picks by `has` alone'
    role: str | None = Field(default=None)
    where: tuple[EventRuleWhere, ...]
    has: tuple[EventRuleHas, ...]
    'Attributes its entities hold: genotype = KO'
    with_kind: EventRuleWithKind | None = Field(default=None, alias='withKind')
    "Another participant of that event is of this kind (a reagent's)"
    with_entity: ID | None = Field(default=None, alias='withEntity')
    'Another participant of that event is this entity (a lot)'
    after: datetime | None = Field(default=None)
    before: datetime | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_EventRule
        name = 'EventRule'
        type = 'EventRule'

class ProjectDesignLayoutKinds(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    model_config = ConfigDict(frozen=True)

class ProjectDesignLayoutMembers(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class ProjectDesignLayout(_DeferredModel):
    """A slot of a project's layout: which kinds go in, how many, and whom a rule brings in"""
    typename: Literal['ProjectSlot'] = Field(alias='__typename', default='ProjectSlot', exclude=True)
    key: str
    label: str | None = Field(default=None)
    kinds: tuple[ProjectDesignLayoutKinds, ...]
    'The kinds that go in; with `categories` empty, any'
    categories: tuple[KindCategory, ...]
    min: int
    max: int | None = Field(default=None)
    include: EventRule | None = Field(default=None)
    'Who joins by rule, without being added'
    members: tuple[ProjectDesignLayoutMembers, ...]
    'Its members: added, then joined by rule'
    included: tuple[ID, ...]
    'Which of them joined by rule'
    model_config = ConfigDict(frozen=True)

class ProjectDesignGroupsMembers(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class ProjectDesignGroups(_DeferredModel):
    """An experimental group: the subjects a recorded event sorted into it"""
    typename: Literal['ProjectGroup'] = Field(alias='__typename', default='ProjectGroup', exclude=True)
    key: str
    label: str | None = Field(default=None)
    slot: str | None = Field(default=None)
    'The slot whose members it sorts; the first if unset'
    rule: EventRule
    members: tuple[ProjectDesignGroupsMembers, ...]
    model_config = ConfigDict(frozen=True)

class ProjectDesignAllocationEntity(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class ProjectDesignAllocation(_DeferredModel):
    """One subject of the groups and the groups it fell in"""
    typename: Literal['GroupAllocation'] = Field(alias='__typename', default='GroupAllocation', exclude=True)
    entity: ProjectDesignAllocationEntity
    groups: tuple[str, ...]
    status: AllocationStatus
    model_config = ConfigDict(frozen=True)

class ProjectDesignBlindToProtocol(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/protocol']] = '@mikro/protocol'
    typename: Literal['Protocol'] = Field(alias='__typename', default='Protocol', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ProjectDesignBlindTo(_DeferredModel):
    """A protocol blinded users are kept from: USED hides its values and what was applied (and `roles`), ALL its events"""
    typename: Literal['BlindTo'] = Field(alias='__typename', default='BlindTo', exclude=True)
    protocol: ProjectDesignBlindToProtocol
    hide: BlindHide
    roles: tuple[str, ...]
    model_config = ConfigDict(frozen=True)

class ProjectDesignBlindAttributesKind(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ProjectDesignBlindAttributes(_DeferredModel):
    """Attributes of a kind blinded users are kept from, on the project's members and their parts"""
    typename: Literal['BlindAttributes'] = Field(alias='__typename', default='BlindAttributes', exclude=True)
    kind: ProjectDesignBlindAttributesKind
    attributes: tuple[str, ...]
    model_config = ConfigDict(frozen=True)

class ProjectDesign(MikroFetchable, _DeferredModel):
    """One piece of work, such as a study: the entities added to it, and everything they are made of"""
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    id: ID
    name: str
    blinded: bool
    'Whether you are blind to it: you see its members by code, and not its groups'
    owned: bool
    'Whether you own it: only its owner blinds and unblinds'
    code_names: bool = Field(alias='codeNames')
    'Whether its blinded users see its members by code'
    layout: tuple[ProjectDesignLayout, ...]
    'Its layout: the slots that decide what may be in it, with their members'
    groups: tuple[ProjectDesignGroups, ...]
    'Its experimental groups, decided by recorded events; empty for a user blind to it'
    allocation: tuple[ProjectDesignAllocation, ...]
    'Every subject of the groups: ASSIGNED to one, UNASSIGNED, or in CONFLICT between several; empty for a user blind to it'
    blind_to: tuple[ProjectDesignBlindTo, ...] = Field(alias='blindTo')
    'What its blinded users are kept from'
    blind_attributes: tuple[ProjectDesignBlindAttributes, ...] = Field(alias='blindAttributes')
    'The attributes its blinded users are kept from'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_EventRule, _fragment_ProjectDesign))
        name = 'ProjectDesign'
        type = 'Project'
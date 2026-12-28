from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Any
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .enums import BlindHide, KindCategory

class AttributeConditionInput(_DeferredModel):
    """An attribute the picked entities hold: this value"""
    attribute: str
    equals: Any
    model_config = ConfigDict(frozen=True, extra='forbid')

class BlindAttributesInput(_DeferredModel):
    """Attributes of a kind blinded users are kept from, on the members and their parts"""
    kind: ID = Field(description='The kind (its id)')
    attributes: tuple[str, ...]

    @_signature_only
    def __init__(self, *, kind: 'IDCoercible', attributes: 'Iterable[str]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BlindToInput(_DeferredModel):
    """A protocol blinded users are kept from: USED hides its values and what was applied (and `roles`), ALL its events"""
    protocol: ID
    hide: Annotated[BlindHide | None, GraphQLDefault('USED'), BeforeValidator(_not_null)] = None
    'Default: USED'
    roles: tuple[str, ...] | None = Field(default=None, description='Roles withheld besides the IN ones (USED)')

    @_signature_only
    def __init__(self, *, protocol: 'IDCoercible', hide: 'BlindHide'=..., roles: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DesignProjectInput(_DeferredModel):
    """A project's design: unset fields keep what it has; `id` unset makes a new project"""
    id: ID | None = None
    name: str | None = None
    description: str | None = None
    layout: tuple['ProjectSlotInput', ...] | None = None
    groups: tuple['ProjectGroupInput', ...] | None = None
    blind_to: tuple[BlindToInput, ...] | None = Field(validation_alias=AliasChoices('blind_to', 'blindTo'), serialization_alias='blindTo', default=None, description='What blinded users are kept from')
    blind_attributes: tuple[BlindAttributesInput, ...] | None = Field(validation_alias=AliasChoices('blind_attributes', 'blindAttributes'), serialization_alias='blindAttributes', default=None, description='Attributes blinded users are kept from')
    code_names: bool | None = Field(validation_alias=AliasChoices('code_names', 'codeNames'), serialization_alias='codeNames', default=None, description='Whether blinded users see members by code')
    entities: tuple[ID, ...] | None = Field(default=None, description='Members to add; each must fit a slot with room')
    blind: tuple[ID, ...] | None = Field(default=None, description='Lok subs of users to keep blind to its groups')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible | None'=None, name: 'str | None'=None, description: 'str | None'=None, layout: 'Iterable[ProjectSlotInput] | None'=None, groups: 'Iterable[ProjectGroupInput] | None'=None, blind_to: 'Iterable[BlindToInput] | None'=None, blind_attributes: 'Iterable[BlindAttributesInput] | None'=None, code_names: 'bool | None'=None, entities: 'Iterable[IDCoercible] | None'=None, blind: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EventRuleInput(_DeferredModel):
    """Whom: who took part in a protocol's events (in a role, with values, alongside a kind or an entity, in a time window), and who holds `has`; a protocol, `has`, or both"""
    protocol: ID | None = None
    role: str | None = None
    where: tuple['RuleConditionInput', ...] | None = None
    has: tuple[AttributeConditionInput, ...] | None = Field(default=None, description='Attributes they hold: genotype = KO')
    with_kind: ID | None = Field(validation_alias=AliasChoices('with_kind', 'withKind'), serialization_alias='withKind', default=None, description="Another participant is of this kind (its id): a reagent's")
    with_entity: ID | None = Field(validation_alias=AliasChoices('with_entity', 'withEntity'), serialization_alias='withEntity', default=None, description='Another participant is this entity (a lot)')
    after: datetime | None = None
    before: datetime | None = None

    @_signature_only
    def __init__(self, *, protocol: 'IDCoercible | None'=None, role: 'str | None'=None, where: 'Iterable[RuleConditionInput] | None'=None, has: 'Iterable[AttributeConditionInput] | None'=None, with_kind: 'IDCoercible | None'=None, with_entity: 'IDCoercible | None'=None, after: 'datetime | None'=None, before: 'datetime | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ProjectGroupInput(_DeferredModel):
    """A group: the subjects a recorded event sorts into it"""
    key: str
    label: str | None = None
    slot: str | None = Field(default=None, description='The slot whose members it sorts; the first if unset')
    rule: EventRuleInput
    model_config = ConfigDict(frozen=True, extra='forbid')

class ProjectSlotInput(_DeferredModel):
    """A slot: which kinds go in and how many; `include` brings in whom a rule picks"""
    key: str
    label: str | None = None
    kinds: tuple[ID, ...] | None = Field(default=None, description='The kinds (their ids) that go in; with `categories` empty, any')
    categories: tuple[KindCategory, ...] | None = None
    min: Annotated[int | None, GraphQLDefault('0'), BeforeValidator(_not_null)] = None
    'Default: 0'
    max: int | None = None
    include: EventRuleInput | None = None

    @_signature_only
    def __init__(self, *, key: 'str', label: 'str | None'=None, kinds: 'Iterable[IDCoercible] | None'=None, categories: 'Iterable[KindCategory] | None'=None, min: 'int'=..., max: 'int | None'=None, include: 'EventRuleInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RuleConditionInput(_DeferredModel):
    """A value an event rule needs, on the event or on the participant"""
    parameter: str
    equals: Any
    model_config = ConfigDict(frozen=True, extra='forbid')
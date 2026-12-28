from collections.abc import Iterable
from datetime import date, datetime
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Any
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .descriptor_constraint_input import DescriptorConstraintInput
from .encoded_input import EncodedInput
from .enums import KindCategory
from .str_filter_lookup import StrFilterLookup

class AdmittedByInput(_DeferredModel):
    """What a protocol role admits: entities of these kinds, of kinds in these categories, or of kinds carrying these tags. None given, anything"""
    kinds: tuple[ID, ...] | None = None
    categories: tuple[KindCategory, ...] | None = None
    tags: tuple[str, ...] | None = None

    @_signature_only
    def __init__(self, *, kinds: 'Iterable[IDCoercible] | None'=None, categories: 'Iterable[KindCategory] | None'=None, tags: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EntityFilter(_DeferredModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    reference: 'StrFilterLookup | None' = None
    and_: 'EntityFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'EntityFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'EntityFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    identity: 'IdentitySearchInput | None' = Field(default=None, description='Only people by who they are (a custodian, where identities are stored; logged)')
    admitted_by: AdmittedByInput | None = Field(validation_alias=AliasChoices('admitted_by', 'admittedBy'), serialization_alias='admittedBy', default=None, description='Only entities a role admitting this can take: what recording an event offers for it')
    stored_in: 'StoredInInput | None' = Field(validation_alias=AliasChoices('stored_in', 'storedIn'), serialization_alias='storedIn', default=None, description='Only entities in this storage now; with `deep`, also those in the storages below it')
    stored: bool | None = Field(default=None, description='True: only entities stored somewhere now. False: only those nobody has put away')
    measured: bool | None = Field(default=None, description='True: only entities measured, themselves or a part of them (a mouse whose slice was imaged). False: only those never measured')
    measured_after: datetime | None = Field(validation_alias=AliasChoices('measured_after', 'measuredAfter'), serialization_alias='measuredAfter', default=None, description='Only entities measured (themselves or a part) by a measurement that started at or after this; with `measuredBefore`, inside both')
    measured_before: datetime | None = Field(validation_alias=AliasChoices('measured_before', 'measuredBefore'), serialization_alias='measuredBefore', default=None, description='Only entities measured (themselves or a part) by a measurement that started at or before this')
    used: bool | None = Field(default=None, description='True: only entities that took part in an event (any role; a lot applied, a mouse perfused). False: only those that never did')
    used_after: datetime | None = Field(validation_alias=AliasChoices('used_after', 'usedAfter'), serialization_alias='usedAfter', default=None, description='Only entities that took part in an event started at or after this (active lots: the last 90 days); with `usedBefore`, inside both')
    used_before: datetime | None = Field(validation_alias=AliasChoices('used_before', 'usedBefore'), serialization_alias='usedBefore', default=None, description='Only entities that took part in an event started at or before this')
    in_group: 'InGroupInput | None' = Field(validation_alias=AliasChoices('in_group', 'inGroup'), serialization_alias='inGroup', default=None, description="Only the subjects a project's group sorted in")
    has: tuple['HasAttributeInput', ...] | None = Field(default=None, description='Only entities holding each of these attribute values')
    expires_before: date | None = Field(validation_alias=AliasChoices('expires_before', 'expiresBefore'), serialization_alias='expiresBefore', default=None, description='Only entities expiring on or before this date (their kind EXPIRES, on one day or each its own): the lots to use up or reorder')
    bears: ID | None = Field(default=None, description='Only entities bearing this kind (its id), as their kind does or each its own: the mice with a YFP reporter')
    carries: ID | None = Field(default=None, description='Only entities carrying this kind (its id): of it, or bearing it through any chain of BEARS, as their kind does or each its own -- the lots that put Alexa 488 on a slice. A column you are blind to counts for nothing')
    encodes: EncodedInput | None = Field(default=None, description='Only entities that are, or bear, DNA or RNA encoding this, as their kind does or each its own: the mice with a Cre under CamKII. What it needs is not looked at. A column you are blind to counts for nothing')
    kind: ID | None = Field(default=None, description='Only entities of this kind (its id)')
    kinds: tuple[ID, ...] | None = Field(default=None, description='Only entities of one of these kinds (their ids); empty, any')
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None, description='Only entities of this kind (its key)')
    within_kinds: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('within_kinds', 'withinKinds'), serialization_alias='withinKinds', default=None, description="Only entities of one of these kinds (their ids), or part of one that is, transitively: a cell of a brain slice counts as the slice's, the slice as its mouse's. Empty, any")
    within_entities: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('within_entities', 'withinEntities'), serialization_alias='withinEntities', default=None, description='Only these entities (their ids) or their parts, transitively: a mouse and its slices and their cells. Empty, any')
    category: tuple[KindCategory, ...] | None = Field(default=None, description='Only entities whose kind is of these categories')
    descended_from: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('descended_from', 'descendedFrom'), serialization_alias='descendedFrom', default=None, description="Only what was made from these entities (their ids), event after event: the slices of a mouse's brain, the slides they went onto, a pair's grandchildren. Not the entities themselves")
    ancestors_of: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('ancestors_of', 'ancestorsOf'), serialization_alias='ancestorsOf', default=None, description="Only what these entities (their ids) were made from, event after event: a slide's sections, their brains, the mice. Not the entities themselves")
    part_of: 'PartOfInput | None' = Field(validation_alias=AliasChoices('part_of', 'partOf'), serialization_alias='partOf', default=None, description='Only the parts of this entity, transitively (not the entity itself)')
    in_sample: bool | None = Field(validation_alias=AliasChoices('in_sample', 'inSample'), serialization_alias='inSample', default=None, description='True: only entities part of a SPECIMEN, at any depth; false: only those part of none (with `category: [STRUCTURE]`, the structures nobody said a sample of)')
    project: 'InProjectInput | None' = Field(default=None, description='Only the entities of a project')
    underwent: 'UnderwentInput | None' = Field(default=None, description='Only entities that underwent a protocol')
    measured_in: ID | None = Field(validation_alias=AliasChoices('measured_in', 'measuredIn'), serialization_alias='measuredIn', default=None, description='Only entities measured by data of this array dataset (any of its anchors)')
    marked_in: ID | None = Field(validation_alias=AliasChoices('marked_in', 'markedIn'), serialization_alias='markedIn', default=None, description='Only entities marked by a shape of this annotation collection')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, reference: 'StrFilterLookup | None'=None, and_: 'EntityFilter | None'=None, or_: 'EntityFilter | None'=None, not_: 'EntityFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, search: 'str | None'=None, identity: 'IdentitySearchInput | None'=None, admitted_by: 'AdmittedByInput | None'=None, stored_in: 'StoredInInput | None'=None, stored: 'bool | None'=None, measured: 'bool | None'=None, measured_after: 'datetime | None'=None, measured_before: 'datetime | None'=None, used: 'bool | None'=None, used_after: 'datetime | None'=None, used_before: 'datetime | None'=None, in_group: 'InGroupInput | None'=None, has: 'Iterable[HasAttributeInput] | None'=None, expires_before: 'date | None'=None, bears: 'IDCoercible | None'=None, carries: 'IDCoercible | None'=None, encodes: 'EncodedInput | None'=None, kind: 'IDCoercible | None'=None, kinds: 'Iterable[IDCoercible] | None'=None, kind_key: 'str | None'=None, within_kinds: 'Iterable[IDCoercible] | None'=None, within_entities: 'Iterable[IDCoercible] | None'=None, category: 'Iterable[KindCategory] | None'=None, descended_from: 'Iterable[IDCoercible] | None'=None, ancestors_of: 'Iterable[IDCoercible] | None'=None, part_of: 'PartOfInput | None'=None, in_sample: 'bool | None'=None, project: 'InProjectInput | None'=None, underwent: 'UnderwentInput | None'=None, measured_in: 'IDCoercible | None'=None, marked_in: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class HasAttributeInput(_DeferredModel):
    """Entities holding this attribute value"""
    attribute: str
    equals: Any
    model_config = ConfigDict(frozen=True, extra='forbid')

class IdentitySearchInput(_DeferredModel):
    """Find people by who they are: a custodian's search, logged"""
    name: str | None = Field(default=None, description='Every word must be a whole word of the stored name')
    identifier: 'PersonIdentifierInput | None' = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class InGroupInput(_DeferredModel):
    """The subjects one group of a project sorted in"""
    project: ID
    group: str

    @_signature_only
    def __init__(self, *, project: 'IDCoercible', group: 'str') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class InProjectInput(_DeferredModel):
    """The entities of a project"""
    project: ID
    inherited: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = Field(default=None, description="Count what its members are made of: a mouse's slices and cells")
    "Count what its members are made of: a mouse's slices and cells\nDefault: True"

    @_signature_only
    def __init__(self, *, project: 'IDCoercible', inherited: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PartOfInput(_DeferredModel):
    """An entity and how deep below it"""
    entity: ID
    depth: Annotated[int | None, GraphQLDefault('16'), BeforeValidator(_not_null)] = None
    'Default: 16'

    @_signature_only
    def __init__(self, *, entity: 'IDCoercible', depth: 'int'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PersonIdentifierInput(_DeferredModel):
    """A number naming a person in a register"""
    issuer: str
    value: str
    model_config = ConfigDict(frozen=True, extra='forbid')

class StoredInInput(_DeferredModel):
    """A storage, and whether what is in the storages below it counts"""
    storage: ID
    deep: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(default=None, description='Through its racks and boxes: everything in Freezer −80 #2')
    'Through its racks and boxes: everything in Freezer −80 #2\nDefault: False'
    inherited: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = Field(default=None, description='Where it is, is where the nearest of it and what it is part of that is placed is: a cell is where its slide is')
    'Where it is, is where the nearest of it and what it is part of that is placed is: a cell is where its slide is\nDefault: True'

    @_signature_only
    def __init__(self, *, storage: 'IDCoercible', deep: 'bool'=..., inherited: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UnderwentInput(_DeferredModel):
    """Entities that underwent a protocol (any version of it)"""
    protocol: ID | None = Field(default=None, description='The protocol, any version; omitted, any event')
    role: str | None = None
    after: datetime | None = Field(default=None, description='Only events that started at or after this')
    before: datetime | None = Field(default=None, description='Only events that started before this (strictly)')
    applied: EntityFilter | None = Field(default=None, description='Only events that took in (an IN role) an entity matching this: a lot of a kind carrying Alexa 488')
    inherited: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = Field(default=None, description='Count what an entity is part of: a cell was injected because its mouse was')
    'Count what an entity is part of: a cell was injected because its mouse was\nDefault: True'

    @_signature_only
    def __init__(self, *, protocol: 'IDCoercible | None'=None, role: 'str | None'=None, after: 'datetime | None'=None, before: 'datetime | None'=None, applied: 'EntityFilter | None'=None, inherited: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
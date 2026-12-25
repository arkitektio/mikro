from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .descriptor_constraint_input import DescriptorConstraintInput
from .encoded_input import EncodedInput
from .entity_filter import EntityFilter
from .enums import KindCategory
from .kind_identifier_input import KindIdentifierInput
from .str_filter_lookup import StrFilterLookup

class EntityKindFilter(_DeferredModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    pinned: bool | None = Field(default=None, description='Filter by whether the current user has pinned the item')
    id: ID | None = None
    key: 'StrFilterLookup | None' = None
    and_: 'EntityKindFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'EntityKindFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'EntityKindFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    having: EntityFilter | None = Field(default=None, description='Only kinds with at least one entity this entity filter admits: kinds measured last month are `{measuredAfter: ...}`')
    measured: bool | None = Field(default=None, description='true: only kinds with an entity measured, itself or through a part; false: only kinds never measured. A window is `having: {measuredAfter, measuredBefore}`')
    search: str | None = Field(default=None, description='Search key and label (case-insensitive substring)')
    category: tuple[KindCategory, ...] | None = Field(default=None, description='Only kinds of these categories')
    carries: ID | None = Field(default=None, description='Only kinds carrying this kind (its id): it, or bearing it through any chain of BEARS -- every conjugate with Alexa 488 on it')
    encodes: EncodedInput | None = Field(default=None, description='Only kinds that are, or bear, DNA or RNA encoding this: every Cre line, all that CamKII drives')
    tags: tuple[str, ...] | None = Field(default=None, description='Only kinds carrying one of these tags')
    fluorophore: bool | None = Field(default=None, description='Only kinds that fluoresce (or, false, that do not): what a channel can detect')
    stain: bool | None = Field(default=None, description='Only kinds that stain (or, false, that do not): what transmitted light shows')
    orderable: bool | None = Field(default=None, description="Only kinds that can be ordered (or, false, that cannot): what has a vendor's offer")
    identifier: 'KindIdentifierInput | None' = Field(default=None, description='Only kinds naming this database entry (PubChem CID, UniProt accession, ...)')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, pinned: 'bool | None'=None, id: 'IDCoercible | None'=None, key: 'StrFilterLookup | None'=None, and_: 'EntityKindFilter | None'=None, or_: 'EntityKindFilter | None'=None, not_: 'EntityKindFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, having: 'EntityFilter | None'=None, measured: 'bool | None'=None, search: 'str | None'=None, category: 'Iterable[KindCategory] | None'=None, carries: 'IDCoercible | None'=None, encodes: 'EncodedInput | None'=None, tags: 'Iterable[str] | None'=None, fluorophore: 'bool | None'=None, stain: 'bool | None'=None, orderable: 'bool | None'=None, identifier: 'KindIdentifierInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
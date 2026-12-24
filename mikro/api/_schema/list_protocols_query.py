from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .descriptor_constraint_input import DescriptorConstraintInput
from .documents import _fragment_Parameter, _fragment_Protocol
from .enums import KindCategory
from .offset_pagination_input import OffsetPaginationInput
from .protocol import Protocol
from .str_filter_lookup import StrFilterLookup

class ProtocolFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'ProtocolFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'ProtocolFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'ProtocolFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    uses: KindCategory | None = Field(default=None, description='Only protocols with a role admitting kinds of this category (REAGENT: those using reagents)')
    kind: ID | None = Field(default=None, description='Only protocols whose current version has a role naming this kind ("Used in" on a kind\'s page); the implicit `applied` role names none')
    playable_by: ID | None = Field(validation_alias=AliasChoices('playable_by', 'playableBy'), serialization_alias='playableBy', default=None, description='Only protocols this entity can take part in: a declared role (IN or THROUGH) admits its kind; the implicit `applied` role counts for REAGENT kinds')
    runs_on: ID | None = Field(validation_alias=AliasChoices('runs_on', 'runsOn'), serialization_alias='runsOn', default=None, description='Only protocols this setup meets the setup need of: named in it, or of a category it names (case-insensitive), or any setup')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'ProtocolFilter | None'=None, or_: 'ProtocolFilter | None'=None, not_: 'ProtocolFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, search: 'str | None'=None, uses: 'KindCategory | None'=None, kind: 'IDCoercible | None'=None, playable_by: 'IDCoercible | None'=None, runs_on: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ListProtocolsQuery(BaseModel):
    """No documentation found for this operation."""
    protocols: tuple[Protocol, ...]
    'List protocols'

    class Arguments(BaseModel):
        filters: ProtocolFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_Protocol, 'query ListProtocols($filters: ProtocolFilter, $pagination: OffsetPaginationInput) {\n  protocols(filters: $filters, pagination: $pagination) {\n    ...Protocol\n    __typename\n  }\n}'))
ProtocolFilter.model_rebuild()
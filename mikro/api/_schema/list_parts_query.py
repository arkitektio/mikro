from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_Part
from .offset_pagination_input import OffsetPaginationInput
from .part import Part

class PartFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    and_: 'PartFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'PartFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'PartFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    search: str | None = Field(default=None, description='Search by key, label, model or serial number (case-insensitive substring)')
    kinds: tuple[str, ...] | None = Field(default=None, description='Only parts of these element kinds, e.g. OBJECTIVE')
    apps: tuple[str, ...] | None = Field(default=None, description='Only parts these apps key and describe')
    standing: bool | None = Field(default=None, description='True: only parts that stand for themselves; false: only those merged into another')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, and_: 'PartFilter | None'=None, or_: 'PartFilter | None'=None, not_: 'PartFilter | None'=None, distinct: 'bool | None'=None, search: 'str | None'=None, kinds: 'Iterable[str] | None'=None, apps: 'Iterable[str] | None'=None, standing: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ListPartsQuery(BaseModel):
    """No documentation found for this operation."""
    parts: tuple[Part, ...]
    'List parts (pieces of hardware by the key their converter gave them: lens types, detectors, lasers, stands)'

    class Arguments(BaseModel):
        filters: PartFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Part, 'query ListParts($filters: PartFilter, $pagination: OffsetPaginationInput) {\n  parts(filters: $filters, pagination: $pagination) {\n    ...Part\n    __typename\n  }\n}'))
PartFilter.model_rebuild()
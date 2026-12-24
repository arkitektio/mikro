from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_Setup
from .offset_pagination_input import OffsetPaginationInput
from .setup import Setup

class SetupFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    and_: 'SetupFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'SetupFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'SetupFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, and_: 'SetupFilter | None'=None, or_: 'SetupFilter | None'=None, not_: 'SetupFilter | None'=None, distinct: 'bool | None'=None, search: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ListSetupsQuery(BaseModel):
    """No documentation found for this operation."""
    setups: tuple[Setup, ...]
    'List setups (instruments grouped as revisions of one physical setup)'

    class Arguments(BaseModel):
        filters: SetupFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Setup, 'query ListSetups($filters: SetupFilter, $pagination: OffsetPaginationInput) {\n  setups(filters: $filters, pagination: $pagination) {\n    ...Setup\n    __typename\n  }\n}'))
SetupFilter.model_rebuild()
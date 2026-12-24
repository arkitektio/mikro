from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .descriptor_constraint_input import DescriptorConstraintInput
from .documents import _fragment_Project
from .offset_pagination_input import OffsetPaginationInput
from .project import Project
from .str_filter_lookup import StrFilterLookup

class ProjectFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    pinned: bool | None = Field(default=None, description='Filter by whether the current user has pinned the item')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'ProjectFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'ProjectFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'ProjectFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    archived: bool | None = Field(default=None, description='Archived projects (true) or active ones (false). Lists leave archived ones out unless asked')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    entity: ID | None = Field(default=None, description='Only projects holding this entity: as a member, or through what it is part of')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, pinned: 'bool | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'ProjectFilter | None'=None, or_: 'ProjectFilter | None'=None, not_: 'ProjectFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, archived: 'bool | None'=None, search: 'str | None'=None, entity: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ListProjectsQuery(BaseModel):
    """No documentation found for this operation."""
    projects: tuple[Project, ...]
    'List projects: pieces of work and the entities they cover. Archived ones only with the `archived` filter'

    class Arguments(BaseModel):
        filters: ProjectFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Project, 'query ListProjects($filters: ProjectFilter, $pagination: OffsetPaginationInput) {\n  projects(filters: $filters, pagination: $pagination) {\n    ...Project\n    __typename\n  }\n}'))
ProjectFilter.model_rebuild()
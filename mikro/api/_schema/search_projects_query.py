from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .descriptor_constraint_input import DescriptorConstraintInput

class SearchProjectsQueryOptions(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchProjectsQuery(_DeferredModel):
    """No documentation found for this operation."""
    options: tuple[SearchProjectsQueryOptions, ...]
    'List projects: pieces of work and the entities they cover. Archived ones only with the `archived` filter'

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)

    class Meta:
        document = 'query SearchProjects($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!]) {\n  options: projects(\n    filters: { search: $search, ids: $values, requires: $requires }\n    pagination: { limit: 10 }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
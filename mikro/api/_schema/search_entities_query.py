from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .descriptor_constraint_input import DescriptorConstraintInput

class SearchEntitiesQueryOptions(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    value: ID
    label: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class SearchEntitiesQuery(_DeferredModel):
    """No documentation found for this operation."""
    options: tuple[SearchEntitiesQueryOptions, ...]
    'List entities: the things data is about and protocols happen to'

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)

    class Meta:
        document = 'query SearchEntities($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!]) {\n  options: entities(\n    filters: { search: $search, ids: $values, requires: $requires }\n    pagination: { limit: 10 }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
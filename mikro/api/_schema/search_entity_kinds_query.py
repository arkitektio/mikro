from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .descriptor_constraint_input import DescriptorConstraintInput

class SearchEntityKindsQueryOptions(BaseModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchEntityKindsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchEntityKindsQueryOptions, ...]
    'List the kinds of things (Animal, Cell, MAP2)'

    class Arguments(BaseModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)

    class Meta:
        document = 'query SearchEntityKinds($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!]) {\n  options: entityKinds(\n    filters: { search: $search, ids: $values, requires: $requires }\n    pagination: { limit: 10 }\n  ) {\n    value: id\n    label: key\n    __typename\n  }\n}'
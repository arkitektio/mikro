from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .descriptor_constraint_input import DescriptorConstraintInput

class SearchProtocolsQueryOptions(BaseModel):
    __identifier__: ClassVar[Literal['@mikro/protocol']] = '@mikro/protocol'
    typename: Literal['Protocol'] = Field(alias='__typename', default='Protocol', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchProtocolsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchProtocolsQueryOptions, ...]
    'List protocols'

    class Arguments(BaseModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)

    class Meta:
        document = 'query SearchProtocols($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!]) {\n  options: protocols(\n    filters: { search: $search, ids: $values, requires: $requires }\n    pagination: { limit: 10 }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
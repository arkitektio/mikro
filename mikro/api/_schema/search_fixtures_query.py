from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel

class SearchFixturesQueryOptions(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/fixture']] = '@mikro/fixture'
    typename: Literal['Fixture'] = Field(alias='__typename', default='Fixture', exclude=True)
    value: ID
    label: str
    "What to call this model: its name, or its file's original name when it has none"
    model_config = ConfigDict(frozen=True)

class SearchFixturesQuery(_DeferredModel):
    """No documentation found for this operation."""
    options: tuple[SearchFixturesQueryOptions, ...]
    'List fixtures (binary glTF scenes of hardware around the sample, each in a unit-carrying coordinate system of its own)'

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchFixtures($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: fixtures(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label\n    __typename\n  }\n}'
from mikro.traits import ChartTrait
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault

class SearchChartsQueryOptions(ChartTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/chart']] = '@mikro/chart'
    typename: Literal['Chart'] = Field(alias='__typename', default='Chart', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchChartsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchChartsQueryOptions, ...]
    'List charts (compositions of data laid out along one metric axis)'

    class Arguments(BaseModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchCharts($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: charts(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
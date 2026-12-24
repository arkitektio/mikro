from mikro.traits import GridTrait
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault

class SearchGridsQueryOptions(GridTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/grid']] = '@mikro/grid'
    typename: Literal['Grid'] = Field(alias='__typename', default='Grid', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchGridsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchGridsQueryOptions, ...]
    "List grids (compositions laying out the members of one or two enumerating axes: a heatmap of genes against cells, a table's cells against channels)"

    class Arguments(BaseModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchGrids($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: grids(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
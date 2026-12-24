from mikro.traits import CoordinateSystemTrait
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault

class SearchCoordinateSystemsQueryOptions(CoordinateSystemTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchCoordinateSystemsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchCoordinateSystemsQueryOptions, ...]
    'List coordinate systems (the nodes of the RFC-5 coordinate graph)'

    class Arguments(BaseModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchCoordinateSystems($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: coordinateSystems(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
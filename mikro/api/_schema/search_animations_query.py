from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel

class SearchAnimationsQueryOptions(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/animation']] = '@mikro/animation'
    typename: Literal['Animation'] = Field(alias='__typename', default='Animation', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchAnimationsQuery(_DeferredModel):
    """No documentation found for this operation."""
    options: tuple[SearchAnimationsQueryOptions, ...]
    'List animations (named camera tours through a scene)'

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchAnimations($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: animations(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
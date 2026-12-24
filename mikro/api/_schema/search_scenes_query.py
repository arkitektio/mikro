from mikro.traits import SceneTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel

class SearchScenesQueryOptions(SceneTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/scene']] = '@mikro/scene'
    typename: Literal['Scene'] = Field(alias='__typename', default='Scene', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchScenesQuery(_DeferredModel):
    """No documentation found for this operation."""
    options: tuple[SearchScenesQueryOptions, ...]
    'List scenes (compositions of layers over array datasets)'

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchScenes($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: scenes(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
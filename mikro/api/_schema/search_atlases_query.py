from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel

class SearchAtlasesQueryOptions(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/atlas']] = '@mikro/atlas'
    typename: Literal['Atlas'] = Field(alias='__typename', default='Atlas', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchAtlasesQuery(_DeferredModel):
    """No documentation found for this operation."""
    options: tuple[SearchAtlasesQueryOptions, ...]
    'List atlases: shared frames with their volumes and structure tables'

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)

    class Meta:
        document = 'query SearchAtlases($search: String, $values: [ID!]) {\n  options: atlases(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: 10 }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
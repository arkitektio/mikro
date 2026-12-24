from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal

class SearchAtlasesQueryOptions(BaseModel):
    __identifier__: ClassVar[Literal['@mikro/atlas']] = '@mikro/atlas'
    typename: Literal['Atlas'] = Field(alias='__typename', default='Atlas', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchAtlasesQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchAtlasesQueryOptions, ...]
    'List atlases: shared frames with their volumes and structure tables'

    class Arguments(BaseModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)

    class Meta:
        document = 'query SearchAtlases($search: String, $values: [ID!]) {\n  options: atlases(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: 10 }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
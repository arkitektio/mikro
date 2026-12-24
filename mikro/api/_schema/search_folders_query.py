from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault

class SearchFoldersQueryOptions(BaseModel):
    __identifier__: ClassVar[Literal['@mikro/folder']] = '@mikro/folder'
    typename: Literal['Folder'] = Field(alias='__typename', default='Folder', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchFoldersQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchFoldersQueryOptions, ...]
    'List folders (collections of images, files and tables)'

    class Arguments(BaseModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchFolders($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: folders(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
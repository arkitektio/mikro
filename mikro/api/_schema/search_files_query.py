from mikro.traits import FileTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel
from .descriptor_constraint_input import DescriptorConstraintInput

class SearchFilesQueryOptions(FileTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/file']] = '@mikro/file'
    typename: Literal['File'] = Field(alias='__typename', default='File', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchFilesQuery(_DeferredModel):
    """ What a port's picker asks: `$requires` is the port's own constraints, handed on
 unchanged (an importer's `@mikro/extension IN [...]`)."""
    options: tuple[SearchFilesQueryOptions, ...]
    'List files (raw microscopy files such as .czi or .ome.tiff)'

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchFiles($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: files(\n    filters: { search: $search, ids: $values, requires: $requires }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
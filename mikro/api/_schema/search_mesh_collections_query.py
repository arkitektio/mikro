from mikro.traits import MeshCollectionTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel

class SearchMeshCollectionsQueryOptions(MeshCollectionTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/meshcollection']] = '@mikro/meshcollection'
    typename: Literal['MeshCollection'] = Field(alias='__typename', default='MeshCollection', exclude=True)
    value: ID
    label: str
    "What to call this collection: its name, or its store's key when it has none"
    model_config = ConfigDict(frozen=True)

class SearchMeshCollectionsQuery(_DeferredModel):
    """No documentation found for this operation."""
    options: tuple[SearchMeshCollectionsQueryOptions, ...]
    'List mesh collections (immutable Parquet-backed mesh sets, each in a coordinate system of its own)'

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchMeshCollections($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: meshCollections(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label\n    __typename\n  }\n}'
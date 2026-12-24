from mikro.traits import NetworkCollectionTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel

class SearchNetworkCollectionsQueryOptions(NetworkCollectionTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networkcollection']] = '@mikro/networkcollection'
    typename: Literal['NetworkCollection'] = Field(alias='__typename', default='NetworkCollection', exclude=True)
    value: ID
    label: str
    "What to call this collection: its name, or its store's key when it has none"
    model_config = ConfigDict(frozen=True)

class SearchNetworkCollectionsQuery(_DeferredModel):
    """No documentation found for this operation."""
    options: tuple[SearchNetworkCollectionsQueryOptions, ...]
    'List network collections (immutable Parquet-backed node/edge networks, each in a coordinate system of its own)'

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchNetworkCollections($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: networkCollections(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label\n    __typename\n  }\n}'
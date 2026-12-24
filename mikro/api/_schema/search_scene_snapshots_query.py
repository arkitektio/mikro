from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel

class SearchSceneSnapshotsQueryOptions(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/scenesnapshot']] = '@mikro/scenesnapshot'
    typename: Literal['SceneSnapshot'] = Field(alias='__typename', default='SceneSnapshot', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchSceneSnapshotsQuery(_DeferredModel):
    """No documentation found for this operation."""
    options: tuple[SearchSceneSnapshotsQueryOptions, ...]
    'List scene snapshots (pre-rendered pictures of a composition, for previewing it without compositing the layers)'

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchSceneSnapshots($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: sceneSnapshots(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
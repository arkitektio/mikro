from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel
from .descriptor_constraint_input import DescriptorConstraintInput

class SearchScalarDatasetsQueryOptions(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/scalardataset']] = '@mikro/scalardataset'
    typename: Literal['ScalarDataset'] = Field(alias='__typename', default='ScalarDataset', exclude=True)
    value: ID
    label: str
    'What was measured, namespaced by who measured it: `ais_suite/ais_length`, or `org/cluster_count` for what people enter'
    model_config = ConfigDict(frozen=True)

class SearchScalarDatasetsQuery(_DeferredModel):
    """ Searched by key, narrowed by what the port requires."""
    options: tuple[SearchScalarDatasetsQueryOptions, ...]
    'List scalar datasets: single values (a quantity or a code), each derived from what it was computed from'

    class Arguments(_DeferredModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchScalarDatasets($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: scalarDatasets(\n    filters: { key: { iContains: $search }, ids: $values, requires: $requires }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: key\n    __typename\n  }\n}'
from pydantic import AliasChoices, BeforeValidator, Field
from rath.scalars import ID
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null
from .column_option_filter import ColumnOptionFilter
from .documents import _fragment_ColumnOptionJoinStep, _fragment_FilterByOption
from .filter_by_option import FilterByOption
from .offset_pagination_input import OffsetPaginationInput

class NetworkFilterByOptionsQuery(_DeferredModel):
    """No documentation found for this operation."""
    network_filter_by_options: tuple[FilterByOption, ...] = Field(alias='networkFilterByOptions')
    'Everything a network layer over one collection can be filtered by -- **the same set `networkColorByOptions` returns**, under the name that reads right where a rule is being authored. A GRAPH option is the one whose rule is per node: `min`/`max` bounds over Strahler order, degree or a radius hide individual nodes and segments, where a COLUMN or SPARSE rule keeps or drops whole objects. Everything returned is something `createNetworkLayer(filterBys:)` accepts'

    class Arguments(_DeferredModel):
        network_collection: ID = Field(validation_alias=AliasChoices('network_collection', 'networkCollection'), serialization_alias='networkCollection')
        filters: ColumnOptionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)
        max_join_depth: Annotated[int | None, GraphQLDefault('1'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('max_join_depth', 'maxJoinDepth'), serialization_alias='maxJoinDepth', default=None)

    class Meta:
        document = '\n\n'.join((_fragment_ColumnOptionJoinStep, _fragment_FilterByOption, 'query NetworkFilterByOptions($networkCollection: ID!, $filters: ColumnOptionFilter, $pagination: OffsetPaginationInput, $maxJoinDepth: Int! = 1) {\n  networkFilterByOptions(\n    networkCollection: $networkCollection\n    filters: $filters\n    pagination: $pagination\n    maxJoinDepth: $maxJoinDepth\n  ) {\n    ...FilterByOption\n    __typename\n  }\n}'))
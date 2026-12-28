from pydantic import AliasChoices, BeforeValidator, Field
from rath.scalars import ID
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null
from .color_by_option import ColorByOption
from .column_option_filter import ColumnOptionFilter
from .documents import _fragment_ColorByOption, _fragment_ColumnOptionJoinStep
from .offset_pagination_input import OffsetPaginationInput

class NetworkColorByOptionsQuery(_DeferredModel):
    """ Rooted on a network collection -- what a network layer over it can be coloured by. The one
 options list with a third arm: `graphAttribute` names a per-node value the collection itself
 carries (strahler, degree, depth, component, a writer's own column, `radius` when the
 encoding stores one), present exactly when `table`, `column` and `sparseDataset` are null.
 Pass it back as `colorBys[].attribute` with `kind: GRAPH`. The COLUMN half is rooted at
 depth zero server-side: only tables keyed by this collection's *object* ids are offered."""
    network_color_by_options: tuple[ColorByOption, ...] = Field(alias='networkColorByOptions')
    "Everything a network layer over one collection can be coloured or filtered by. **The set this returns is exactly the set `createNetworkLayer(colorBys:)` and `filterBys` accept.** Two halves in one list: the GRAPH options first -- the per-node values the collection itself carries (Strahler order, degree, depth, component, a stored radius, a writer's own column), named by `graphAttribute` and always MEASURE -- then the COLUMN and SPARSE options from the shared reachability walk, rooted at depth zero so only tables keyed by this collection's **object** ids (via `createTableDataset(keyedBy: {kind: NETWORK_COLLECTION})`) are offered; the wider fact walk would offer the source image's mask-keyed tables, joins an object id cannot execute. Same arguments, same `joinPath` to pass back, same no-values rule as every other options query"

    class Arguments(_DeferredModel):
        network_collection: ID = Field(validation_alias=AliasChoices('network_collection', 'networkCollection'), serialization_alias='networkCollection')
        filters: ColumnOptionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)
        max_join_depth: Annotated[int | None, GraphQLDefault('1'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('max_join_depth', 'maxJoinDepth'), serialization_alias='maxJoinDepth', default=None)

    class Meta:
        document = '\n\n'.join((_fragment_ColumnOptionJoinStep, _fragment_ColorByOption, 'query NetworkColorByOptions($networkCollection: ID!, $filters: ColumnOptionFilter, $pagination: OffsetPaginationInput, $maxJoinDepth: Int! = 1) {\n  networkColorByOptions(\n    networkCollection: $networkCollection\n    filters: $filters\n    pagination: $pagination\n    maxJoinDepth: $maxJoinDepth\n  ) {\n    ...ColorByOption\n    __typename\n  }\n}'))
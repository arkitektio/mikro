from pydantic import AliasChoices, BeforeValidator, Field
from rath.scalars import ID
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null
from .column_option_filter import ColumnOptionFilter
from .documents import _fragment_ColumnOptionJoinStep, _fragment_FilterByOption
from .filter_by_option import FilterByOption
from .offset_pagination_input import OffsetPaginationInput

class FilterByOptionsQuery(_DeferredModel):
    """No documentation found for this operation."""
    filter_by_options: tuple[FilterByOption, ...] = Field(alias='filterByOptions')
    "Every column a mesh collection's objects can be filtered by -- **the same set `colorByOptions` returns**, under the name that reads right where a rule is being authored. One relation, one walk, two names: a colouring and a rule reach the same column through the same join and branch on the same measure-vs-categorical split, so two different sets would mean one of them was wrong. What differs is what a control *means*: MEASURE takes a `min`/`max` bound here and a colormap there. Same arguments, same `joinPath` to pass back, same invariant -- everything returned is something `createMeshLayer(filterBys:)` accepts"

    class Arguments(_DeferredModel):
        mesh_collection: ID = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection')
        filters: ColumnOptionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)
        max_join_depth: Annotated[int | None, GraphQLDefault('1'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('max_join_depth', 'maxJoinDepth'), serialization_alias='maxJoinDepth', default=None)

    class Meta:
        document = '\n\n'.join((_fragment_ColumnOptionJoinStep, _fragment_FilterByOption, 'query FilterByOptions($meshCollection: ID!, $filters: ColumnOptionFilter, $pagination: OffsetPaginationInput, $maxJoinDepth: Int! = 1) {\n  filterByOptions(\n    meshCollection: $meshCollection\n    filters: $filters\n    pagination: $pagination\n    maxJoinDepth: $maxJoinDepth\n  ) {\n    ...FilterByOption\n    __typename\n  }\n}'))
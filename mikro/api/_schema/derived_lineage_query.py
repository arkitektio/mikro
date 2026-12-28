from pydantic import BeforeValidator, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null
from .documents import _fragment_Lineage
from .lineage import Lineage
from .lineage_root_input import LineageRootInput
from .lineage_step_input import LineageStepInput

class DerivedLineageQuery(_DeferredModel):
    """ What was made from a root along a path of steps, in order; no steps: everything."""
    derived_lineage: Lineage = Field(alias='derivedLineage')
    "What was made from one container or file along a path: the graph `lineage` draws (`up: 0`), of only the nodes on a way down from it that meets `steps` in order -- each step's matches (`LineageNode.steps`) and every node between them -- with every edge among them. A step matches a node any number of hops below the previous step's (unless `direct`), so a file's conversion or a pyramid level in between needs no step of its own. No steps: everything made from it. `depth` bounds the whole way, `limit` the nodes drawn (nearest first; `truncated` says so). `judgedShapes` as on `lineage`; a step asking for JUDGED implies it"

    class Arguments(_DeferredModel):
        start: LineageRootInput
        steps: list[LineageStepInput] | None = Field(default=None)
        depth: Annotated[int | None, GraphQLDefault('8'), BeforeValidator(_not_null)] = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Lineage, 'query DerivedLineage($start: LineageRootInput!, $steps: [LineageStepInput!], $depth: Int! = 8) {\n  derivedLineage(start: $start, steps: $steps, depth: $depth) {\n    ...Lineage\n    __typename\n  }\n}'))
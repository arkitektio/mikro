from pydantic import BeforeValidator, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null
from .documents import _fragment_Lineage
from .lineage import Lineage
from .lineage_root_input import LineageRootInput

class GetLineageQuery(_DeferredModel):
    """ What a container or file was made from, `up` hops, and what was made from it, `down` hops."""
    lineage: Lineage
    "The directed lineage around one container or file: `up` hops of what it was made from and `down` hops of what was made from it, with the tasks that made each step and the files it was ingested from or exported to. One recursive walk per direction, so the cost follows the lineage and not the organization. A node whose hops were cut off -- by depth, by `fanout` per node or by `limit` overall -- says so in `hasMoreUp`/`hasMoreDown`; walk again rooted there to continue. Unlike `lineageGraph` it never turns sideways: a node's siblings appear once its parent is walked from. `judgedShapes` adds what a person drew on the data: one JUDGED_ON edge per collection holding shapes judged on one of its lenses"

    class Arguments(_DeferredModel):
        start: LineageRootInput
        up: Annotated[int | None, GraphQLDefault('1'), BeforeValidator(_not_null)] = Field(default=None)
        down: Annotated[int | None, GraphQLDefault('3'), BeforeValidator(_not_null)] = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Lineage, 'query GetLineage($start: LineageRootInput!, $up: Int! = 1, $down: Int! = 3) {\n  lineage(start: $start, up: $up, down: $down) {\n    ...Lineage\n    __typename\n  }\n}'))
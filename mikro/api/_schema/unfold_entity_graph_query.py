from pydantic import BeforeValidator, Field
from rath.scalars import ID
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null
from .documents import _fragment_EntityGraph, _fragment_EntityGraphEdge, _fragment_EntityGraphNode
from .entity_graph import EntityGraph
from .entity_graph_event_filter import EntityGraphEventFilter
from .entity_graph_partner_filter import EntityGraphPartnerFilter
from .enums import EntityGraphEdgeKind, EntityGraphLineage

class UnfoldEntityGraphQuery(_DeferredModel):
    """ Walk on from nodes a client shows; `exclude` what it already draws."""
    entity_graph_unfold: EntityGraph = Field(alias='entityGraphUnfold')
    'Walk on from nodes of an entity graph a client shows (`keys`), with their own filters: the nodes in `exclude` (what it already draws) are not sent again nor take a place in `fanout`, but edges to them are'

    class Arguments(_DeferredModel):
        keys: list[ID]
        exclude: list[ID] | None = Field(default=None)
        depth: Annotated[int | None, GraphQLDefault('1'), BeforeValidator(_not_null)] = Field(default=None)
        limit: Annotated[int | None, GraphQLDefault('300'), BeforeValidator(_not_null)] = Field(default=None)
        fanout: Annotated[int | None, GraphQLDefault('50'), BeforeValidator(_not_null)] = Field(default=None)
        include: list[EntityGraphEdgeKind] | None = Field(default=None)
        lineage: Annotated[EntityGraphLineage | None, GraphQLDefault('BOTH'), BeforeValidator(_not_null)] = Field(default=None)
        partners: EntityGraphPartnerFilter | None = Field(default=None)
        events: EntityGraphEventFilter | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_EntityGraphEdge, _fragment_EntityGraphNode, _fragment_EntityGraph, 'query UnfoldEntityGraph($keys: [ID!]!, $exclude: [ID!], $depth: Int! = 1, $limit: Int! = 300, $fanout: Int! = 50, $include: [EntityGraphEdgeKind!], $lineage: EntityGraphLineage! = BOTH, $partners: EntityGraphPartnerFilter, $events: EntityGraphEventFilter) {\n  entityGraphUnfold(\n    keys: $keys\n    exclude: $exclude\n    depth: $depth\n    limit: $limit\n    fanout: $fanout\n    include: $include\n    lineage: $lineage\n    partners: $partners\n    events: $events\n  ) {\n    ...EntityGraph\n    __typename\n  }\n}'))
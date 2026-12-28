from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_EntityGraph, _fragment_EntityGraphEdge, _fragment_EntityGraphNode
from .entity_graph import EntityGraph
from .entity_graph_event_filter import EntityGraphEventFilter
from .entity_graph_partner_filter import EntityGraphPartnerFilter
from .enums import EntityGraphEdgeKind, EntityGraphLineage, EntityGraphRootKind

class EntityGraphRootInput(_DeferredModel):
    """What an entity graph starts from"""
    kind: EntityGraphRootKind
    id: ID = Field(description='Its ID; a project starts from its members')

    @_signature_only
    def __init__(self, *, kind: 'EntityGraphRootKind', id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GetEntityGraphQuery(_DeferredModel):
    """ The entities, events and data around an entity, an event or a project's members, `depth` hops.
 `lineage` DOWN follows its lifetime on; `partners` / `events` narrow whom and through which events."""
    entity_graph: EntityGraph = Field(alias='entityGraph')
    "The entities, events and data around an entity, an event or a project's members, `depth` hops: what each is part of and its parts, its relations, the events it took part in, what it was made from and into, the data mentioning it. `lineage` walks only down (its lifetime on) or up; `partners` and `events` narrow whom and through which events; CONTINUES (in `include`) chains each entity's events in time. Data ends the walk: its key is `lineage`'s, which walks on. Blinding holds: coded names, hidden events and withheld roles left out"

    class Arguments(_DeferredModel):
        start: EntityGraphRootInput
        depth: Annotated[int | None, GraphQLDefault('2'), BeforeValidator(_not_null)] = Field(default=None)
        limit: Annotated[int | None, GraphQLDefault('300'), BeforeValidator(_not_null)] = Field(default=None)
        fanout: Annotated[int | None, GraphQLDefault('50'), BeforeValidator(_not_null)] = Field(default=None)
        include: list[EntityGraphEdgeKind] | None = Field(default=None)
        lineage: Annotated[EntityGraphLineage | None, GraphQLDefault('BOTH'), BeforeValidator(_not_null)] = Field(default=None)
        partners: EntityGraphPartnerFilter | None = Field(default=None)
        events: EntityGraphEventFilter | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_EntityGraphEdge, _fragment_EntityGraphNode, _fragment_EntityGraph, 'query GetEntityGraph($start: EntityGraphRootInput!, $depth: Int! = 2, $limit: Int! = 300, $fanout: Int! = 50, $include: [EntityGraphEdgeKind!], $lineage: EntityGraphLineage! = BOTH, $partners: EntityGraphPartnerFilter, $events: EntityGraphEventFilter) {\n  entityGraph(\n    start: $start\n    depth: $depth\n    limit: $limit\n    fanout: $fanout\n    include: $include\n    lineage: $lineage\n    partners: $partners\n    events: $events\n  ) {\n    ...EntityGraph\n    __typename\n  }\n}'))
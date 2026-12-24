from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_EntityGraph, _fragment_EntityGraphEdge, _fragment_EntityGraphNode
from .enums import EntityGraphEdgeKind, EntityGraphNodeKind, EventCategory, InstanceVerb, KindCategory, LineageNodeKind, RoleDirection

class EntityGraphNodeMore(_DeferredModel):
    """How many neighbours of one edge kind a node has that are not drawn"""
    typename: Literal['EntityGraphMore'] = Field(alias='__typename', default='EntityGraphMore', exclude=True)
    kind: EntityGraphEdgeKind
    count: int
    model_config = ConfigDict(frozen=True)

class EntityGraphNodeEntityKindSymbol(_DeferredModel):
    typename: Literal['KindSymbol'] = Field(alias='__typename', default='KindSymbol', exclude=True)
    hash: str
    '`sha256:` of what it draws: keep a drawing under it'
    source: str
    'The blok in BSX'
    model_config = ConfigDict(frozen=True)

class EntityGraphNodeEntityKind(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    category: KindCategory
    symbol: EntityGraphNodeEntityKindSymbol | None = Field(default=None)
    'What it is drawn as; null: drawn by its name or category'
    model_config = ConfigDict(frozen=True)

class EntityGraphNodeProtocolSymbol(_DeferredModel):
    typename: Literal['KindSymbol'] = Field(alias='__typename', default='KindSymbol', exclude=True)
    hash: str
    '`sha256:` of what it draws: keep a drawing under it'
    source: str
    'The blok in BSX'
    model_config = ConfigDict(frozen=True)

class EntityGraphNodeProtocol(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/protocol']] = '@mikro/protocol'
    typename: Literal['Protocol'] = Field(alias='__typename', default='Protocol', exclude=True)
    id: ID
    name: str
    symbol: EntityGraphNodeProtocolSymbol | None = Field(default=None)
    'What it is drawn as, as a kind is; null: drawn by its name'
    model_config = ConfigDict(frozen=True)

class EntityGraphNode(MikroFetchable, _DeferredModel):
    """One entity, event or piece of data in an entity graph"""
    typename: Literal['EntityGraphNode'] = Field(alias='__typename', default='EntityGraphNode', exclude=True)
    key: ID
    "`entity:<id>`, `event:<id>`, or a data node's `lineage` key (`dataset:<id>`): what edges name"
    kind: EntityGraphNodeKind
    id: ID
    name: str
    "Its name; a coded entity's code"
    depth: int
    'Hops from the nearest root'
    has_more: bool = Field(alias='hasMore')
    'Whether a neighbour of it is left out (by depth, `fanout` or `limit`): unfold it to continue. Never for data: walk on with `lineage`'
    more: tuple[EntityGraphNodeMore, ...]
    '(has more) how many of each edge kind are left out: `+12 PARTICIPATES`'
    lineage_kind: LineageNodeKind | None = Field(default=None, alias='lineageKind')
    '(DATA) Its kind, as `lineage(start:)` takes it'
    entity_kind: EntityGraphNodeEntityKind | None = Field(default=None, alias='entityKind')
    '(ENTITY) Its kind'
    coded: bool
    '(ENTITY) Shown by its code: you are blind to a project it is in'
    category: EventCategory | None = Field(default=None)
    '(EVENT) What happened'
    start: datetime | None = Field(default=None)
    '(EVENT) When it began'
    end: datetime | None = Field(default=None)
    '(EVENT) When it ended'
    setup: ID | None = Field(default=None)
    '(EVENT) The setup it happened on'
    setup_name: str | None = Field(default=None, alias='setupName')
    "(EVENT) Its setup's name: the vibratome, the confocal"
    protocol: EntityGraphNodeProtocol | None = Field(default=None)
    '(EVENT) The protocol it followed: its name, its symbol'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_EntityGraphNode
        name = 'EntityGraphNode'
        type = 'EntityGraphNode'

class EntityGraphEdge(MikroFetchable, _DeferredModel):
    """One link in an entity graph"""
    typename: Literal['EntityGraphEdge'] = Field(alias='__typename', default='EntityGraphEdge', exclude=True)
    key: ID
    kind: EntityGraphEdgeKind
    source: ID
    "A node key: the part, the relation's source, the participant, the entity mentioned, the earlier event"
    target: ID
    "A node key: the whole, the relation's target, the event, the data, the next event"
    label: str | None = Field(default=None)
    '(RELATION) How the source relates'
    inverse_label: str | None = Field(default=None, alias='inverseLabel')
    '(RELATION) How the target reads it; null when it reads the same both ways'
    relation_type: ID | None = Field(default=None, alias='relationType')
    '(RELATION) Its type'
    source_feature: str | None = Field(default=None, alias='sourceFeature')
    "(RELATION) The source's feature it starts at; (MENTIONS) the feature mentioned"
    target_feature: str | None = Field(default=None, alias='targetFeature')
    "(RELATION) The target's feature it ends at"
    role: str | None = Field(default=None)
    '(PARTICIPATES) The role'
    source_role: str | None = Field(default=None, alias='sourceRole')
    "(MADE_FROM) the role of what it was made from; `role` is the made thing's"
    entity: ID | None = Field(default=None)
    '(CONTINUES) The entity whose life it is'
    direction: RoleDirection | None = Field(default=None)
    '(PARTICIPATES) How the role takes part'
    verb: InstanceVerb | None = Field(default=None)
    '(MENTIONS) MEASURES or MARKS'
    event: ID | None = Field(default=None)
    '(RELATION) The event that shows it; (MENTIONS) the measurement that acquired it; (MADE_FROM) the event that made it'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_EntityGraphEdge
        name = 'EntityGraphEdge'
        type = 'EntityGraphEdge'

class EntityGraph(MikroFetchable, _DeferredModel):
    """Entities, events and the data about them, around a start: `entityGraph`"""
    typename: Literal['EntityGraph'] = Field(alias='__typename', default='EntityGraph', exclude=True)
    roots: tuple[ID, ...]
    "The start's node keys: a project's members, the nodes unfolded"
    truncated: bool
    'Whether the walk stopped at `limit`'
    nodes: tuple[EntityGraphNode, ...]
    edges: tuple[EntityGraphEdge, ...]
    "Every edge between two of `nodes`; an unfold's may end at a node it was told to `exclude`"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_EntityGraphEdge, _fragment_EntityGraphNode, _fragment_EntityGraph))
        name = 'EntityGraph'
        type = 'EntityGraph'
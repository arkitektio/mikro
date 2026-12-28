from datetime import datetime
from mikro.scalars import DerivationKey
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_Lineage
from .enums import LineageEdgeKind, LineageNodeKind

class LineageNodesApp(_DeferredModel):
    """The app a lineage node was made with: the client its creation was recorded under, and that client's app"""
    typename: Literal['LineageApp'] = Field(alias='__typename', default='LineageApp', exclude=True)
    identifier: str | None = Field(default=None)
    "The app's identifier (e.g. 'openuc'). Null when the client was registered without a release"
    version: str | None = Field(default=None)
    "The app release's version"
    model_config = ConfigDict(frozen=True)

class LineageNodes(_DeferredModel):
    """One container or file in a lineage"""
    typename: Literal['LineageNode'] = Field(alias='__typename', default='LineageNode', exclude=True)
    key: ID
    "`<kind>:<id>`, unique within the lineage and stable across walks: what the edges' `source` and `target` name"
    kind: LineageNodeKind
    'What this node is'
    id: ID
    'Its ID, as its own query takes it'
    name: str
    "Its name; a mesh or network collection without one is named by its store's key"
    derivation_key: DerivationKey | None = Field(default=None, alias='derivationKey')
    'What the app that made it calls this output (`mask`); `root` on a root. Null for a file, a shape and what carries none'
    depth: int
    'Hops from the root along the walk: positive downstream (made from the root), negative upstream (the root was made from it), 0 for the root. The nearest, when several paths reach it'
    created_at: datetime | None = Field(default=None, alias='createdAt')
    'When it was created'
    task_id: ID | None = Field(default=None, alias='taskId')
    'The task it was created through, if any: a rekuest task ID. Null for a mesh or network collection, which do not record one'
    has_more_up: bool = Field(alias='hasMoreUp')
    'Whether it was made from something this answer leaves out -- past the depth bound, past the fan-out cap or past the limit. Walk again rooted here to continue'
    has_more_down: bool = Field(alias='hasMoreDown')
    'Whether something made from it is left out of this answer, for the same reasons'
    app: LineageNodesApp | None = Field(default=None)
    "The app it was made with, from its creation's provenance record -- through a task or not (an upload names the app it came from). Null where that record or its client is gone"
    creator: ID | None = Field(default=None)
    'The sub of the user it was made for, from the same record: the assigner of the task it was made through, else the user who wrote it'
    steps: tuple[int, ...]
    '(`derivedLineage`) The steps of the path it matched, counted from 1: empty for a node a path only passes through, and for every node of `lineage`'
    model_config = ConfigDict(frozen=True)

class LineageEdgesAction(_DeferredModel):
    """The action a lineage step's task ran, as rekuest named it in the task's provenance token"""
    typename: Literal['LineageAction'] = Field(alias='__typename', default='LineageAction', exclude=True)
    hash: str
    "The action's hash: the same function on any rekuest instance. Group by this"
    name: str | None = Field(default=None)
    "The action's name when the task was assigned"
    model_config = ConfigDict(frozen=True)

class LineageEdges(_DeferredModel):
    """That one node was made from another. Always parent to child, the way provenance reads"""
    typename: Literal['LineageEdge'] = Field(alias='__typename', default='LineageEdge', exclude=True)
    key: ID
    'Unique within the lineage and stable across walks'
    kind: LineageEdgeKind
    'A derivation between containers or out of a shape, an ingest from a file, an export to one, a shape made from a shape, or shapes judged on data'
    source: ID
    "The parent's node key"
    target: ID
    "The child's node key"
    task_id: ID | None = Field(default=None, alias='taskId')
    "The task that made this step, if any: a rekuest task ID. For a file link, the link's own task when it records one; otherwise, and for every derivation, the task that made the child"
    primary: bool
    "(DERIVATION) Whether this is the child's primary parent: the first edge its creator declared, the one that places it"
    action: LineageEdgesAction | None = Field(default=None)
    'The action (function) its task ran. Null without a task, or for a task recorded before rekuest named actions in its tokens'
    model_config = ConfigDict(frozen=True)

class Lineage(MikroFetchable, _DeferredModel):
    """The directed lineage around one container or file: `up` hops of what it was made from and `down` hops of what was made from it, files included. Unlike `lineageGraph`, which returns the whole undirected derivation component, this never turns sideways -- a node's siblings appear once its parent is walked from"""
    typename: Literal['Lineage'] = Field(alias='__typename', default='Lineage', exclude=True)
    root: ID
    "The root's node key"
    truncated: bool
    'Whether the walk stopped at `limit` before reaching its depth'
    nodes: tuple[LineageNodes, ...]
    'Every node reached, the root included, nearest-upstream first'
    edges: tuple[LineageEdges, ...]
    'Every edge between two of `nodes`'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_Lineage
        name = 'Lineage'
        type = 'Lineage'
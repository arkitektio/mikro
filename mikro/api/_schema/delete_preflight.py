from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_DeletePreflight
from .enums import LineageNodeKind

class DeletePreflightCasualties(_DeferredModel):
    """One thing a delete would take along: something made from what is deleted, directly or further down"""
    typename: Literal['DeleteCasualty'] = Field(alias='__typename', default='DeleteCasualty', exclude=True)
    key: ID
    '`<kind>:<id>`, as the lineage walk keys it'
    kind: LineageNodeKind
    'What it is'
    id: ID
    'Its ID, as its own query takes it'
    name: str
    'Its name'
    depth: int
    'Hops from what is deleted: 1 for something made from it directly'
    parent: ID
    'The key of what it was made from on its nearest path'
    model_config = ConfigDict(frozen=True)

class DeletePreflightBlockers(_DeferredModel):
    """Why a delete cannot go ahead: one row it would delete that may not be deleted"""
    typename: Literal['DeleteBlocker'] = Field(alias='__typename', default='DeleteBlocker', exclude=True)
    key: ID
    '`<kind>:<id>` of the row that blocks'
    kind: LineageNodeKind
    'What it is'
    id: ID
    'Its ID'
    reason: str
    'Why: not yours to delete, a guard (a layer draws through it, a picker names it) or a reference that must not be deleted with it'
    model_config = ConfigDict(frozen=True)

class DeletePreflightCascadeCounts(_DeferredModel):
    """Rows of one kind that go with a delete without being lineage: layers, lenses, axes"""
    typename: Literal['CascadeCount'] = Field(alias='__typename', default='CascadeCount', exclude=True)
    label: str
    "What they are, singular -- e.g. 'layer', 'annotation lens'"
    count: int
    'How many'
    model_config = ConfigDict(frozen=True)

class DeletePreflight(MikroFetchable, _DeferredModel):
    """What deleting one object would cost, without deleting it: everything made from it (which a plain delete refuses over, and `cascade: true` takes along), what would stop the delete, and what else cascades with it"""
    typename: Literal['DeletePreflight'] = Field(alias='__typename', default='DeletePreflight', exclude=True)
    target: ID
    '`<kind>:<id>` of what would be deleted'
    casualties: tuple[DeletePreflightCasualties, ...]
    'Everything made from it, transitively, nearest first. Non-empty means the delete needs `cascade: true`'
    blockers: tuple[DeletePreflightBlockers, ...]
    'What stops the delete, with or without `cascade`. Empty when it may go ahead'
    cascade_counts: tuple[DeletePreflightCascadeCounts, ...] = Field(alias='cascadeCounts')
    'Other rows that would go with it, by kind, e.g. the layers drawing it and its lenses'
    truncated: bool
    'Whether more was made from it than one delete may take along: refused even with `cascade`; delete from the leaves'
    needs_cascade: bool = Field(alias='needsCascade')
    'Whether a plain delete would be refused because something was made from it'
    deletable: bool
    'Whether the delete can go ahead -- with `cascade: true` when `needsCascade`'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_DeletePreflight
        name = 'DeletePreflight'
        type = 'DeletePreflight'
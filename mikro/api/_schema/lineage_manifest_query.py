from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, Literal
from .base import _DeferredModel
from .documents import _fragment_LineageManifest
from .enums import LineageNodeKind
from .lineage_root_input import LineageRootInput

class LineageManifestNodes(_DeferredModel):
    """One node of a lineage manifest: what would be vouched for, and its digest"""
    typename: Literal['LineageManifestNode'] = Field(alias='__typename', default='LineageManifestNode', exclude=True)
    key: ID
    'Its node key, `<kind>:<id>`'
    kind: LineageNodeKind
    'What it is'
    name: str
    'Its name: signed with an export, never part of the digest'
    depth: int
    'Hops from the nearest root: negative above it'
    digest: str | None = Field(default=None)
    'Its digest, over its statement. Null while a digest it rests on is owed, or its kind has no statement yet'
    statement: Any | None = Field(default=None)
    'What is hashed: its kind, fields, byte digests, parents by digest and task'
    parents: tuple[ID, ...]
    'The node keys it was made from'
    problems: tuple[str, ...]
    'Why it cannot be exported as it stands. Empty when it can'
    model_config = ConfigDict(frozen=True)

class LineageManifest(MikroFetchable, _DeferredModel):
    """Every node an export of some roots would list, parents first. Nothing is signed or stored"""
    typename: Literal['LineageManifest'] = Field(alias='__typename', default='LineageManifest', exclude=True)
    roots: tuple[ID, ...]
    'The node keys asked for'
    exportable: bool
    'Whether every node has a digest and no problem'
    nodes: tuple[LineageManifestNodes, ...]
    'The roots, everything above them and what was asked for below'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_LineageManifest
        name = 'LineageManifest'
        type = 'LineageManifest'

class LineageManifestQuery(_DeferredModel):
    """ What an export of these roots would vouch for, and what keeps it from being exported."""
    lineage_manifest: LineageManifest = Field(alias='lineageManifest')
    'What an export of some roots would vouch for: every node below them for `down` hops and everything above them, each with its statement and digest, and why any of it cannot be exported yet (bytes not hashed, a digest not final). Nothing is signed or stored'

    class Arguments(_DeferredModel):
        roots: list[LineageRootInput]
        down: int | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_LineageManifest, 'query LineageManifest($roots: [LineageRootInput!]!, $down: Int) {\n  lineageManifest(roots: $roots, down: $down) {\n    ...LineageManifest\n    __typename\n  }\n}'))
from mikro.scalars import DerivationKey
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_MeasuredNode
from .enums import LineageNodeKind

class MeasuredNodeSource(_DeferredModel):
    """A lineage node, named"""
    typename: Literal['LineageRef'] = Field(alias='__typename', default='LineageRef', exclude=True)
    key: ID
    '`<kind>:<id>`, the key `lineage` gives it'
    kind: LineageNodeKind
    'What it is'
    id: ID
    'Its ID, as its own query takes it'
    name: str
    'Its name'
    derivation_key: DerivationKey | None = Field(default=None, alias='derivationKey')
    'What the app that made it calls this output (`mask`); `root` on a root. Null for a file, a shape and what carries none'
    model_config = ConfigDict(frozen=True)

class MeasuredNode(MikroFetchable, _DeferredModel):
    """A value measured from data: the child of a MEASURED derivation edge -- a table of per-object intensities, a length, a count, a trace"""
    typename: Literal['MeasuredNode'] = Field(alias='__typename', default='MeasuredNode', exclude=True)
    key: ID
    '`<kind>:<id>`, the key `lineage` gives it'
    kind: LineageNodeKind
    'What it is'
    id: ID
    'Its ID, as its own query takes it'
    name: str
    'Its name'
    derivation_key: DerivationKey | None = Field(default=None, alias='derivationKey')
    'What the app that made it calls this output (`mask`); `root` on a root. Null for a file, a shape and what carries none'
    root: ID
    'The key of the start it is listed under'
    source: MeasuredNodeSource
    'What it was measured from: the start itself, or (`viaDerived`) something made from it'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_MeasuredNode
        name = 'MeasuredNode'
        type = 'MeasuredNode'
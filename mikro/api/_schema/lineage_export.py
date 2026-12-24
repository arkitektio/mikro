from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, Literal
from .base import _DeferredModel
from .documents import _fragment_LineageExport

class LineageExport(MikroFetchable, _DeferredModel):
    """One signed export of lineage. Each names the export before it, so the organization's exports form a chain"""
    typename: Literal['LineageExport'] = Field(alias='__typename', default='LineageExport', exclude=True)
    id: ID
    sequence: int
    "Its place in the organization's exports, from 1"
    digest: str
    "The signed manifest's digest"
    previous: str | None = Field(default=None)
    'The digest of the export before it'
    roots: tuple[ID, ...]
    'The node keys it was asked for'
    node_count: int = Field(alias='nodeCount')
    'How many nodes it lists, stubs included'
    keyid: str
    'The instance key that signed it, by RFC 7638 thumbprint'
    envelope: Any
    'The DSSE envelope: the manifest as signed, and the signature'
    keys: Any
    "This instance's public key as a JWKS. A check against these proves the bundle is intact, not who made it: for that, compare `keyid` with the hub's published keys"
    created_at: datetime = Field(alias='createdAt')
    'When it was signed'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_LineageExport
        name = 'LineageExport'
        type = 'LineageExport'
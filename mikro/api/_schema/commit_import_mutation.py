from collections.abc import Iterable
from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Any, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_ImportReport
from .enums import ImportOutcome

class CommitImportInput(_DeferredModel):
    """A signed bundle to take in, and the bytes uploaded for it"""
    envelope: Any = Field(description="The bundle's DSSE envelope (its `lineage.dsse.json`)")
    stores: Annotated[tuple['ImportStoreInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='The stores holding the bytes of the nodes to make. A node whose bytes are not supplied is skipped')
    'The stores holding the bytes of the nodes to make. A node whose bytes are not supplied is skipped\nDefault: []'

    @_signature_only
    def __init__(self, *, envelope: 'Any', stores: 'Iterable[ImportStoreInput]'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ImportStoreInput(_DeferredModel):
    """Bytes uploaded for a bundle: which store holds which payload"""
    payload: str = Field(description='A byte digest a node of the bundle names (`<algorithm>:<hex>`)')
    store: ID = Field(description='The store uploaded for it. Its own digest must be this one')

    @_signature_only
    def __init__(self, *, payload: 'str', store: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ImportReportBundle(_DeferredModel):
    """One signed bundle taken in: the envelope as it came, and whose key signed it"""
    typename: Literal['LineageImport'] = Field(alias='__typename', default='LineageImport', exclude=True)
    id: ID
    digest: str
    "The signed manifest's digest"
    keyid: str
    'The signing key, by thumbprint'
    created_at: datetime = Field(alias='createdAt')
    'When it was taken in'
    model_config = ConfigDict(frozen=True)

class ImportReportEntries(_DeferredModel):
    """One node of a bundle, after an import"""
    typename: Literal['ImportedEntry'] = Field(alias='__typename', default='ImportedEntry', exclude=True)
    digest: str
    'Its digest, as signed'
    outcome: ImportOutcome
    'CREATED: made here from the bytes supplied. HELD: a local node already had its bytes. STUB: named, not disclosed. SKIPPED: not made, `reason` says why'
    node: ID | None = Field(default=None)
    '(CREATED, HELD) The local node key'
    name: str | None = Field(default=None)
    'The name its exporter gave it'
    reason: str | None = Field(default=None)
    '(SKIPPED) Why it was not made'
    model_config = ConfigDict(frozen=True)

class ImportReport(MikroFetchable, _DeferredModel):
    """What an import made of a bundle, node by node"""
    typename: Literal['ImportReport'] = Field(alias='__typename', default='ImportReport', exclude=True)
    bundle: ImportReportBundle
    'The bundle, as recorded'
    entries: tuple[ImportReportEntries, ...]
    "Every node it lists, in the bundle's order"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ImportReport
        name = 'ImportReport'
        type = 'ImportReport'

class CommitImportMutation(_DeferredModel):
    """No documentation found for this operation."""
    commit_import: ImportReport = Field(alias='commitImport')
    'Take in a signed bundle: check it against the trusted hubs, then make each node this organization does not hold from the stores uploaded for it, attached to what it was made from. A node already held by its bytes is attached to, never made twice. A node made must come out with the digest that was signed, or nothing is imported. For now only single-level array datasets are made; the rest is reported as skipped'

    class Arguments(_DeferredModel):
        input: CommitImportInput

    class Meta:
        document = '\n\n'.join((_fragment_ImportReport, 'mutation CommitImport($input: CommitImportInput!) {\n  commitImport(input: $input) {\n    ...ImportReport\n    __typename\n  }\n}'))
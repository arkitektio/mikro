from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, Literal
from .base import _DeferredModel
from .documents import _fragment_ImportPlan, _fragment_TrustedHub
from .enums import ImportState, LineageNodeKind
from .trusted_hub import TrustedHub

class ImportPlanEntries(_DeferredModel):
    """One node of a bundle, against what is held here"""
    typename: Literal['ImportPlanEntry'] = Field(alias='__typename', default='ImportPlanEntry', exclude=True)
    digest: str
    'Its digest'
    state: ImportState
    'HELD: a local node has exactly its bytes. NEW: none does. STUB: the bundle names it without disclosing it'
    kind: LineageNodeKind | None = Field(default=None)
    'What it is, unless a stub or a kind unknown here'
    name: str | None = Field(default=None)
    'The name its exporter gave it'
    held: tuple[ID, ...]
    '(HELD) The local node keys holding its bytes: where what was made from it would attach'
    model_config = ConfigDict(frozen=True)

class ImportPlan(MikroFetchable, _DeferredModel):
    """A bundle checked against the organization's trusted hubs. Nothing is imported"""
    typename: Literal['ImportPlan'] = Field(alias='__typename', default='ImportPlan', exclude=True)
    hub: TrustedHub
    'The trusted hub whose key signed it'
    service: str
    'The service instance that signed it'
    organization: str | None = Field(default=None)
    'The organization it was exported for'
    signer: str
    'The signing key, by thumbprint'
    created_at: str = Field(alias='createdAt')
    'When it says it was signed'
    digest: str
    "The manifest's digest"
    entries: tuple[ImportPlanEntries, ...]
    'Every node it lists, parents first'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_TrustedHub, _fragment_ImportPlan))
        name = 'ImportPlan'
        type = 'ImportPlan'

class PlanImportQuery(_DeferredModel):
    """No documentation found for this operation."""
    plan_import: ImportPlan = Field(alias='planImport')
    "Check a signed lineage envelope against the organization's trusted hubs and say, node by node, what is held here already (by the digest of its bytes, never by name), what is new and what is only named. Refused unless a pinned key of the hub it speaks for signed it. Nothing is imported"

    class Arguments(_DeferredModel):
        envelope: Any

    class Meta:
        document = '\n\n'.join((_fragment_TrustedHub, _fragment_ImportPlan, 'query PlanImport($envelope: JSON!) {\n  planImport(envelope: $envelope) {\n    ...ImportPlan\n    __typename\n  }\n}'))
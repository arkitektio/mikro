from pydantic import ConfigDict, Field
from typing import Any
from .base import _DeferredModel
from .documents import _fragment_TrustedHub
from .trusted_hub import TrustedHub

class TrustHubInput(_DeferredModel):
    """A hub to believe: its id and its keys, as its coord publishes them"""
    hub: str = Field(description="The hub's id, as its exports name it")
    name: str = Field(description='What to call it')
    keys: Any = Field(description='Its keys as a JWKS (`{keys: [...]}`), fetched from the hub itself, not from a bundle')
    model_config = ConfigDict(frozen=True, extra='forbid')

class TrustHubMutation(_DeferredModel):
    """No documentation found for this operation."""
    trust_hub: TrustedHub = Field(alias='trustHub')
    "Believe a hub: pin the keys its instances sign lineage with, replacing those pinned before. Get them from the hub itself; a bundle's own keys prove nothing"

    class Arguments(_DeferredModel):
        input: TrustHubInput

    class Meta:
        document = '\n\n'.join((_fragment_TrustedHub, 'mutation TrustHub($input: TrustHubInput!) {\n  trustHub(input: $input) {\n    ...TrustedHub\n    __typename\n  }\n}'))
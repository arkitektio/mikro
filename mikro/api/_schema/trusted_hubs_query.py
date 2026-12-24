from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_TrustedHub
from .trusted_hub import TrustedHub

class TrustedHubsQuery(_DeferredModel):
    """No documentation found for this operation."""
    trusted_hubs: tuple[TrustedHub, ...] = Field(alias='trustedHubs')
    'The hubs whose signed lineage this organization believes'

    class Arguments(_DeferredModel):
        pass

    class Meta:
        document = '\n\n'.join((_fragment_TrustedHub, 'query TrustedHubs {\n  trustedHubs {\n    ...TrustedHub\n    __typename\n  }\n}'))
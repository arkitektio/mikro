from pydantic import BaseModel, Field
from .documents import _fragment_TrustedHub
from .trusted_hub import TrustedHub

class TrustedHubsQuery(BaseModel):
    """No documentation found for this operation."""
    trusted_hubs: tuple[TrustedHub, ...] = Field(alias='trustedHubs')
    'The hubs whose signed lineage this organization believes'

    class Arguments(BaseModel):
        pass

    class Meta:
        document = '\n\n'.join((_fragment_TrustedHub, 'query TrustedHubs {\n  trustedHubs {\n    ...TrustedHub\n    __typename\n  }\n}'))
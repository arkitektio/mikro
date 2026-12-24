from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel

class UntrustHubMutation(_DeferredModel):
    """No documentation found for this operation."""
    untrust_hub: ID = Field(alias='untrustHub')
    'Stop believing a hub'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = 'mutation UntrustHub($id: ID!) {\n  untrustHub(id: $id)\n}'
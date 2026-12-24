from pydantic import BaseModel, Field
from rath.scalars import ID

class UntrustHubMutation(BaseModel):
    """No documentation found for this operation."""
    untrust_hub: ID = Field(alias='untrustHub')
    'Stop believing a hub'

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = 'mutation UntrustHub($id: ID!) {\n  untrustHub(id: $id)\n}'
from rath.scalars import ID
from .base import _DeferredModel
from .collaboration import Collaboration
from .documents import _fragment_Collaboration

class GetCollaborationQuery(_DeferredModel):
    """No documentation found for this operation."""
    collaboration: Collaboration
    "Get what mikro holds in a collaboration, by its key (lok's)"

    class Arguments(_DeferredModel):
        key: ID

    class Meta:
        document = '\n\n'.join((_fragment_Collaboration, 'query GetCollaboration($key: ID!) {\n  collaboration(key: $key) {\n    ...Collaboration\n    __typename\n  }\n}'))
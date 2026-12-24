from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_Part
from .part import Part

class GetPartQuery(_DeferredModel):
    """No documentation found for this operation."""
    part: Part
    'Get a single part by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Part, 'query GetPart($id: ID!) {\n  part(id: $id) {\n    ...Part\n    __typename\n  }\n}'))
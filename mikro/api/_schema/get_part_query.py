from pydantic import BaseModel
from rath.scalars import ID
from .documents import _fragment_Part
from .part import Part

class GetPartQuery(BaseModel):
    """No documentation found for this operation."""
    part: Part
    'Get a single part by ID'

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Part, 'query GetPart($id: ID!) {\n  part(id: $id) {\n    ...Part\n    __typename\n  }\n}'))
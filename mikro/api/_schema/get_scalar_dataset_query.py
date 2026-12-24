from pydantic import BaseModel, Field
from rath.scalars import ID
from .documents import _fragment_ScalarDataset
from .scalar_dataset import ScalarDataset

class GetScalarDatasetQuery(BaseModel):
    """No documentation found for this operation."""
    scalar_dataset: ScalarDataset = Field(alias='scalarDataset')
    'Get a single scalar dataset by ID'

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_ScalarDataset, 'query GetScalarDataset($id: ID!) {\n  scalarDataset(id: $id) {\n    ...ScalarDataset\n    __typename\n  }\n}'))
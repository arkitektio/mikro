from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_ScalarDataset
from .scalar_dataset import ScalarDataset

class GetScalarDatasetQuery(_DeferredModel):
    """No documentation found for this operation."""
    scalar_dataset: ScalarDataset = Field(alias='scalarDataset')
    'Get a single scalar dataset by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_ScalarDataset, 'query GetScalarDataset($id: ID!) {\n  scalarDataset(id: $id) {\n    ...ScalarDataset\n    __typename\n  }\n}'))
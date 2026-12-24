from pydantic import Field
from rath.scalars import ID
from .array_dataset import ArrayDataset
from .base import _DeferredModel
from .documents import _fragment_ArrayDataset, _fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore

class GetArrayDatasetQuery(_DeferredModel):
    """No documentation found for this operation."""
    array_dataset: ArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore, _fragment_ArrayDataset, 'query GetArrayDataset($id: ID!) {\n  arrayDataset(id: $id) {\n    ...ArrayDataset\n    __typename\n  }\n}'))
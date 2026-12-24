from pydantic import Field
from .array_dataset import ArrayDataset
from .array_dataset_filter import ArrayDatasetFilter
from .base import _DeferredModel
from .documents import _fragment_ArrayDataset, _fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore
from .offset_pagination_input import OffsetPaginationInput

class GetArrayDatasetsQuery(_DeferredModel):
    """No documentation found for this operation."""
    array_datasets: tuple[ArrayDataset, ...] = Field(alias='arrayDatasets')
    'List array datasets (N-dimensional arrays with named dimensions and anchored metadata)'

    class Arguments(_DeferredModel):
        filters: ArrayDatasetFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore, _fragment_ArrayDataset, 'query GetArrayDatasets($filters: ArrayDatasetFilter, $pagination: OffsetPaginationInput) {\n  arrayDatasets(filters: $filters, pagination: $pagination) {\n    ...ArrayDataset\n    __typename\n  }\n}'))
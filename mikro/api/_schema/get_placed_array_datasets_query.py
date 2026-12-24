from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .array_dataset import ArrayDataset
from .array_dataset_filter import ArrayDatasetFilter
from .base import _DeferredModel
from .documents import _fragment_ArrayDataset, _fragment_Axis, _fragment_CoordinateSystem, _fragment_LensPlacement, _fragment_ZarrStore
from .lens_placement import LensPlacement

class GetPlacedArrayDatasetsQueryArrayDatasets(ArrayDataset, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    placement_on: LensPlacement | None = Field(default=None, alias='placementOn')
    "Where this dataset's voxels land on a lens: the route from its pixel grid into the lens' space, composed -- what pastes a crop's segmentation back into the image it was cut from. Null when the two never meet"
    model_config = ConfigDict(frozen=True)

class GetPlacedArrayDatasetsQuery(_DeferredModel):
    """ Found and placed in one request, so the server builds the graphs once."""
    array_datasets: tuple[GetPlacedArrayDatasetsQueryArrayDatasets, ...] = Field(alias='arrayDatasets')
    'List array datasets (N-dimensional arrays with named dimensions and anchored metadata)'

    class Arguments(_DeferredModel):
        lens: ID
        filters: ArrayDatasetFilter | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore, _fragment_ArrayDataset, _fragment_LensPlacement, 'query GetPlacedArrayDatasets($lens: ID!, $filters: ArrayDatasetFilter) {\n  arrayDatasets(filters: $filters) {\n    ...ArrayDataset\n    placementOn(lens: $lens) {\n      ...LensPlacement\n      __typename\n    }\n    __typename\n  }\n}'))
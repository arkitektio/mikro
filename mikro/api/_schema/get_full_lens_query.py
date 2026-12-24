from mikro.traits import DatasetTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .array_lens import ArrayLens
from .base import _DeferredModel
from .documents import _fragment_ArrayLens, _fragment_Axis, _fragment_CoordinateSystem, _fragment_Slice, _fragment_ZarrStore

class GetFullLensQueryArrayDataset(DatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    full_lens: ArrayLens | None = Field(default=None, alias='fullLens')
    'The lens that selects this whole dataset: what a viewer opens for it, and the handle to pass wherever a `Lens` is asked for and the whole array is meant. Every dataset is created with one, and there is one; null only for a dataset with no pixel grid to select from -- reading never mints one'
    model_config = ConfigDict(frozen=True)

class GetFullLensQuery(_DeferredModel):
    """ The lens that selects a whole dataset, read rather than made: every dataset is created
 with one. Null only for a dataset with no pixel grid to select over."""
    array_dataset: GetFullLensQueryArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(_DeferredModel):
        dataset: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_Slice, _fragment_ZarrStore, _fragment_ArrayLens, 'query GetFullLens($dataset: ID!) {\n  arrayDataset(id: $dataset) {\n    id\n    fullLens {\n      ...ArrayLens\n      __typename\n    }\n    __typename\n  }\n}'))
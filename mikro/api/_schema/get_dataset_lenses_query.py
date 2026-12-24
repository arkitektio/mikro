from mikro.traits import DatasetTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .array_lens import ArrayLens
from .base import _DeferredModel
from .documents import _fragment_ArrayLens, _fragment_Axis, _fragment_CoordinateSystem, _fragment_Slice, _fragment_ZarrStore

class GetDatasetLensesQueryArrayDataset(DatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    lenses: tuple[ArrayLens, ...]
    'The array lenses over this dataset, oldest first. `sliced: true` keeps the ones that cut something out -- the crops and sub-volumes people work on; `sliced: false` the one that selects everything, which is `fullLens`. A list for people wants `sliced: true` and `fullLens` beside it'
    model_config = ConfigDict(frozen=True)

class GetDatasetLensesQuery(_DeferredModel):
    """ The array lenses over one dataset, oldest first. `sliced: true` keeps the crops and
 sub-volumes, `false` the whole lens."""
    array_dataset: GetDatasetLensesQueryArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(_DeferredModel):
        dataset: ID
        sliced: bool | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_Slice, _fragment_ZarrStore, _fragment_ArrayLens, 'query GetDatasetLenses($dataset: ID!, $sliced: Boolean) {\n  arrayDataset(id: $dataset) {\n    id\n    lenses(sliced: $sliced) {\n      ...ArrayLens\n      __typename\n    }\n    __typename\n  }\n}'))
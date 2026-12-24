from mikro.traits import CoordinateSystemTrait
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .array_dataset import ArrayDataset
from .documents import _fragment_ArrayDataset, _fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore

class GetFieldArrayQueryCoordinateSystemArrayDatasetInlineFragment(ArrayDataset, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystem(CoordinateSystemTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    residents: tuple[GetFieldArrayQueryCoordinateSystemArrayDatasetInlineFragment, ...]
    "The data living in this space. Empty for a pure reference frame -- a world, an atlas -- which is what a space with no residents *is*; there is no separate kind to consult. Several residents may share one space: a dataset's own pyramid levels live in its grid, and a hundred tiles acquired on one stage can be registered into one stage frame. A container appears once: its whole lens is the container's handle, not a second resident, so only the lenses that select something are listed beside it"
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQuery(BaseModel):
    """ The array a FIELD part reads: the dataset living in the part's system."""
    coordinate_system: GetFieldArrayQueryCoordinateSystem = Field(alias='coordinateSystem')
    'Get a single coordinate system by ID'

    class Arguments(BaseModel):
        system: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore, _fragment_ArrayDataset, 'query GetFieldArray($system: ID!) {\n  coordinateSystem(id: $system) {\n    id\n    residents {\n      ... on ArrayDataset {\n        ...ArrayDataset\n      }\n      __typename\n    }\n    __typename\n  }\n}'))
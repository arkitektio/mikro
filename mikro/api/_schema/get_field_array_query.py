from mikro.traits import CoordinateSystemTrait, DataArrayTrait, HasParquestStoreTrait, Lensable, MeshCollectionTrait, NetworkCollectionTrait, SparseDatasetTrait, TableDatasetLensTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .array_dataset import ArrayDataset
from .base import _DeferredModel
from .documents import _fragment_ArrayDataset, _fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore

class GetFieldArrayQueryCoordinateSystemArrayDatasetInlineFragment(ArrayDataset, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemDataArrayInlineFragment(DataArrayTrait, _DeferredModel):
    typename: Literal['DataArray'] = Field(alias='__typename', default='DataArray', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemArrayLensInlineFragment(Lensable, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemTableLensInlineFragment(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemSparseLensInlineFragment(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemMeshLensInlineFragment(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemNetworkLensInlineFragment(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemAnnotationLensInlineFragment(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemFixtureLensInlineFragment(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemMeshCollectionInlineFragment(MeshCollectionTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/meshcollection']] = '@mikro/meshcollection'
    typename: Literal['MeshCollection'] = Field(alias='__typename', default='MeshCollection', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemNetworkCollectionInlineFragment(NetworkCollectionTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networkcollection']] = '@mikro/networkcollection'
    typename: Literal['NetworkCollection'] = Field(alias='__typename', default='NetworkCollection', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemFixtureInlineFragment(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/fixture']] = '@mikro/fixture'
    typename: Literal['Fixture'] = Field(alias='__typename', default='Fixture', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemTableDatasetInlineFragment(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemAnnotationCollectionInlineFragment(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotationcollection']] = '@mikro/annotationcollection'
    typename: Literal['AnnotationCollection'] = Field(alias='__typename', default='AnnotationCollection', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemSparseDatasetInlineFragment(SparseDatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparsedataset']] = '@mikro/sparsedataset'
    typename: Literal['SparseDataset'] = Field(alias='__typename', default='SparseDataset', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystemScalarDatasetInlineFragment(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/scalardataset']] = '@mikro/scalardataset'
    typename: Literal['ScalarDataset'] = Field(alias='__typename', default='ScalarDataset', exclude=True)
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystem(CoordinateSystemTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    residents: tuple[GetFieldArrayQueryCoordinateSystemArrayDatasetInlineFragment | GetFieldArrayQueryCoordinateSystemDataArrayInlineFragment | GetFieldArrayQueryCoordinateSystemArrayLensInlineFragment | GetFieldArrayQueryCoordinateSystemTableLensInlineFragment | GetFieldArrayQueryCoordinateSystemSparseLensInlineFragment | GetFieldArrayQueryCoordinateSystemMeshLensInlineFragment | GetFieldArrayQueryCoordinateSystemNetworkLensInlineFragment | GetFieldArrayQueryCoordinateSystemAnnotationLensInlineFragment | GetFieldArrayQueryCoordinateSystemFixtureLensInlineFragment | GetFieldArrayQueryCoordinateSystemMeshCollectionInlineFragment | GetFieldArrayQueryCoordinateSystemNetworkCollectionInlineFragment | GetFieldArrayQueryCoordinateSystemFixtureInlineFragment | GetFieldArrayQueryCoordinateSystemTableDatasetInlineFragment | GetFieldArrayQueryCoordinateSystemAnnotationCollectionInlineFragment | GetFieldArrayQueryCoordinateSystemSparseDatasetInlineFragment | GetFieldArrayQueryCoordinateSystemScalarDatasetInlineFragment, ...]
    "The data living in this space. Empty for a pure reference frame -- a world, an atlas -- which is what a space with no residents *is*; there is no separate kind to consult. Several residents may share one space: a dataset's own pyramid levels live in its grid, and a hundred tiles acquired on one stage can be registered into one stage frame. A container appears once: its whole lens is the container's handle, not a second resident, so only the lenses that select something are listed beside it"
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQuery(_DeferredModel):
    """ The array a FIELD part reads: the dataset living in the part's system."""
    coordinate_system: GetFieldArrayQueryCoordinateSystem = Field(alias='coordinateSystem')
    'Get a single coordinate system by ID'

    class Arguments(_DeferredModel):
        system: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore, _fragment_ArrayDataset, 'query GetFieldArray($system: ID!) {\n  coordinateSystem(id: $system) {\n    id\n    residents {\n      ... on ArrayDataset {\n        ...ArrayDataset\n      }\n      __typename\n    }\n    __typename\n  }\n}'))
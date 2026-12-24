from mikro.scalars import DerivationKey
from mikro.traits import HasParquestStoreTrait, MikroFetchable, SparseDatasetTrait, TableDatasetLensTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_SparseArray, _fragment_SparseAxisReference, _fragment_SparseDataset, _fragment_SparseStore
from .sparse_store import SparseStore

class SparseAxisReferenceReferences(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class SparseAxisReference(MikroFetchable, _DeferredModel):
    """An axis whose positions are rows of a table. The sparse counterpart of `Column.references` -- the same statement said of an axis, because a matrix has no columns to hang it on -- and what lets a FIELD edge land beside it: a mask supplies one id, so the other axis has to be accounted for by its own identification"""
    typename: Literal['SparseAxisReference'] = Field(alias='__typename', default='SparseAxisReference', exclude=True)
    id: ID
    axis: str
    'The name of the identified axis'
    references: SparseAxisReferenceReferences
    "The table whose rows this axis' positions are. Keyed by its single INDEX coordinate column, which is where a position is looked up"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_SparseAxisReference
        name = 'SparseAxisReference'
        type = 'SparseAxisReference'

class SparseArray(MikroFetchable, _DeferredModel):
    """One stored layout of a sparse matrix: a store, and which axis its `indptr` indexes. The `DataArray` of this world and deliberately thinner -- two layouts are the same space holding the same values in a different order, so unlike a pyramid level there is no coordinate system and no edge, because there is nothing spatial to state"""
    typename: Literal['SparseArray'] = Field(alias='__typename', default='SparseArray', exclude=True)
    id: ID
    indexed_axis: int = Field(alias='indexedAxis')
    "Which axis of the dataset this layout's `indptr` indexes, as a position in the declared axis order. Selecting one position along it is a single contiguous read; selecting along the other axis is a scan of everything, which is why a dataset that must answer both questions holds two of these"
    indexed_axis_name: str | None = Field(default=None, alias='indexedAxisName')
    "The name of the axis this layout indexes, from the dataset's declared order"
    path: str
    "Where this layout sits inside the store's prefix, e.g. `layouts/csr_matrix`. Open the group at this path, not at the store root"
    store: SparseStore
    'The store holding this layout. Both layouts of one matrix share it -- one matrix is one upload -- so `path` is what says which of them this is. Ask the store for an access grant and read the three arrays directly'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_SparseStore, _fragment_SparseArray))
        name = 'SparseArray'
        type = 'SparseArray'

class SparseDataset(SparseDatasetTrait, MikroFetchable, _DeferredModel):
    """A sparse matrix over two enumerated axes -- objects on one, features on the other -- stored as anndata-spelled zarr groups. It exists because a colouring names one *column*, so a colourable measurement is a column of a table: right for a few hundred features and impossible for a transcriptome, where a feature stops being a schema fact and becomes a data one. **Each axis is identified exactly once**, by its own `identifiedBy` -- a source whose contents are the ids, or the table whose rows the positions are. Its stores, axes and coordinate system are fixed at creation; a recomputation is a new dataset"""
    __identifier__: ClassVar[Literal['@mikro/sparsedataset']] = '@mikro/sparsedataset'
    typename: Literal['SparseDataset'] = Field(alias='__typename', default='SparseDataset', exclude=True)
    key: DerivationKey
    'What the app that made it calls this output (`mask`); `root` on a root. See `DerivationKey`'
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    description: str | None = Field(default=None)
    axis_names: tuple[str, ...] = Field(alias='axisNames')
    "The matrix's axis names, in the order its stores' `shape` is written"
    shape: tuple[int, ...]
    'The shape of the matrix, read off its stores rather than declared. Every layout of one dataset holds the same shape'
    indexable_axes: tuple[str, ...] = Field(alias='indexableAxes')
    'The axes this dataset can select a single position along in one contiguous read -- one per stored layout. An axis absent here is one it holds, but can only answer about by scanning every byte, so a surface needing that answer will not offer this dataset'
    arrays: tuple[SparseArray, ...]
    "The stored layouts, one per axis a store's `indptr` indexes. One is legal and offers one capability"
    axis_references: tuple[SparseAxisReference, ...] = Field(alias='axisReferences')
    'The axes identified by a table rather than by a keying source'
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    "The coordinate system whose axes are this matrix's two enumerations. Owned by the dataset, and the space a FIELD edge lands in"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_SparseStore, _fragment_CoordinateSystem, _fragment_SparseArray, _fragment_SparseAxisReference, _fragment_SparseDataset))
        name = 'SparseDataset'
        type = 'SparseDataset'
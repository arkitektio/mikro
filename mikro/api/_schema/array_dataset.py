from datetime import datetime
from mikro.scalars import DerivationKey
from mikro.traits import DataArrayTrait, DatasetTrait, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .coordinate_system import CoordinateSystem
from .documents import _fragment_ArrayDataset, _fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore
from .enums import SourceCompression
from .zarr_store import ZarrStore

class ArrayDatasetDataArrays(DataArrayTrait, _DeferredModel):
    typename: Literal['DataArray'] = Field(alias='__typename', default='DataArray', exclude=True)
    id: ID
    level: int
    shape: tuple[int, ...]
    chunk_shape: tuple[int, ...] = Field(alias='chunkShape')
    store: ZarrStore
    model_config = ConfigDict(frozen=True)

class ArrayDataset(DatasetTrait, MikroFetchable, _DeferredModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    key: DerivationKey
    'What the app that made it calls this output (`mask`); `root` on a root. See `DerivationKey`'
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    axis_names: tuple[str, ...] = Field(alias='axisNames')
    "The dataset's axis names, in array order. Derived from the axes of its intrinsic coordinate system"
    shape: tuple[int, ...]
    "The dataset's shape: that of its level-0 array"
    multiscale: bool
    'Whether this dataset carries a resolution pyramid. Derived: true when it has more than one level'
    source_compression: SourceCompression | None = Field(default=None, alias='sourceCompression')
    'What compression had done to its values before they came here: LOSSY for a JPEG photograph or most slide scans, whatever they are stored as now. Null when nobody said, and on data computed from other data: ask what it was computed from'
    acquisition_start: datetime | None = Field(default=None, alias='acquisitionStart')
    'Derived from the coordinate anchors by core.logic.acquisition.start: The earliest moment its recording or anchors say it was acquired at. Null when no anchor states it, or when they disagree'
    acquisition_end: datetime | None = Field(default=None, alias='acquisitionEnd')
    'Derived from the coordinate anchors by core.logic.acquisition.end: The latest moment its recording or anchors say it was acquired at. Null when no anchor states it, or when they disagree'
    intrinsic_system: CoordinateSystem | None = Field(default=None, alias='intrinsicSystem')
    "The dataset's INTRINSIC coordinate system: its level-0 pixel grid, the space every pyramid level and lens maps into and the space ROIs resolve against. Structural and unit-independent"
    data_arrays: tuple[ArrayDatasetDataArrays, ...] = Field(alias='dataArrays')
    'The multiscale data arrays belonging to this dataset'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore, _fragment_ArrayDataset))
        name = 'ArrayDataset'
        type = 'ArrayDataset'
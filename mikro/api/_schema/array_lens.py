from mikro.traits import DataArrayTrait, DatasetTrait, Lensable, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .coordinate_system import CoordinateSystem
from .documents import _fragment_ArrayLens, _fragment_Axis, _fragment_CoordinateSystem, _fragment_Slice, _fragment_ZarrStore
from .enums import AxisType, LensKind
from .zarr_store import ZarrStore

class Slice(MikroFetchable, _DeferredModel):
    """A slice along a named axis, with optional start, stop and step"""
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    step: int | None = Field(default=None)
    'The step size of the slice, or None to use the default step'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_Slice
        name = 'Slice'
        type = 'Slice'

class ArrayLensDatasetDataArrays(DataArrayTrait, _DeferredModel):
    typename: Literal['DataArray'] = Field(alias='__typename', default='DataArray', exclude=True)
    id: ID
    level: int
    store: ZarrStore
    model_config = ConfigDict(frozen=True)

class ArrayLensDataset(DatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    axis_names: tuple[str, ...] = Field(alias='axisNames')
    "The dataset's axis names, in array order. Derived from the axes of its intrinsic coordinate system"
    data_arrays: tuple[ArrayLensDatasetDataArrays, ...] = Field(alias='dataArrays')
    'The multiscale data arrays belonging to this dataset'
    model_config = ConfigDict(frozen=True)

class ArrayLensVoxelSize(_DeferredModel):
    """How far one step along a lens axis reaches in a physical space: the voxel size along that axis"""
    typename: Literal['AxisVoxelSize'] = Field(alias='__typename', default='AxisVoxelSize', exclude=True)
    axis: str
    'The lens axis'
    size: float
    "How far one step along it reaches, in `unit`. A stepped lens' step is its own: `step: 2` reaches twice its dataset's voxel"
    unit: str
    'The unit of `size`: the unit of the physical axis it mostly lands on'
    type: AxisType
    "That physical axis' kind. A calibration scales a time step or a spectral bin as well; a voxel's spatial size is the SPACE entries"
    model_config = ConfigDict(frozen=True)

class ArrayLens(Lensable, MikroFetchable, _DeferredModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    label: str
    'What to call this lens in a list on one line, never empty: its `title`, its `origin` when the title is not already it, and its `detail` (`GFP · cells.zarr · y[0:32]`); a whole lens is called by its container. The title comes first because a row is cut at its end. A reader that lays the parts out itself asks for them instead'
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    dataset: ArrayLensDataset
    shape: tuple[int, ...]
    "The shape this lens' slices cut out of its dataset"
    axis_names: tuple[str, ...] = Field(alias='axisNames')
    "The lens' axis names, in array order. A selection never drops or reorders an axis"
    voxel_size: tuple[ArrayLensVoxelSize, ...] = Field(alias='voxelSize')
    "This lens' voxel size: how far one step along each of its axes reaches, read along the edges to the first space with units. The `canonical` one of `voxelSizes` -- decided by the edges' validity, so a person's calibration outranks the pixel size a converter read from the file. Empty when the lens reaches no physical space, or none by a sane route. Every axis the route scales is listed (a time step too); a voxel's spatial size is the SPACE entries. Never raises, so it is the form to put in a fragment"
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    "The coordinate system the lens' selection is expressed in. A sliced array lens owns one (the space its slices cut out, with the derived edge recording the shift); every other lens selects within its container's own space and resolves to it"
    slices: tuple[Slice, ...]
    'The slices, in the one normalized spelling: dataset axis order, explicit ints, a step always present. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_Slice, _fragment_ZarrStore, _fragment_ArrayLens))
        name = 'ArrayLens'
        type = 'ArrayLens'
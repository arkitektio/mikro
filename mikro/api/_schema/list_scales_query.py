from collections.abc import Iterable
from mikro.traits import DataArrayTrait, MikroFetchable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Literal
from .base import _DeferredModel, _signature_only
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Scale, _fragment_ZarrStore
from .enums import ScaleMethod
from .offset_pagination_input import OffsetPaginationInput
from .zarr_store import ZarrStore

class DataArrayFilter(_DeferredModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    id: ID | None = None
    level: 'IntFilterLookup | None' = None
    and_: 'DataArrayFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'DataArrayFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'DataArrayFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    dataset: ID | None = Field(default=None, description='Filter by the dataset this array belongs to')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, id: 'IDCoercible | None'=None, level: 'IntFilterLookup | None'=None, and_: 'DataArrayFilter | None'=None, or_: 'DataArrayFilter | None'=None, not_: 'DataArrayFilter | None'=None, distinct: 'bool | None'=None, dataset: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class IntFilterLookup(_DeferredModel):
    """No documentation"""
    exact: int | None = None
    i_exact: int | None = Field(validation_alias=AliasChoices('i_exact', 'iExact'), serialization_alias='iExact', default=None)
    contains: int | None = None
    i_contains: int | None = Field(validation_alias=AliasChoices('i_contains', 'iContains'), serialization_alias='iContains', default=None)
    in_list: tuple[int, ...] | None = Field(validation_alias=AliasChoices('in_list', 'inList'), serialization_alias='inList', default=None)
    gt: int | None = None
    gte: int | None = None
    lt: int | None = None
    lte: int | None = None
    starts_with: int | None = Field(validation_alias=AliasChoices('starts_with', 'startsWith'), serialization_alias='startsWith', default=None)
    i_starts_with: int | None = Field(validation_alias=AliasChoices('i_starts_with', 'iStartsWith'), serialization_alias='iStartsWith', default=None)
    ends_with: int | None = Field(validation_alias=AliasChoices('ends_with', 'endsWith'), serialization_alias='endsWith', default=None)
    i_ends_with: int | None = Field(validation_alias=AliasChoices('i_ends_with', 'iEndsWith'), serialization_alias='iEndsWith', default=None)
    range: tuple[int, ...] | None = None
    is_null: bool | None = Field(validation_alias=AliasChoices('is_null', 'isNull'), serialization_alias='isNull', default=None)
    regex: str | None = None
    i_regex: str | None = Field(validation_alias=AliasChoices('i_regex', 'iRegex'), serialization_alias='iRegex', default=None)

    @_signature_only
    def __init__(self, *, exact: 'int | None'=None, i_exact: 'int | None'=None, contains: 'int | None'=None, i_contains: 'int | None'=None, in_list: 'Iterable[int] | None'=None, gt: 'int | None'=None, gte: 'int | None'=None, lt: 'int | None'=None, lte: 'int | None'=None, starts_with: 'int | None'=None, i_starts_with: 'int | None'=None, ends_with: 'int | None'=None, i_ends_with: 'int | None'=None, range: 'Iterable[int] | None'=None, is_null: 'bool | None'=None, regex: 'str | None'=None, i_regex: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScaleRelativeScale(_DeferredModel):
    """How much one step along an axis spans, measured against another grid's steps"""
    typename: Literal['AxisScaleFactor'] = Field(alias='__typename', default='AxisScaleFactor', exclude=True)
    axis: str
    'The axis, by name'
    factor: float
    'How many steps of the other grid one step along this axis spans'
    model_config = ConfigDict(frozen=True)

class Scale(DataArrayTrait, MikroFetchable, _DeferredModel):
    """One level of a dataset's resolution pyramid: a zarr-backed array, with its own voxel-index coordinate system and a stored edge into the dataset's intrinsic space"""
    typename: Literal['DataArray'] = Field(alias='__typename', default='DataArray', exclude=True)
    id: ID
    level: int
    shape: tuple[int, ...]
    chunk_shape: tuple[int, ...] = Field(alias='chunkShape')
    scale_method: ScaleMethod | None = Field(default=None, alias='scaleMethod')
    "How this level's voxels were computed from the level above it. Null for level 0, which was downsampled from nothing, and null for a level whose writer did not say. Over a dataset whose values are object ids only NEAREST and MODE are honest -- see `ArrayDataset.pyramidIsLabelCompliant`"
    store: ZarrStore
    relative_scale: tuple[ScaleRelativeScale, ...] | None = Field(default=None, alias='relativeScale')
    'How many level-0 voxels one voxel of this level spans, per axis of this level, read off `toParent`: 4.0 on y and x for a level downsampled by four, 1.0 on an axis it keeps. Every 1.0 for level 0. Null when the edge does not condense into an affine map, which a stored level edge always does'
    coordinate_system: CoordinateSystem | None = Field(default=None, alias='coordinateSystem')
    "The coordinate system this level's voxels live in. Level 0 owns none: the dataset's INTRINSIC system IS the level-0 pixel grid, so this resolves to it. Higher levels own an ARRAY (voxel index) system"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore, _fragment_Scale))
        name = 'Scale'
        type = 'DataArray'

class ListScalesQuery(_DeferredModel):
    """No documentation found for this operation."""
    data_arrays: tuple[Scale, ...] = Field(alias='dataArrays')
    'List data arrays (the multiscale zarr arrays backing array datasets)'

    class Arguments(_DeferredModel):
        filters: DataArrayFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_ZarrStore, _fragment_Scale, 'query ListScales($filters: DataArrayFilter, $pagination: OffsetPaginationInput) {\n  dataArrays(\n    filters: $filters\n    ordering: [{ level: ASC }]\n    pagination: $pagination\n  ) {\n    ...Scale\n    __typename\n  }\n}'))
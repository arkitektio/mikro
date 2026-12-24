from mikro.traits import DatasetTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel

class ChartLayerAsAffineFieldsDataset(DatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class ChartLayerAsAffineFields(_DeferredModel):
    """One destination axis of a placement given by an array's values: the world coordinate of a source position `x` (a vector over `AffinePlacement.inputAxes`) is `scale * field[inner · x](component) + base · x`, where `field` is the array of `dataset`, read at the fractional position each row of `inner` gives, one row per axis the array is indexed by, and `component` picks the value-axis position of a vector field (null for a scalar one). `inner` and `base` rows hold one coefficient per source axis and a final constant. `base` is the constant offset for a positions field and adds the source position for a DISPLACEMENT field. The array's values are the positions of the sample *centres*; between samples the map interpolates linearly, so a fractional index (a pyramid level's) is still a position. The server never reads the values: fetch the array and evaluate it. A field read along one source axis -- a lookup, the time of each frame -- also states `inputAxis`, `innerScale` and `innerOffset`, and its values strictly increase, so it can be inverted by binary search"""
    typename: Literal['PlacementField'] = Field(alias='__typename', default='PlacementField', exclude=True)
    output_axis: str = Field(alias='outputAxis')
    'The destination axis this field gives'
    inner: tuple[tuple[float, ...], ...]
    'Source position to array position: one row per axis the array is indexed by, one coefficient per source axis plus a constant'
    base: tuple[float, ...]
    'The affine part added to the scaled value: one coefficient per source axis plus a constant. Zero coefficients unless the field holds DISPLACEMENT offsets'
    component: int | None = Field(default=None)
    'The value-axis position of a vector field (COORDINATE or DISPLACEMENT) this axis reads; null for a scalar field'
    scale: float
    "Array value to destination coordinate: the factor, including the unit conversion from the array's values"
    offset: float
    "Array value to destination coordinate: the constant, `base`'s last entry"
    input_axis: str | None = Field(default=None, alias='inputAxis')
    'For a field read along one source axis -- a lookup: that axis. Null otherwise'
    inner_scale: float | None = Field(default=None, alias='innerScale')
    'For a lookup: source index to array index, the factor'
    inner_offset: float | None = Field(default=None, alias='innerOffset')
    'For a lookup: source index to array index, the offset'
    dataset: ChartLayerAsAffineFieldsDataset | None = Field(default=None)
    'The dataset whose values are the map. Read its level-0 store to evaluate the field'
    model_config = ConfigDict(frozen=True)

class ChartLayerAsAffine(_DeferredModel):
    typename: Literal['AffinePlacement'] = Field(alias='__typename', default='AffinePlacement', exclude=True)
    matrix: tuple[tuple[float, ...], ...]
    'The composed map, M x (N+1), rows outermost. One row per axis in `outputAxes`, one column per axis in `inputAxes`, plus a final translation column'
    input_axes: tuple[str, ...] = Field(alias='inputAxes')
    "The axes the matrix's columns are in, which is the layer's own source coordinate system's axis order"
    output_axes: tuple[str, ...] = Field(alias='outputAxes')
    "The destination axes the matrix's rows are in, in the world's own axis order. An axis the path says nothing about has no row at all"
    total: bool
    'Whether `outputAxes` and `fields` together cover every axis of the destination space. False for a partial registration -- an honest map over the axes it names, and silence about the rest'
    fields: tuple[ChartLayerAsAffineFields, ...]
    "The destination axes given by an array's values rather than by a row of `matrix`: the time of each frame of an event-triggered movie, the positions a warp field gives. An axis is in `outputAxes` or here, never both"
    model_config = ConfigDict(frozen=True)
from pydantic import ConfigDict, Field
from typing import Literal
from .base import _DeferredModel

class GridLayerAsAffine(_DeferredModel):
    typename: Literal['AffinePlacement'] = Field(alias='__typename', default='AffinePlacement', exclude=True)
    matrix: tuple[tuple[float, ...], ...]
    'The composed map, M x (N+1), rows outermost. One row per axis in `outputAxes`, one column per axis in `inputAxes`, plus a final translation column'
    input_axes: tuple[str, ...] = Field(alias='inputAxes')
    "The axes the matrix's columns are in, which is the layer's own source coordinate system's axis order"
    output_axes: tuple[str, ...] = Field(alias='outputAxes')
    "The destination axes the matrix's rows are in, in the world's own axis order. An axis the path says nothing about has no row at all"
    total: bool
    'Whether `outputAxes` and `fields` together cover every axis of the destination space. False for a partial registration -- an honest map over the axes it names, and silence about the rest'
    model_config = ConfigDict(frozen=True)
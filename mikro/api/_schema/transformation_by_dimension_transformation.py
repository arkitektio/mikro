from mikro.traits import CoordinateSystemTrait, MikroFetchable, TransformationTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_TransformationPart
from .enums import PartKind
from .transformation_base import TransformationBase

class TransformationPartFieldField(CoordinateSystemTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class TransformationPartField(_DeferredModel):
    """The array a FIELD part reads, as its writer declared it. `values` says what the numbers are -- SCALAR (one value: a time, an id), COORDINATE (positions) or DISPLACEMENT (offsets) -- `spatial` whether it gives a SPACE axis (it bends straight lines, so drawing it needs the field evaluated), and `dereference` whether its values are ids keying the rows of a table rather than positions"""
    typename: Literal['FieldPart'] = Field(alias='__typename', default='FieldPart', exclude=True)
    unit: str | None = Field(default=None)
    "The unit of the values, when stated; they are converted into the output axes' unit when read"
    min: float | None = Field(default=None)
    'The smallest value, as declared by the writer'
    max: float | None = Field(default=None)
    'The largest value, as declared by the writer'
    values: str
    'What the numbers are: SCALAR, COORDINATE or DISPLACEMENT'
    spatial: bool
    'Whether it gives a SPACE axis: no matrix states such a map'
    dereference: bool
    'Whether its values are ids keying the rows of a table, so it places nothing'
    field: TransformationPartFieldField
    "The coordinate system of the array whose values are the map. Equal to the edge's `input` when the array's own pixels are the map, as for a label mask"
    model_config = ConfigDict(frozen=True)

class TransformationPart(MikroFetchable, _DeferredModel):
    """One part of a BY_DIMENSION: its own input axes onto its own output axes, by one kind. Each kind fills only its own field: `scale`, `translation`, `affine`, or `field` for a FIELD"""
    typename: Literal['TransformationPart'] = Field(alias='__typename', default='TransformationPart', exclude=True)
    kind: PartKind
    'How this part maps its axes'
    input_axes: tuple[str, ...] = Field(alias='inputAxes')
    "The input axes this part maps; for a FIELD, the axes its array is read along, in the array's own order"
    output_axes: tuple[str, ...] = Field(alias='outputAxes')
    'The output axes they map onto; for a FIELD, the axes its values give, in value-axis order'
    scale: tuple[float, ...]
    '(SCALE) One factor per input axis of the part; empty on any other kind'
    translation: tuple[float, ...]
    '(TRANSLATION) One offset per input axis of the part; empty on any other kind'
    affine: tuple[tuple[float, ...], ...]
    '(AFFINE, ROTATION) One row per output axis, one column per input axis plus the offset; empty on any other kind'
    field: TransformationPartField | None = Field(default=None)
    '(FIELD) The array whose values are the map; null on any other kind'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_TransformationPart
        name = 'TransformationPart'
        type = 'TransformationPart'

class TransformationByDimensionTransformation(TransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)
    input_axes: tuple[str, ...] = Field(alias='inputAxes')
    "The names of the input axes this edge's parameters are ordered by. `scale`, `translation` and the columns of `affine` follow this order -- which is the input system's axis order, NOT the reading layer's axis names, and the two differ often enough that indexing the arrays against them silently misplaces them. A BY_DIMENSION's are its parts' input axes, in part order; an axis it does not name is one it says nothing about"
    output_axes: tuple[str, ...] = Field(alias='outputAxes')
    "The names of the output axes this edge produces. A BY_DIMENSION's are its parts' output axes, in part order: placing a (c,y,x) dataset into a (t,z,y,x) world names y and x, and says nothing about t and z"
    parts: tuple[TransformationPart, ...]
    'The parts, in order: each maps its own axes by one kind'
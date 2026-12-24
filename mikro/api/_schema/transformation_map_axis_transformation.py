from mikro.traits import TransformationTrait
from pydantic import Field
from typing import ClassVar, Literal
from .base import _DeferredModel
from .transformation_base import TransformationBase

class TransformationMapAxisTransformation(TransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)
    input_axes: tuple[str, ...] = Field(alias='inputAxes')
    'The names of the input axes, positionally matched to `outputAxes`'
    output_axes: tuple[str, ...] = Field(alias='outputAxes')
    'The names of the output axes, positionally matched to `inputAxes`'
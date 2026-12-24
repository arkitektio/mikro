from mikro.traits import TransformationTrait
from pydantic import Field
from typing import ClassVar, Literal
from .base import _DeferredModel
from .transformation_base import TransformationBase

class TransformationScaleTransformation(TransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)
    scale: tuple[float, ...]
    "The per-axis scale factors, in the axis order of the input system, expressed in the units of the output system's axes (dimensionless between pixel systems, e.g. within a pyramid). Absolute, not relative to another level"
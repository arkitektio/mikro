from mikro.traits import TransformationTrait
from pydantic import BaseModel, Field
from typing import ClassVar, Literal
from .transformation_base import TransformationBase

class TransformationRotationTransformation(TransformationBase, TransformationTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)
    affine: tuple[tuple[float, ...], ...]
    'The rotation matrix'
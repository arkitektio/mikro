from mikro.traits import TransformationTrait
from pydantic import BaseModel, Field
from typing import ClassVar, Literal
from .transformation_base import TransformationBase

class TransformationAffineTransformation(TransformationBase, TransformationTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)
    affine: tuple[tuple[float, ...], ...]
    'The affine matrix, M x (N+1), rows outermost. The last column is the translation'
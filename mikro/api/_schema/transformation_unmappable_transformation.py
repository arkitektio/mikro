from mikro.traits import TransformationTrait
from pydantic import BaseModel, Field
from typing import ClassVar, Literal
from .transformation_base import TransformationBase

class TransformationUnmappableTransformation(TransformationBase, TransformationTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)
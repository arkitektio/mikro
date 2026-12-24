from mikro.traits import TransformationTrait
from pydantic import BaseModel, Field
from typing import ClassVar, Literal
from .transformation_base import TransformationBase

class TransformationIdentityTransformation(TransformationBase, TransformationTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)
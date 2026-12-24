from mikro.traits import TransformationTrait
from pydantic import Field
from typing import ClassVar, Literal
from .base import _DeferredModel
from .transformation_base import TransformationBase

class TransformationUnmappableTransformation(TransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)
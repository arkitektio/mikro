from mikro.traits import TransformationTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Transformation, _fragment_TransformationPart
from .transformation_affine_transformation import TransformationAffineTransformation
from .transformation_by_dimension_transformation import TransformationByDimensionTransformation
from .transformation_catch import TransformationCatch
from .transformation_identity_transformation import TransformationIdentityTransformation
from .transformation_map_axis_transformation import TransformationMapAxisTransformation
from .transformation_rotation_transformation import TransformationRotationTransformation
from .transformation_scale_transformation import TransformationScaleTransformation
from .transformation_sequence_transformation import TransformationSequenceTransformation
from .transformation_translation_transformation import TransformationTranslationTransformation
from .transformation_unmappable_transformation import TransformationUnmappableTransformation

class GetTransformationQueryTransformationBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class GetTransformationQueryTransformationBaseAffineTransformation(TransformationAffineTransformation, GetTransformationQueryTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class GetTransformationQueryTransformationBaseByDimensionTransformation(TransformationByDimensionTransformation, GetTransformationQueryTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class GetTransformationQueryTransformationBaseIdentityTransformation(TransformationIdentityTransformation, GetTransformationQueryTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class GetTransformationQueryTransformationBaseMapAxisTransformation(TransformationMapAxisTransformation, GetTransformationQueryTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class GetTransformationQueryTransformationBaseRotationTransformation(TransformationRotationTransformation, GetTransformationQueryTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class GetTransformationQueryTransformationBaseScaleTransformation(TransformationScaleTransformation, GetTransformationQueryTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class GetTransformationQueryTransformationBaseSequenceTransformation(TransformationSequenceTransformation, GetTransformationQueryTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class GetTransformationQueryTransformationBaseTranslationTransformation(TransformationTranslationTransformation, GetTransformationQueryTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class GetTransformationQueryTransformationBaseUnmappableTransformation(TransformationUnmappableTransformation, GetTransformationQueryTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class GetTransformationQueryTransformationBaseCatchAll(TransformationCatch, GetTransformationQueryTransformationBase, _DeferredModel):
    """Catch all class for GetTransformationQueryTransformationBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetTransformationQuery(_DeferredModel):
    """No documentation found for this operation."""
    transformation: Annotated[GetTransformationQueryTransformationBaseAffineTransformation | GetTransformationQueryTransformationBaseByDimensionTransformation | GetTransformationQueryTransformationBaseIdentityTransformation | GetTransformationQueryTransformationBaseMapAxisTransformation | GetTransformationQueryTransformationBaseRotationTransformation | GetTransformationQueryTransformationBaseScaleTransformation | GetTransformationQueryTransformationBaseSequenceTransformation | GetTransformationQueryTransformationBaseTranslationTransformation | GetTransformationQueryTransformationBaseUnmappableTransformation, Field(discriminator='typename')] | GetTransformationQueryTransformationBaseCatchAll
    'Get a single transformation by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_TransformationPart, _fragment_Transformation, 'query GetTransformation($id: ID!) {\n  transformation(id: $id) {\n    ...Transformation\n    __typename\n  }\n}'))
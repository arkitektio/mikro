from collections.abc import Iterable
from mikro.traits import TransformationTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, ClassVar, Literal
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Transformation, _fragment_TransformationPart
from .enums import PlacementValidity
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

class UpdateTransformationInput(_DeferredModel):
    """Input for refining an edge's parameters. The refinement is recorded in the edge's provenance, which is what tells an ROI its chain has moved"""
    id: ID
    name: str | None = None
    part: int | None = None
    scale: tuple[float, ...] | None = None
    translation: tuple[float, ...] | None = None
    affine: tuple[tuple[float, ...], ...] | None = None
    validity: PlacementValidity | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, part: 'int | None'=None, scale: 'Iterable[float] | None'=None, translation: 'Iterable[float] | None'=None, affine: 'Iterable[Iterable[float]] | None'=None, validity: 'PlacementValidity | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateTransformationMutationUpdateTransformationBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class UpdateTransformationMutationUpdateTransformationBaseAffineTransformation(TransformationAffineTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseByDimensionTransformation(TransformationByDimensionTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseIdentityTransformation(TransformationIdentityTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseMapAxisTransformation(TransformationMapAxisTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseRotationTransformation(TransformationRotationTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseScaleTransformation(TransformationScaleTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseSequenceTransformation(TransformationSequenceTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseTranslationTransformation(TransformationTranslationTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseUnmappableTransformation(TransformationUnmappableTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseCatchAll(TransformationCatch, UpdateTransformationMutationUpdateTransformationBase, _DeferredModel):
    """Catch all class for UpdateTransformationMutationUpdateTransformationBase"""
    typename: str = Field(alias='__typename', exclude=True)

class UpdateTransformationMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_transformation: Annotated[UpdateTransformationMutationUpdateTransformationBaseAffineTransformation | UpdateTransformationMutationUpdateTransformationBaseByDimensionTransformation | UpdateTransformationMutationUpdateTransformationBaseIdentityTransformation | UpdateTransformationMutationUpdateTransformationBaseMapAxisTransformation | UpdateTransformationMutationUpdateTransformationBaseRotationTransformation | UpdateTransformationMutationUpdateTransformationBaseScaleTransformation | UpdateTransformationMutationUpdateTransformationBaseSequenceTransformation | UpdateTransformationMutationUpdateTransformationBaseTranslationTransformation | UpdateTransformationMutationUpdateTransformationBaseUnmappableTransformation, Field(discriminator='typename')] | UpdateTransformationMutationUpdateTransformationBaseCatchAll = Field(alias='updateTransformation')
    "Refine a transformation's parameters, bumping its version"

    class Arguments(_DeferredModel):
        input: UpdateTransformationInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_TransformationPart, _fragment_Transformation, 'mutation UpdateTransformation($input: UpdateTransformationInput!) {\n  updateTransformation(input: $input) {\n    ...Transformation\n    __typename\n  }\n}'))
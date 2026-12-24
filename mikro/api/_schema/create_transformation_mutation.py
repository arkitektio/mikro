from mikro.traits import TransformationTrait
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, ClassVar, Literal
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Transformation, _fragment_TransformationPart
from .enums import PlacementValidity, ValueRelation
from .transform_input import TransformInput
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

class CreateTransformationInput(_DeferredModel):
    """Input for creating one edge of the coordinate graph, mapping an input coordinate system to an output one"""
    input: ID
    output: ID
    transform: 'TransformInput'
    name: str | None = None
    validity: PlacementValidity | None = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    selector: 'SelectorInput | None' = None
    region: 'RegionInput | None' = None

    @_signature_only
    def __init__(self, *, input: 'IDCoercible', output: 'IDCoercible', transform: 'TransformInput', name: 'str | None'=None, validity: 'PlacementValidity | None'=None, value_relation: 'ValueRelation | None'=None, selector: 'SelectorInput | None'=None, region: 'RegionInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RegionInput(_DeferredModel):
    """A boundary in a coordinate system: an area annotation, or one label of a label mask"""
    annotation: ID | None = None
    mask: ID | None = None
    label: int | None = None

    @_signature_only
    def __init__(self, *, annotation: 'IDCoercible | None'=None, mask: 'IDCoercible | None'=None, label: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SelectorInput(_DeferredModel):
    """Where along one axis a transformation applies: the map holds at that index and makes no claim elsewhere"""
    axis: str
    index: int
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateTransformationMutationCreateTransformationBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class CreateTransformationMutationCreateTransformationBaseAffineTransformation(TransformationAffineTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseByDimensionTransformation(TransformationByDimensionTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseIdentityTransformation(TransformationIdentityTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseMapAxisTransformation(TransformationMapAxisTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseRotationTransformation(TransformationRotationTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseScaleTransformation(TransformationScaleTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseSequenceTransformation(TransformationSequenceTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseTranslationTransformation(TransformationTranslationTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseUnmappableTransformation(TransformationUnmappableTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseCatchAll(TransformationCatch, CreateTransformationMutationCreateTransformationBase, _DeferredModel):
    """Catch all class for CreateTransformationMutationCreateTransformationBase"""
    typename: str = Field(alias='__typename', exclude=True)

class CreateTransformationMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_transformation: Annotated[CreateTransformationMutationCreateTransformationBaseAffineTransformation | CreateTransformationMutationCreateTransformationBaseByDimensionTransformation | CreateTransformationMutationCreateTransformationBaseIdentityTransformation | CreateTransformationMutationCreateTransformationBaseMapAxisTransformation | CreateTransformationMutationCreateTransformationBaseRotationTransformation | CreateTransformationMutationCreateTransformationBaseScaleTransformation | CreateTransformationMutationCreateTransformationBaseSequenceTransformation | CreateTransformationMutationCreateTransformationBaseTranslationTransformation | CreateTransformationMutationCreateTransformationBaseUnmappableTransformation, Field(discriminator='typename')] | CreateTransformationMutationCreateTransformationBaseCatchAll = Field(alias='createTransformation')
    'Create one edge of the coordinate graph, mapping an input coordinate system to an output one. This is where registration lives'

    class Arguments(_DeferredModel):
        input: CreateTransformationInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_TransformationPart, _fragment_Transformation, 'mutation CreateTransformation($input: CreateTransformationInput!) {\n  createTransformation(input: $input) {\n    ...Transformation\n    __typename\n  }\n}'))
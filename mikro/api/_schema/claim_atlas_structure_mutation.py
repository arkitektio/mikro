from mikro.traits import TransformationTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, ClassVar, Literal
from .base import _DeferredModel, _signature_only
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

class ClaimAtlasStructureInput(_DeferredModel):
    """State that a dataset lies within a structure, before any pixel alignment. Re-claiming replaces the dataset's claim in that atlas"""
    dataset: ID
    atlas: ID
    index: int = Field(description="The structure: a row of the atlas's structure table")
    name: str | None = Field(default=None, description='What to call the claim edge (the acronym); default the index')

    @_signature_only
    def __init__(self, *, dataset: 'IDCoercible', atlas: 'IDCoercible', index: 'int', name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ClaimAtlasStructureMutationClaimAtlasStructureBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseAffineTransformation(TransformationAffineTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseByDimensionTransformation(TransformationByDimensionTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseIdentityTransformation(TransformationIdentityTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseMapAxisTransformation(TransformationMapAxisTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseRotationTransformation(TransformationRotationTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseScaleTransformation(TransformationScaleTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseSequenceTransformation(TransformationSequenceTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseTranslationTransformation(TransformationTranslationTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseUnmappableTransformation(TransformationUnmappableTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseCatchAll(TransformationCatch, ClaimAtlasStructureMutationClaimAtlasStructureBase, _DeferredModel):
    """Catch all class for ClaimAtlasStructureMutationClaimAtlasStructureBase"""
    typename: str = Field(alias='__typename', exclude=True)

class ClaimAtlasStructureMutation(_DeferredModel):
    """ Region tier: a CONSTANT key from the dataset's space into the structure space."""
    claim_atlas_structure: Annotated[ClaimAtlasStructureMutationClaimAtlasStructureBaseAffineTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseByDimensionTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseIdentityTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseMapAxisTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseRotationTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseScaleTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseSequenceTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseTranslationTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseUnmappableTransformation, Field(discriminator='typename')] | ClaimAtlasStructureMutationClaimAtlasStructureBaseCatchAll = Field(alias='claimAtlasStructure')
    'Claim a dataset lies within an atlas structure (a row of its table): a CONSTANT key from its space into the structure space'

    class Arguments(_DeferredModel):
        input: ClaimAtlasStructureInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_TransformationPart, _fragment_Transformation, 'mutation ClaimAtlasStructure($input: ClaimAtlasStructureInput!) {\n  claimAtlasStructure(input: $input) {\n    ...Transformation\n    __typename\n  }\n}'))
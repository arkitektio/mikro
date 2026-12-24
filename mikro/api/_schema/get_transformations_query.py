from collections.abc import Iterable
from datetime import datetime
from mikro.traits import TransformationTrait
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, ClassVar, Literal
from .base import _DeferredModel, _signature_only
from .descriptor_constraint_input import DescriptorConstraintInput
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Transformation, _fragment_TransformationPart
from .enums import FrameRelation, Origin, PlacementValidity, TransformKindChoices
from .offset_pagination_input import OffsetPaginationInput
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

class TransformationFilter(_DeferredModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    kind: TransformKindChoices | None = None
    and_: 'TransformationFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'TransformationFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'TransformationFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    validity: PlacementValidity | None = Field(default=None, description="Filter by how much the edge's map is actually known, e.g. UNKNOWN to list every placement that is still an assumption")
    frame_relation: FrameRelation | None = Field(validation_alias=AliasChoices('frame_relation', 'frameRelation'), serialization_alias='frameRelation', default=None, description='Only edges that keep this: ACROSS lists every registration joining two specimens directly')
    origin: Origin | None = Field(default=None, description='Only derivation edges a function (COMPUTED) or a person (JUDGED) made')
    input: ID | None = Field(default=None, description='Filter by the coordinate system this transformation maps from')
    output: ID | None = Field(default=None, description='Filter by the coordinate system this transformation maps to')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, kind: 'TransformKindChoices | None'=None, and_: 'TransformationFilter | None'=None, or_: 'TransformationFilter | None'=None, not_: 'TransformationFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, validity: 'PlacementValidity | None'=None, frame_relation: 'FrameRelation | None'=None, origin: 'Origin | None'=None, input: 'IDCoercible | None'=None, output: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GetTransformationsQueryTransformationsBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class GetTransformationsQueryTransformationsBaseAffineTransformation(TransformationAffineTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseByDimensionTransformation(TransformationByDimensionTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseIdentityTransformation(TransformationIdentityTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseMapAxisTransformation(TransformationMapAxisTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseRotationTransformation(TransformationRotationTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseScaleTransformation(TransformationScaleTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseSequenceTransformation(TransformationSequenceTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseTranslationTransformation(TransformationTranslationTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseUnmappableTransformation(TransformationUnmappableTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseCatchAll(TransformationCatch, GetTransformationsQueryTransformationsBase, _DeferredModel):
    """Catch all class for GetTransformationsQueryTransformationsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetTransformationsQuery(_DeferredModel):
    """No documentation found for this operation."""
    transformations: tuple[Annotated[GetTransformationsQueryTransformationsBaseAffineTransformation | GetTransformationsQueryTransformationsBaseByDimensionTransformation | GetTransformationsQueryTransformationsBaseIdentityTransformation | GetTransformationsQueryTransformationsBaseMapAxisTransformation | GetTransformationsQueryTransformationsBaseRotationTransformation | GetTransformationsQueryTransformationsBaseScaleTransformation | GetTransformationsQueryTransformationsBaseSequenceTransformation | GetTransformationsQueryTransformationsBaseTranslationTransformation | GetTransformationsQueryTransformationsBaseUnmappableTransformation, Field(discriminator='typename')] | GetTransformationsQueryTransformationsBaseCatchAll, ...]
    'List transformations (the directed edges of the coordinate graph). Compose them client-side; the server never resolves a path to world, because the same dataset can sit in two scenes under two registrations'

    class Arguments(_DeferredModel):
        filters: TransformationFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_TransformationPart, _fragment_Transformation, 'query GetTransformations($filters: TransformationFilter, $pagination: OffsetPaginationInput) {\n  transformations(filters: $filters, pagination: $pagination) {\n    ...Transformation\n    __typename\n  }\n}'))
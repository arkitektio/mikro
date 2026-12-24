from collections.abc import Iterable
from datetime import datetime
from mikro.scalars import DerivationKey
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .annotation_collection import AnnotationCollection
from .base import _signature_only
from .descriptor_constraint_input import DescriptorConstraintInput
from .documents import _fragment_Annotation, _fragment_AnnotationCollection, _fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_CoordinateSystem
from .offset_pagination_input import OffsetPaginationInput
from .str_filter_lookup import StrFilterLookup

class AnnotationCollectionFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    key: DerivationKey | None = Field(default=None, description='Only what its app called this output (`mask`): the `key` it was created with. Roots carry `root`')
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'AnnotationCollectionFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'AnnotationCollectionFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'AnnotationCollectionFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple['DescriptorConstraintInput', ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    folder: ID | None = Field(default=None, description='Filter by the folder this annotation collection is filed in')
    folders: tuple[ID, ...] | None = Field(default=None, description='Filter by a list of folder IDs')
    scene: ID | None = Field(default=None, description='Filter by the scene this collection was minted for as its default drawing surface')
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None, description="Filter by the coordinate system the annotations are drawn in (the collection's own)")
    dataset: ID | None = Field(default=None, description='Filter by the dataset the shapes are drawn over, following the derivation edge')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, key: 'DerivationKey | None'=None, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'AnnotationCollectionFilter | None'=None, or_: 'AnnotationCollectionFilter | None'=None, not_: 'AnnotationCollectionFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, folder: 'IDCoercible | None'=None, folders: 'Iterable[IDCoercible] | None'=None, scene: 'IDCoercible | None'=None, coordinate_system: 'IDCoercible | None'=None, dataset: 'IDCoercible | None'=None, search: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GetAnnotationCollectionsQuery(BaseModel):
    """No documentation found for this operation."""
    annotation_collections: tuple[AnnotationCollection, ...] = Field(alias='annotationCollections')
    'List annotation collections (named sets of human-drawn shapes, each owning the coordinate system they are drawn in)'

    class Arguments(BaseModel):
        filters: AnnotationCollectionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_Annotation, _fragment_CoordinateSystem, _fragment_AnnotationCollection, 'query GetAnnotationCollections($filters: AnnotationCollectionFilter, $pagination: OffsetPaginationInput) {\n  annotationCollections(filters: $filters, pagination: $pagination) {\n    ...AnnotationCollection\n    __typename\n  }\n}'))
AnnotationCollectionFilter.model_rebuild()
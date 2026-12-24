from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .atlas import Atlas
from .base import _signature_only
from .descriptor_constraint_input import DescriptorConstraintInput
from .documents import _fragment_Atlas, _fragment_AtlasVolume, _fragment_Axis, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_TableDataset, _fragment_Transformation, _fragment_TransformationPart
from .offset_pagination_input import OffsetPaginationInput
from .str_filter_lookup import StrFilterLookup

class AtlasFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    id: ID | None = None
    reference: 'StrFilterLookup | None' = None
    key: 'StrFilterLookup | None' = None
    and_: 'AtlasFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'AtlasFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'AtlasFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple['DescriptorConstraintInput', ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    frame: ID | None = Field(default=None, description='Only atlases over this frame')
    species: ID | None = Field(default=None, description='Only atlases of this species (an entity kind)')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, id: 'IDCoercible | None'=None, reference: 'StrFilterLookup | None'=None, key: 'StrFilterLookup | None'=None, and_: 'AtlasFilter | None'=None, or_: 'AtlasFilter | None'=None, not_: 'AtlasFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, search: 'str | None'=None, frame: 'IDCoercible | None'=None, species: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ListAtlasesQuery(BaseModel):
    """No documentation found for this operation."""
    atlases: tuple[Atlas, ...]
    'List atlases: shared frames with their volumes and structure tables'

    class Arguments(BaseModel):
        filters: AtlasFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_Transformation, _fragment_AtlasVolume, _fragment_TableDataset, _fragment_Atlas, 'query ListAtlases($filters: AtlasFilter, $pagination: OffsetPaginationInput) {\n  atlases(filters: $filters, pagination: $pagination) {\n    ...Atlas\n    __typename\n  }\n}'))
AtlasFilter.model_rebuild()
from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .anchor_state import AnchorState
from .base import _signature_only
from .descriptor_constraint_input import DescriptorConstraintInput
from .documents import _fragment_AnchorState, _fragment_CtState, _fragment_DeviceState, _fragment_ElementConfig, _fragment_ElementState, _fragment_EmState, _fragment_Imaging, _fragment_LightPath, _fragment_MicroscopeState, _fragment_MrPulseTrain, _fragment_MrState, _fragment_Nominal, _fragment_NominalBasis, _fragment_PathPiece, _fragment_RigState
from .enums import AnchorSpoke
from .offset_pagination_input import OffsetPaginationInput

class CoordinateAnchorFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    dataset: 'IDFilterLookup | None' = None
    table: 'IDFilterLookup | None' = None
    sparse: 'IDFilterLookup | None' = None
    and_: 'CoordinateAnchorFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'CoordinateAnchorFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'CoordinateAnchorFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple['DescriptorConstraintInput', ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    spokes: tuple[AnchorSpoke, ...] | None = Field(default=None, description='Only anchors carrying at least one of these spokes, e.g. those that say how the data was acquired')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, dataset: 'IDFilterLookup | None'=None, table: 'IDFilterLookup | None'=None, sparse: 'IDFilterLookup | None'=None, and_: 'CoordinateAnchorFilter | None'=None, or_: 'CoordinateAnchorFilter | None'=None, not_: 'CoordinateAnchorFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, spokes: 'Iterable[AnchorSpoke] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class IDFilterLookup(BaseModel):
    """No documentation"""
    exact: ID | None = None
    i_exact: ID | None = Field(validation_alias=AliasChoices('i_exact', 'iExact'), serialization_alias='iExact', default=None)
    contains: ID | None = None
    i_contains: ID | None = Field(validation_alias=AliasChoices('i_contains', 'iContains'), serialization_alias='iContains', default=None)
    in_list: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('in_list', 'inList'), serialization_alias='inList', default=None)
    gt: ID | None = None
    gte: ID | None = None
    lt: ID | None = None
    lte: ID | None = None
    starts_with: ID | None = Field(validation_alias=AliasChoices('starts_with', 'startsWith'), serialization_alias='startsWith', default=None)
    i_starts_with: ID | None = Field(validation_alias=AliasChoices('i_starts_with', 'iStartsWith'), serialization_alias='iStartsWith', default=None)
    ends_with: ID | None = Field(validation_alias=AliasChoices('ends_with', 'endsWith'), serialization_alias='endsWith', default=None)
    i_ends_with: ID | None = Field(validation_alias=AliasChoices('i_ends_with', 'iEndsWith'), serialization_alias='iEndsWith', default=None)
    range: tuple[ID, ...] | None = None
    is_null: bool | None = Field(validation_alias=AliasChoices('is_null', 'isNull'), serialization_alias='isNull', default=None)
    regex: str | None = None
    i_regex: str | None = Field(validation_alias=AliasChoices('i_regex', 'iRegex'), serialization_alias='iRegex', default=None)

    @_signature_only
    def __init__(self, *, exact: 'IDCoercible | None'=None, i_exact: 'IDCoercible | None'=None, contains: 'IDCoercible | None'=None, i_contains: 'IDCoercible | None'=None, in_list: 'Iterable[IDCoercible] | None'=None, gt: 'IDCoercible | None'=None, gte: 'IDCoercible | None'=None, lt: 'IDCoercible | None'=None, lte: 'IDCoercible | None'=None, starts_with: 'IDCoercible | None'=None, i_starts_with: 'IDCoercible | None'=None, ends_with: 'IDCoercible | None'=None, i_ends_with: 'IDCoercible | None'=None, range: 'Iterable[IDCoercible] | None'=None, is_null: 'bool | None'=None, regex: 'str | None'=None, i_regex: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GetAnchorStatesQuery(BaseModel):
    """ The anchors of a container (`filters: {dataset: {exact: id}}`) with their instrument state."""
    coordinate_anchors: tuple[AnchorState, ...] = Field(alias='coordinateAnchors')
    'List coordinate anchors (the hubs pinning metadata spokes to coordinates of an array, table or sparse dataset)'

    class Arguments(BaseModel):
        filters: CoordinateAnchorFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_ElementConfig, _fragment_Nominal, _fragment_DeviceState, _fragment_ElementState, _fragment_MrPulseTrain, _fragment_PathPiece, _fragment_CtState, _fragment_EmState, _fragment_Imaging, _fragment_LightPath, _fragment_MicroscopeState, _fragment_MrState, _fragment_RigState, _fragment_AnchorState, 'query GetAnchorStates($filters: CoordinateAnchorFilter, $pagination: OffsetPaginationInput) {\n  coordinateAnchors(filters: $filters, pagination: $pagination) {\n    ...AnchorState\n    __typename\n  }\n}'))
CoordinateAnchorFilter.model_rebuild()
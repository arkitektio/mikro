from collections.abc import Iterable
from datetime import datetime
from mikro.scalars import DerivationKey
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .descriptor_constraint_input import DescriptorConstraintInput
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_TableDataset, _fragment_Transformation, _fragment_TransformationPart
from .enums import ColumnRole, TableDatasetSpec
from .measured_from_input import MeasuredFromInput
from .offset_pagination_input import OffsetPaginationInput
from .read_filter_input import ReadFilterInput
from .str_filter_lookup import StrFilterLookup
from .table_dataset import TableDataset
from .task_call_filter import TaskCallFilter

class TableDatasetFilter(_DeferredModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    key: DerivationKey | None = Field(default=None, description='Only what its app called this output (`mask`): the `key` it was created with. Roots carry `root`')
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring) or by the meaning of the query against name and description. Ranked: an exact match, then a prefix, then other textual matches by trigram similarity, then by meaning; an explicit `ordering` replaces that ranking')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    created_through_task: str | None = Field(validation_alias=AliasChoices('created_through_task', 'createdThroughTask'), serialization_alias='createdThroughTask', default=None, description='Filter by the rekuest task id the item was created through')
    created_through: ID | None = Field(validation_alias=AliasChoices('created_through', 'createdThrough'), serialization_alias='createdThrough', default=None, description='Filter by the database ID of the task the item was created through (the `createdThrough { id }` field)')
    made_by: 'TaskCallFilter | None' = Field(validation_alias=AliasChoices('made_by', 'madeBy'), serialization_alias='madeBy', default=None, description='Filter by what was called to make the item: the action, and the args it ran with')
    assigned_by: ID | None = Field(validation_alias=AliasChoices('assigned_by', 'assignedBy'), serialization_alias='assignedBy', default=None, description='Filter by the sub of the user that assigned the creating task')
    created_through_by: ID | None = Field(validation_alias=AliasChoices('created_through_by', 'createdThroughBy'), serialization_alias='createdThroughBy', default=None, description='Filter by the database ID of the user that assigned the creating task (the `createdThroughBy { id }` field)')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: StrFilterLookup | None = None
    description: StrFilterLookup | None = None
    and_: 'TableDatasetFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'TableDatasetFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'TableDatasetFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    measured_from: MeasuredFromInput | None = Field(validation_alias=AliasChoices('measured_from', 'measuredFrom'), serialization_alias='measuredFrom', default=None, description='The tables measured from this data (its MEASURED derivation edges), and by default from what was made from it')
    read: ReadFilterInput | None = Field(default=None, description='Only what was recorded like this, by its `recording`: some read of it for which all of this is true. `read: {parts: [{kind: LASER, wavelength: {min: "556 nm", max: "566 nm"}}, {kind: OBJECTIVE, numericalAperture: {min: 1.3}}]}` for a 561 nm laser through a high aperture. What nobody recorded is not found')
    folder: ID | None = Field(default=None, description='Filter by the folder this table dataset is filed in')
    folders: tuple[ID, ...] | None = Field(default=None, description='Filter by a list of folder IDs')
    has_source_file: bool | None = Field(validation_alias=AliasChoices('has_source_file', 'hasSourceFile'), serialization_alias='hasSourceFile', default=None, description='Filter by whether the table was converted out of a file: true for the tables a converter read from an upload, false for those written straight in')
    dataset: ID | None = Field(default=None, description='Filter by the dataset the table was computed from, following its derivation edge')
    keyed_by: ID | None = Field(validation_alias=AliasChoices('keyed_by', 'keyedBy'), serialization_alias='keyedBy', default=None, description='Filter to the tables this dataset keys: a label mask whose pixel values are their row ids (a DATASET identification at creation). Not `dataset`, which follows derivation edges')
    spec: tuple[TableDatasetSpec, ...] | None = Field(default=None, description='Filter to tables satisfying every one of these specs, e.g. [POINTS_3D, TRACKED] for 3D tracks, or [SERIES] for a value against a single measured coordinate, which a chart draws without an axis to choose. Materialized at creation from the declared columns: one placement member (by how many SPACE coordinate columns the table has) plus a modifier per declared fact. Declared, not measured -- TIMED says a TIME coordinate column exists. Two placement members together match nothing. `hasColumnRole` is the raw form')
    has_column_role: ColumnRole | None = Field(validation_alias=AliasChoices('has_column_role', 'hasColumnRole'), serialization_alias='hasColumnRole', default=None, description='Filter to tables that declare a column of this role, e.g. TRACK_ID')
    placeable_in: ID | None = Field(validation_alias=AliasChoices('placeable_in', 'placeableIn'), serialization_alias='placeableIn', default=None, description='Filter to table datasets placeable into this coordinate system: those whose own coordinate system reaches it across steps that compose into one affine map, walking the transformation edges. Takes a *space*, not a scene -- pass `scene.worldCoordinateSystem.id` to ask it of a scene')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, key: 'DerivationKey | None'=None, ids: 'Iterable[IDCoercible] | None'=None, search: 'str | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, created_through_task: 'str | None'=None, created_through: 'IDCoercible | None'=None, made_by: 'TaskCallFilter | None'=None, assigned_by: 'IDCoercible | None'=None, created_through_by: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, description: 'StrFilterLookup | None'=None, and_: 'TableDatasetFilter | None'=None, or_: 'TableDatasetFilter | None'=None, not_: 'TableDatasetFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, measured_from: 'MeasuredFromInput | None'=None, read: 'ReadFilterInput | None'=None, folder: 'IDCoercible | None'=None, folders: 'Iterable[IDCoercible] | None'=None, has_source_file: 'bool | None'=None, dataset: 'IDCoercible | None'=None, keyed_by: 'IDCoercible | None'=None, spec: 'Iterable[TableDatasetSpec] | None'=None, has_column_role: 'ColumnRole | None'=None, placeable_in: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GetTableDatasetsQuery(_DeferredModel):
    """No documentation found for this operation."""
    table_datasets: tuple[TableDataset, ...] = Field(alias='tableDatasets')
    'List table datasets (Parquet-backed tables of scientific records: measurements, localizations, expression levels)'

    class Arguments(_DeferredModel):
        filters: TableDatasetFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_Transformation, _fragment_TableDataset, 'query GetTableDatasets($filters: TableDatasetFilter, $pagination: OffsetPaginationInput) {\n  tableDatasets(filters: $filters, pagination: $pagination) {\n    ...TableDataset\n    __typename\n  }\n}'))
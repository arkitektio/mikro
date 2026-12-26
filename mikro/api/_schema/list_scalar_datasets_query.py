from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .descriptor_constraint_input import DescriptorConstraintInput
from .documents import _fragment_ScalarDataset
from .enums import Origin
from .measured_from_input import MeasuredFromInput
from .offset_pagination_input import OffsetPaginationInput
from .scalar_dataset import ScalarDataset
from .str_filter_lookup import StrFilterLookup
from .task_call_filter import TaskCallFilter

class ScalarDatasetFilter(_DeferredModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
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
    key: 'StrFilterLookup | None' = None
    code: 'StrFilterLookup | None' = None
    and_: 'ScalarDatasetFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'ScalarDatasetFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'ScalarDatasetFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    current: bool | None = Field(default=None, description='Only the heads: scalars no correction supersedes (default: every scalar)')
    origin: Origin | None = Field(default=None, description='Only scalars a person judged (JUDGED: `judgedFrom`) or not (COMPUTED)')
    derived_from: 'ScalarSourceInput | None' = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None, description='The scalars computed from this node, one hop: their edge lands in one of its spaces, or names the shape')
    measured_from: MeasuredFromInput | None = Field(validation_alias=AliasChoices('measured_from', 'measuredFrom'), serialization_alias='measuredFrom', default=None, description='The scalars measured from this data (its MEASURED derivation edges), and by default from what was made from it')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, search: 'str | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, created_through_task: 'str | None'=None, created_through: 'IDCoercible | None'=None, made_by: 'TaskCallFilter | None'=None, assigned_by: 'IDCoercible | None'=None, created_through_by: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, key: 'StrFilterLookup | None'=None, code: 'StrFilterLookup | None'=None, and_: 'ScalarDatasetFilter | None'=None, or_: 'ScalarDatasetFilter | None'=None, not_: 'ScalarDatasetFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, current: 'bool | None'=None, origin: 'Origin | None'=None, derived_from: 'ScalarSourceInput | None'=None, measured_from: 'MeasuredFromInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScalarSourceInput(_DeferredModel):
    """A lineage node: what a scalar was derived from"""
    kind: str = Field(description='Its lineage kind: dataset, tabledataset, sparsedataset, meshcollection, networkcollection, annotationcollection, fixture or annotation')
    id: ID = Field(description='Its ID')

    @_signature_only
    def __init__(self, *, kind: 'str', id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ListScalarDatasetsQuery(_DeferredModel):
    """No documentation found for this operation."""
    scalar_datasets: tuple[ScalarDataset, ...] = Field(alias='scalarDatasets')
    'List scalar datasets: single values (a quantity or a code), each derived from what it was computed from'

    class Arguments(_DeferredModel):
        filters: ScalarDatasetFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_ScalarDataset, 'query ListScalarDatasets($filters: ScalarDatasetFilter, $pagination: OffsetPaginationInput) {\n  scalarDatasets(filters: $filters, pagination: $pagination) {\n    ...ScalarDataset\n    __typename\n  }\n}'))
from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_MediaStore, _fragment_Scene, _fragment_SceneSnapshot
from .offset_pagination_input import OffsetPaginationInput
from .scene_snapshot import SceneSnapshot
from .str_filter_lookup import StrFilterLookup
from .task_call_filter import TaskCallFilter

class SceneSnapshotFilter(_DeferredModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    pinned: bool | None = Field(default=None, description='Filter by whether the current user has pinned the item')
    created_through_task: str | None = Field(validation_alias=AliasChoices('created_through_task', 'createdThroughTask'), serialization_alias='createdThroughTask', default=None, description='Filter by the rekuest task id the item was created through')
    created_through: ID | None = Field(validation_alias=AliasChoices('created_through', 'createdThrough'), serialization_alias='createdThrough', default=None, description='Filter by the database ID of the task the item was created through (the `createdThrough { id }` field)')
    made_by: 'TaskCallFilter | None' = Field(validation_alias=AliasChoices('made_by', 'madeBy'), serialization_alias='madeBy', default=None, description='Filter by what was called to make the item: the action, and the args it ran with')
    assigned_by: ID | None = Field(validation_alias=AliasChoices('assigned_by', 'assignedBy'), serialization_alias='assignedBy', default=None, description='Filter by the sub of the user that assigned the creating task')
    created_through_by: ID | None = Field(validation_alias=AliasChoices('created_through_by', 'createdThroughBy'), serialization_alias='createdThroughBy', default=None, description='Filter by the database ID of the user that assigned the creating task (the `createdThroughBy { id }` field)')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'SceneSnapshotFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'SceneSnapshotFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'SceneSnapshotFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    scene: ID | None = Field(default=None, description='Filter by the scene this snapshot is a picture of')
    scenes: tuple[ID, ...] | None = Field(default=None, description='Filter by a list of scenes (fetch the tiles for a set of scenes in one query, the way a picker does)')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, search: 'str | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, pinned: 'bool | None'=None, created_through_task: 'str | None'=None, created_through: 'IDCoercible | None'=None, made_by: 'TaskCallFilter | None'=None, assigned_by: 'IDCoercible | None'=None, created_through_by: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'SceneSnapshotFilter | None'=None, or_: 'SceneSnapshotFilter | None'=None, not_: 'SceneSnapshotFilter | None'=None, distinct: 'bool | None'=None, scene: 'IDCoercible | None'=None, scenes: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GetSceneSnapshotsQuery(_DeferredModel):
    """No documentation found for this operation."""
    scene_snapshots: tuple[SceneSnapshot, ...] = Field(alias='sceneSnapshots')
    'List scene snapshots (pre-rendered pictures of a composition, for previewing it without compositing the layers)'

    class Arguments(_DeferredModel):
        filters: SceneSnapshotFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_MediaStore, _fragment_Scene, _fragment_SceneSnapshot, 'query GetSceneSnapshots($filters: SceneSnapshotFilter, $pagination: OffsetPaginationInput) {\n  sceneSnapshots(filters: $filters, pagination: $pagination) {\n    ...SceneSnapshot\n    __typename\n  }\n}'))
from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .axis_constraint_input import AxisConstraintInput
from .base import _DeferredModel, _signature_only
from .channel_input import ChannelInput
from .documents import _fragment_RootNode
from .entity_filter import EntityFilter
from .enums import ArrayDatasetSpec, LineageNodeKind
from .lineage_step_input import LineageStepInput
from .offset_pagination_input import OffsetPaginationInput
from .read_filter_input import ReadFilterInput
from .root_node import RootNode

class MeasuredRootFilter(_DeferredModel):
    """What narrows `measuredRoots`: `roots`' filter, and what the data is about. A field left out does not narrow"""
    owner: ID | None = Field(default=None, description='Only what this user created, by their subject ID. Kinds that record no creator drop out')
    collaboration: ID | None = Field(default=None, description='Only what is in this collaboration, by its key: put in, or part of what was -- what `inCollaboration` lists. A file counts when it, or a series converted out of it, is in it')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Only what was created at or after this moment')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Only what was created at or before this moment')
    acquired_after: datetime | None = Field(validation_alias=AliasChoices('acquired_after', 'acquiredAfter'), serialization_alias='acquiredAfter', default=None, description='Only what was acquired, at least in part, at or after this moment -- the same overlap as `ArrayDatasetFilter.acquiredAfter`. A file is judged by the series converted out of it; kinds with no acquisition time drop out')
    acquired_before: datetime | None = Field(validation_alias=AliasChoices('acquired_before', 'acquiredBefore'), serialization_alias='acquiredBefore', default=None, description='Only what was acquired, at least in part, at or before this moment -- the same overlap as `ArrayDatasetFilter.acquiredBefore`. A file is judged by the series converted out of it; kinds with no acquisition time drop out')
    search: str | None = Field(default=None, description='Only what is named with this text, anywhere in the name, ignoring case, or (array and table datasets) whose name and description mean something close to it. A file also matches by the name of a series converted out of it. An unnamed mesh or network collection never matches. Ranked instead of newest first: an exact match, then a prefix, then other textual matches by trigram similarity, then by meaning')
    app: str | None = Field(default=None, description="Only what was made with this app (its identifier, e.g. 'openuc'): through one of its clients, by a task or not, as the creation's provenance record names it -- the app `lineage` names on a node")
    derived: tuple[LineageStepInput, ...] | None = Field(default=None, description='Only roots something was made from along these steps, in order: what `derivedLineage` would find from the root, walked 8 hops deep. Each root is walked until its first match, so a selective path over many roots costs a walk per root')
    spec: tuple[ArrayDatasetSpec, ...] | None = Field(default=None, description='Only data satisfying every one of these specs, as `ArrayDatasetFilter.spec` reads them, e.g. [VOLUME, TIMESERIES]. A file is judged by the series converted out of it, and matches only when one series meets both this and the acquisition window; kinds that are not array data drop out')
    axes: tuple[AxisConstraintInput, ...] | None = Field(default=None, description='Only array data whose axes match every one of these, as `ArrayDatasetFilter.axes` reads them: [{type: SPACE, size: {gte: 512}, count: {gte: 2}}]. A file is judged by the series converted out of it, as for `spec`; kinds that are not array data drop out')
    read: 'ReadFilterInput | None' = Field(default=None, description='Only what was recorded like this, as `ArrayDatasetFilter.read` and `TableDatasetFilter.read` read it. A file is judged by the series converted out of it, as for `spec`. Array and table datasets answer; the other kinds drop out, and so does what nobody recorded')
    about: EntityFilter | None = Field(default=None, description="Only data measuring an entity matching this, as `measuredArrayDatasets`' `about` reads it. A file is judged by the series converted out of it, and matches only when one series meets this with `spec` and the acquisition window; kinds that are not array data drop out")
    channel: ChannelInput | None = Field(default=None, description="Only data with a channel known to show `shows` and/or detect `fluorophore`, as `measuredArrayDatasets`' `channel` reads it. A file is judged by the series converted out of it, like `about`")

    @_signature_only
    def __init__(self, *, owner: 'IDCoercible | None'=None, collaboration: 'IDCoercible | None'=None, created_after: 'datetime | None'=None, created_before: 'datetime | None'=None, acquired_after: 'datetime | None'=None, acquired_before: 'datetime | None'=None, search: 'str | None'=None, app: 'str | None'=None, derived: 'Iterable[LineageStepInput] | None'=None, spec: 'Iterable[ArrayDatasetSpec] | None'=None, axes: 'Iterable[AxisConstraintInput] | None'=None, read: 'ReadFilterInput | None'=None, about: 'EntityFilter | None'=None, channel: 'ChannelInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ListMeasuredRootsQuery(_DeferredModel):
    """ `roots`, narrowed also by what the data is about (`about`) and what a channel shows (`channel`)."""
    measured_roots: tuple[RootNode, ...] = Field(alias='measuredRoots')
    '`roots`, narrowed also by what the data is about: `filters.about` takes an entity filter (what the sample underwent, what was applied to it, where it is stored), `filters.channel` what a channel shows or detects. Only array data answers either -- a file by the series converted out of it -- so other kinds drop out while one is set'

    class Arguments(_DeferredModel):
        kinds: list[LineageNodeKind] | None = Field(default=None)
        filters: MeasuredRootFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_RootNode, 'query ListMeasuredRoots($kinds: [LineageNodeKind!], $filters: MeasuredRootFilter, $pagination: OffsetPaginationInput) {\n  measuredRoots(kinds: $kinds, filters: $filters, pagination: $pagination) {\n    ...RootNode\n    __typename\n  }\n}'))
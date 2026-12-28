from collections.abc import Iterable
from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_ReadoutCandidate, _fragment_ReadoutCellPlan, _fragment_ReadoutMeasure, _fragment_ReadoutPage, _fragment_ReadoutPath, _fragment_ReadoutRowPlan
from .enums import LineageNodeKind, ReadoutAggregate
from .readout_measure import ReadoutMeasure
from .readout_measure_input import ReadoutMeasureInput
from .readout_path import ReadoutPath
from .readout_path_input import ReadoutPathInput

class ReadoutDraftInput(_DeferredModel):
    """Readout rules nobody saved, to read before saving: its rows (a slot's members, down `path`) and its measures"""
    slot: str | None = None
    measures: tuple['ReadoutMeasureInput', ...]
    path: 'ReadoutPathInput | None' = None
    computed_only: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('computed_only', 'computedOnly'), serialization_alias='computedOnly', default=None, description='Leave out every value, table and mark a person judged or that was made from something judged, however far up. The cells and rows say how many were')
    'Leave out every value, table and mark a person judged or that was made from something judged, however far up. The cells and rows say how many were\nDefault: False'

    @_signature_only
    def __init__(self, *, slot: 'str | None'=None, measures: 'Iterable[ReadoutMeasureInput]', path: 'ReadoutPathInput | None'=None, computed_only: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReadoutCandidateEvent(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/event']] = '@mikro/event'
    typename: Literal['Event'] = Field(alias='__typename', default='Event', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class ReadoutCandidateTrail(_DeferredModel):
    """One node on the way down a row's path"""
    typename: Literal['ReadoutTrailNode'] = Field(alias='__typename', default='ReadoutTrailNode', exclude=True)
    kind: LineageNodeKind
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ReadoutCandidate(MikroFetchable, _DeferredModel):
    """A table a row's path ends at, and the way to it: the measured data first, the table last"""
    typename: Literal['ReadoutCandidate'] = Field(alias='__typename', default='ReadoutCandidate', exclude=True)
    id: ID
    "The table's id"
    name: str
    "The table's name; to a reader blind to the project, `Table n`"
    app: str | None = Field(default=None)
    'The app it was made with; none to a blind reader'
    version: str | None = Field(default=None)
    "That app's release"
    created_at: datetime = Field(alias='createdAt')
    event: ReadoutCandidateEvent | None = Field(default=None)
    'The measurement the data was taken in; none to a blind reader'
    trail: tuple[ReadoutCandidateTrail, ...]
    'The way down, the measured data first; unnamed to a blind reader'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ReadoutCandidate
        name = 'ReadoutCandidate'
        type = 'ReadoutCandidate'

class ReadoutRowPlanColumns(_DeferredModel):
    """One TABLE column in a member's plan: result columns `v{index}` (DOUBLE) and `c{index}` (its text)"""
    typename: Literal['ReadoutPlanColumn'] = Field(alias='__typename', default='ReadoutPlanColumn', exclude=True)
    measure: str
    "The measure's key"
    column: str
    "The table's column"
    factor: float
    '`v * factor` is the value in `unit`'
    unit: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class ReadoutRowPlan(MikroFetchable, _DeferredModel):
    """What a client runs for a member's TABLE columns: `sql` over the table's Parquet, its URL the one parameter. One result row per row of the table -- `k` its key, then `v{i}`, `c{i}` -- and each is a row of the readout, the member's own values repeated"""
    typename: Literal['ReadoutRowPlan'] = Field(alias='__typename', default='ReadoutRowPlan', exclude=True)
    found: ReadoutCandidate
    store: ID
    "The table's Parquet store, for an access grant"
    sql: str
    columns: tuple[ReadoutRowPlanColumns, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_ReadoutCandidate, _fragment_ReadoutRowPlan))
        name = 'ReadoutRowPlan'
        type = 'ReadoutRowPlan'

class ReadoutCellPlan(MikroFetchable, _DeferredModel):
    """What a client runs for one member's TABLE column down its own path: `sql` over the table's Parquet, its URL the one parameter; one result row, `v0` the value (`v0 * factor` in `unit`), `c0` its text, `n` the rows read"""
    typename: Literal['ReadoutCellPlan'] = Field(alias='__typename', default='ReadoutCellPlan', exclude=True)
    found: ReadoutCandidate
    store: ID
    sql: str
    column: str
    factor: float
    unit: str | None = Field(default=None)
    aggregate: ReadoutAggregate
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_ReadoutCandidate, _fragment_ReadoutCellPlan))
        name = 'ReadoutCellPlan'
        type = 'ReadoutCellPlan'

class ReadoutPageReadout(_DeferredModel):
    """One version of a project's readout: its rows (a slot's members) and its measures. Values are read, never stored"""
    typename: Literal['ProjectReadout'] = Field(alias='__typename', default='ProjectReadout', exclude=True)
    id: ID
    version: int
    slot: str | None = Field(default=None)
    measures: tuple[ReadoutMeasure, ...]
    path: ReadoutPath | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class ReadoutPageRowsEntityKind(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ReadoutPageRowsEntity(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    kind: ReadoutPageRowsEntityKind
    model_config = ConfigDict(frozen=True)

class ReadoutPageRowsCells(_DeferredModel):
    """One measure's value for one row, with what is wrong with it"""
    typename: Literal['ReadoutCell'] = Field(alias='__typename', default='ReadoutCell', exclude=True)
    measure: str
    "The measure's key"
    value: float | None = Field(default=None)
    'Its number, in `unit`'
    unit: str | None = Field(default=None)
    code: str | None = Field(default=None)
    'Its code, where it is one'
    count: int
    'How many values were found'
    warnings: tuple[str, ...]
    'Why it has no value or one to doubt: several where it takes one, a unit that does not convert, outside the plausible range'
    plan: ReadoutCellPlan | None = Field(default=None)
    '(A TABLE column down its own path) What the client runs for its value'
    model_config = ConfigDict(frozen=True)

class ReadoutPageRows(_DeferredModel):
    """One member of a readout and its values; a TABLE cell stays empty until the client runs the row's plan"""
    typename: Literal['ReadoutRow'] = Field(alias='__typename', default='ReadoutRow', exclude=True)
    entity: ReadoutPageRowsEntity
    groups: tuple[str, ...]
    'The groups it fell in'
    cells: tuple[ReadoutPageRowsCells, ...]
    plan: ReadoutRowPlan | None = Field(default=None)
    '(A path) What the client runs for the TABLE columns'
    candidates: tuple[ReadoutCandidate, ...]
    '(A path) Every table its path ends at, oldest first, the planned one included'
    warnings: tuple[str, ...]
    '(A path) Why it reads no table, or one to doubt'
    model_config = ConfigDict(frozen=True)

class ReadoutPage(MikroFetchable, _DeferredModel):
    """A project's readout read now: one row per member, one cell per measure. Paged by entity id, as an export reads it"""
    typename: Literal['ReadoutTable'] = Field(alias='__typename', default='ReadoutTable', exclude=True)
    total: int
    'How many members it reads in all'
    coded: bool
    'Whether you are blind to the project: its members come coded and in code order, without groups, and columns reading what the blinding hides come withheld; the values stay'
    measures: tuple[ReadoutMeasure, ...]
    "The measures read, in column order: the version's, or the draft's as checked"
    path: ReadoutPath | None = Field(default=None)
    'The row path read'
    readout: ReadoutPageReadout | None = Field(default=None)
    'The version read; none when the project has no readout yet, or a draft was read'
    rows: tuple[ReadoutPageRows, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_ReadoutCandidate, _fragment_ReadoutCellPlan, _fragment_ReadoutMeasure, _fragment_ReadoutPath, _fragment_ReadoutRowPlan, _fragment_ReadoutPage))
        name = 'ReadoutPage'
        type = 'ReadoutTable'

class ReadoutTableQuery(_DeferredModel):
    """ A project's readout read now, a page at a time: `after` the last entity of the page before, at one `version`."""
    readout_table: ReadoutPage = Field(alias='readoutTable')
    "A project's readout read now: one row per member (a slot's), one value per measure, with warnings where a value is missing or doubtful; TABLE columns come as each member's plan, whose rows are the table's rows. Values are worked out on every read; a blinded user reads it coded. Paged by member"

    class Arguments(_DeferredModel):
        project: ID
        version: int | None = Field(default=None)
        after: ID | None = Field(default=None)
        limit: int | None = Field(default=None)
        draft: ReadoutDraftInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_ReadoutCandidate, _fragment_ReadoutCellPlan, _fragment_ReadoutMeasure, _fragment_ReadoutPath, _fragment_ReadoutRowPlan, _fragment_ReadoutPage, 'query ReadoutTable($project: ID!, $version: Int, $after: ID, $limit: Int, $draft: ReadoutDraftInput) {\n  readoutTable(\n    project: $project\n    version: $version\n    after: $after\n    limit: $limit\n    draft: $draft\n  ) {\n    ...ReadoutPage\n    __typename\n  }\n}'))
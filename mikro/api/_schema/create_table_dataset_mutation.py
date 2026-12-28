from collections.abc import Iterable
from datetime import datetime
from mikro.scalars import ParquetCoercible, ParquetLike
from mikro.traits import CreateTableDatasetTrait
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .block_input import RecordingBlockInput
from .claim_input import ClaimInput
from .column_input import ColumnInput
from .coordinate_anchor_input import CoordinateAnchorInput
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_TableDataset, _fragment_Transformation, _fragment_TransformationPart
from .recorded_with_input import RecordedWithInput
from .source_file_input import SourceFileInput
from .table_dataset import TableDataset

class CreateTableDatasetInput(CreateTableDatasetTrait, _DeferredModel):
    """Input for creating a table dataset from a Parquet store. A column is declared ONCE, in `columns`: a non-null `axisType` makes it an axis of the coordinate system the table owns, and the axis-typed columns, in list (= file) order, are the space -- there is no separate axes list, because a table's axes are named columns and every consumer addresses them by name. Declare no axis-typed columns for a pure measurement table (its rows enumerate objects, its space is a synthetic `object` axis, and its lineage edge is UNMAPPABLE)"""
    recorded_with: 'RecordedWithInput | None' = Field(validation_alias=AliasChoices('recorded_with', 'recordedWith'), serialization_alias='recordedWith', default=None)
    recording: 'RecordingBlockInput | None' = None
    started_at: datetime | None = Field(validation_alias=AliasChoices('started_at', 'startedAt'), serialization_alias='startedAt', default=None)
    ended_at: datetime | None = Field(validation_alias=AliasChoices('ended_at', 'endedAt'), serialization_alias='endedAt', default=None)
    stated: tuple[ClaimInput, ...] | None = None
    name: str
    data: ParquetLike
    columns: Annotated[tuple[ColumnInput, ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = None
    'Default: []'
    description: str | None = None
    folder: ID | None = None
    source_files: tuple['SourceFileInput', ...] | None = Field(validation_alias=AliasChoices('source_files', 'sourceFiles'), serialization_alias='sourceFiles', default=None)
    anchors: tuple[CoordinateAnchorInput, ...] | None = None

    @_signature_only
    def __init__(self, *, recorded_with: 'RecordedWithInput | None'=None, recording: 'RecordingBlockInput | None'=None, started_at: 'datetime | None'=None, ended_at: 'datetime | None'=None, stated: 'Iterable[ClaimInput] | None'=None, name: 'str', data: 'ParquetCoercible', columns: 'Iterable[ColumnInput]'=..., description: 'str | None'=None, folder: 'IDCoercible | None'=None, source_files: 'Iterable[SourceFileInput] | None'=None, anchors: 'Iterable[CoordinateAnchorInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateTableDatasetMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_table_dataset: TableDataset = Field(alias='createTableDataset')
    'Create a table dataset from a Parquet store. Its declared coordinate columns become the axes of a coordinate system it owns, which lets a localization table be placed in a scene; a table with no coordinate columns is a measurement table whose rows enumerate objects and whose lineage edge is UNMAPPABLE'

    class Arguments(_DeferredModel):
        input: CreateTableDatasetInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_Transformation, _fragment_TableDataset, 'mutation CreateTableDataset($input: CreateTableDatasetInput!) {\n  createTableDataset(input: $input) {\n    ...TableDataset\n    __typename\n  }\n}'))
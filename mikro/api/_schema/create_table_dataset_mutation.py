from collections.abc import Iterable
from mikro.scalars import ParquetCoercible, ParquetLike
from mikro.traits import CreateTableDatasetTrait
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _signature_only
from .column_input import ColumnInput
from .coordinate_anchor_input import CoordinateAnchorInput
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_TableDataset, _fragment_Transformation, _fragment_TransformationPart
from .source_file_input import SourceFileInput
from .table_dataset import TableDataset

class CreateTableDatasetInput(CreateTableDatasetTrait, BaseModel):
    """Input for creating a table dataset from a Parquet store. A column is declared ONCE, in `columns`: a non-null `axisType` makes it an axis of the coordinate system the table owns, and the axis-typed columns, in list (= file) order, are the space -- there is no separate axes list, because a table's axes are named columns and every consumer addresses them by name. Declare no axis-typed columns for a pure measurement table (its rows enumerate objects, its space is a synthetic `object` axis, and its lineage edge is UNMAPPABLE)"""
    name: str
    data: ParquetLike
    columns: Annotated[tuple[ColumnInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    description: str | None = None
    folder: ID | None = None
    source_files: tuple['SourceFileInput', ...] | None = Field(validation_alias=AliasChoices('source_files', 'sourceFiles'), serialization_alias='sourceFiles', default=None)
    anchors: tuple[CoordinateAnchorInput, ...] | None = None

    @_signature_only
    def __init__(self, *, name: 'str', data: 'ParquetCoercible', columns: 'Iterable[ColumnInput] | None'=None, description: 'str | None'=None, folder: 'IDCoercible | None'=None, source_files: 'Iterable[SourceFileInput] | None'=None, anchors: 'Iterable[CoordinateAnchorInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateTableDatasetMutation(BaseModel):
    """No documentation found for this operation."""
    create_table_dataset: TableDataset = Field(alias='createTableDataset')
    'Create a table dataset from a Parquet store. Its declared coordinate columns become the axes of a coordinate system it owns, which lets a localization table be placed in a scene; a table with no coordinate columns is a measurement table whose rows enumerate objects and whose lineage edge is UNMAPPABLE'

    class Arguments(BaseModel):
        input: CreateTableDatasetInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_ParquetStore, _fragment_Transformation, _fragment_TableDataset, 'mutation CreateTableDataset($input: CreateTableDatasetInput!) {\n  createTableDataset(input: $input) {\n    ...TableDataset\n    __typename\n  }\n}'))
CreateTableDatasetInput.model_rebuild()
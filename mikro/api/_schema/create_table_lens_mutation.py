from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_TableLens, _fragment_Window
from .table_lens import TableLens
from .window_input import WindowInput

class CreateTableLensInput(BaseModel):
    """Input for the lens making a selection over a table dataset, by windows on its columns: a coordinate column bounds a region of space, a numeric measurement column is a gate (`area >= 50`) -- the rows whose value lies in the window"""
    table_dataset: ID | None = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset', default=None, description='The table dataset to select over. Exactly one of this and `lens`')
    lens: ID | None = Field(default=None, description="A lens over the table dataset to select within, in place of the container: the windows then intersect with its own, and the result is the table dataset's lens for what that keeps")
    windows: tuple['WindowInput', ...] | None = Field(default=None, description="Windows, one per axis to restrict, each keeping the positions whose value lies between its min and its max (an omitted side is open). Omit for everything: the table dataset's whole lens, or the lens cut from")

    @_signature_only
    def __init__(self, *, table_dataset: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, windows: 'Iterable[WindowInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateTableLensMutation(BaseModel):
    """No documentation found for this operation."""
    create_table_lens: TableLens = Field(alias='createTableLens')
    "The lens keeping these windows of a table dataset's columns -- a coordinate (a region of space) or a numeric measurement (a gate, `area >= 50`): the one that exists, or a new one. It lives in the table's own space"

    class Arguments(BaseModel):
        input: CreateTableLensInput

    class Meta:
        document = '\n\n'.join((_fragment_Window, _fragment_TableLens, 'mutation CreateTableLens($input: CreateTableLensInput!) {\n  createTableLens(input: $input) {\n    ...TableLens\n    __typename\n  }\n}'))
CreateTableLensInput.model_rebuild()
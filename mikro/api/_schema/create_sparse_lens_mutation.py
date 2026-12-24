from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_SparseLens, _fragment_Window
from .sparse_lens import SparseLens
from .window_input import WindowInput

class CreateSparseLensInput(BaseModel):
    """Input for the lens making a selection over a sparse dataset, by windows on its axes"""
    sparse_dataset: ID | None = Field(validation_alias=AliasChoices('sparse_dataset', 'sparseDataset'), serialization_alias='sparseDataset', default=None, description='The sparse dataset to select over. Exactly one of this and `lens`')
    lens: ID | None = Field(default=None, description="A lens over the sparse dataset to select within, in place of the container: the windows then intersect with its own, and the result is the sparse dataset's lens for what that keeps")
    windows: tuple['WindowInput', ...] | None = Field(default=None, description="Windows, one per axis to restrict, each keeping the positions whose value lies between its min and its max (an omitted side is open). Omit for everything: the sparse dataset's whole lens, or the lens cut from")

    @_signature_only
    def __init__(self, *, sparse_dataset: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, windows: 'Iterable[WindowInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSparseLensMutation(BaseModel):
    """No documentation found for this operation."""
    create_sparse_lens: SparseLens = Field(alias='createSparseLens')
    "The lens keeping these windows of a sparse dataset's axes: the one that exists, or a new one. A subset of positions, never a re-indexing"

    class Arguments(BaseModel):
        input: CreateSparseLensInput

    class Meta:
        document = '\n\n'.join((_fragment_Window, _fragment_SparseLens, 'mutation CreateSparseLens($input: CreateSparseLensInput!) {\n  createSparseLens(input: $input) {\n    ...SparseLens\n    __typename\n  }\n}'))
CreateSparseLensInput.model_rebuild()
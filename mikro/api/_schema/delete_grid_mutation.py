from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteGridInput(_DeferredModel):
    """Input for deleting a grid by ID. Deletes its layers and nothing they drew: the data, and the grid's world, are untouched"""
    id: ID = Field(description='The ID of the grid to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteGridMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_grid: ID = Field(alias='deleteGrid')
    "Delete a grid and its layers. The data they drew and the grid's world are untouched"

    class Arguments(_DeferredModel):
        input: DeleteGridInput

    class Meta:
        document = 'mutation DeleteGrid($input: DeleteGridInput!) {\n  deleteGrid(input: $input)\n}'
from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only

class DeleteArrayDatasetInput(_DeferredModel):
    """Input for deleting an array dataset by ID"""
    id: ID = Field(description='The ID of the array dataset to delete')
    cascade: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(default=None, description='Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what')
    'Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what\nDefault: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteArrayDatasetMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_array_dataset: ID = Field(alias='deleteArrayDataset')
    'Delete an existing array dataset'

    class Arguments(_DeferredModel):
        input: DeleteArrayDatasetInput

    class Meta:
        document = 'mutation DeleteArrayDataset($input: DeleteArrayDatasetInput!) {\n  deleteArrayDataset(input: $input)\n}'
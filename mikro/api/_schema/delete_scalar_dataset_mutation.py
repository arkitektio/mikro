from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _signature_only

class DeleteScalarDatasetInput(BaseModel):
    """The scalar to delete"""
    id: ID
    cascade: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteScalarDatasetMutation(BaseModel):
    """No documentation found for this operation."""
    delete_scalar_dataset: ID = Field(alias='deleteScalarDataset')
    'Delete a scalar. One a correction supersedes is kept while the correction stands'

    class Arguments(BaseModel):
        input: DeleteScalarDatasetInput

    class Meta:
        document = 'mutation DeleteScalarDataset($input: DeleteScalarDatasetInput!) {\n  deleteScalarDataset(input: $input)\n}'
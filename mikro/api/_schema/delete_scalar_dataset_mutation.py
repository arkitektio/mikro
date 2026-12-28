from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only

class DeleteScalarDatasetInput(_DeferredModel):
    """The scalar to delete"""
    id: ID
    cascade: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = None
    'Default: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteScalarDatasetMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_scalar_dataset: ID = Field(alias='deleteScalarDataset')
    'Delete a scalar. One a correction supersedes is kept while the correction stands'

    class Arguments(_DeferredModel):
        input: DeleteScalarDatasetInput

    class Meta:
        document = 'mutation DeleteScalarDataset($input: DeleteScalarDatasetInput!) {\n  deleteScalarDataset(input: $input)\n}'
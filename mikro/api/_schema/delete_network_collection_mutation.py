from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only

class DeleteNetworkCollectionInput(_DeferredModel):
    """Input for deleting a network collection by ID"""
    id: ID = Field(description='The ID of the network collection to delete')
    cascade: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(default=None, description='Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what')
    'Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what\nDefault: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteNetworkCollectionMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_network_collection: ID = Field(alias='deleteNetworkCollection')
    'Delete an existing network collection'

    class Arguments(_DeferredModel):
        input: DeleteNetworkCollectionInput

    class Meta:
        document = 'mutation DeleteNetworkCollection($input: DeleteNetworkCollectionInput!) {\n  deleteNetworkCollection(input: $input)\n}'
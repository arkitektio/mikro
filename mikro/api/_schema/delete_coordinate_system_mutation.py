from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteCoordinateSystemInput(_DeferredModel):
    """Input for deleting a shared coordinate system by ID"""
    id: ID = Field(description='The ID of the shared coordinate system to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteCoordinateSystemMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_coordinate_system: ID = Field(alias='deleteCoordinateSystem')
    'Delete an unused shared coordinate system. Refused while any scene is rooted in it or any transformation edge touches it. This is the only door a shared space leaves through -- deleting a scene never deletes one. Other system kinds cascade with their owner and cannot be deleted directly'

    class Arguments(_DeferredModel):
        input: DeleteCoordinateSystemInput

    class Meta:
        document = 'mutation DeleteCoordinateSystem($input: DeleteCoordinateSystemInput!) {\n  deleteCoordinateSystem(input: $input)\n}'
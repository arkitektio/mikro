from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only

class ClearCoordinateSystemInput(BaseModel):
    """Input for clearing a shared coordinate system: delete every registration INTO it in one call, keeping the space, its scenes, and its own claims into wider spaces"""
    id: ID = Field(description='The ID of the shared coordinate system to clear')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ClearCoordinateSystemMutation(BaseModel):
    """No documentation found for this operation."""
    clear_coordinate_system: tuple[ID, ...] = Field(alias='clearCoordinateSystem')
    "Delete every registration INTO a shared space in one call, returning the deleted edge ids. The space, the scenes over it (their layers drop to UNREGISTERED) and the space's own claims into wider spaces all survive. Guarded by the space's creator: clearing a space is the space-owner's act"

    class Arguments(BaseModel):
        input: ClearCoordinateSystemInput

    class Meta:
        document = 'mutation ClearCoordinateSystem($input: ClearCoordinateSystemInput!) {\n  clearCoordinateSystem(input: $input)\n}'
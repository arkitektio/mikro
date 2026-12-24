from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Axis, _fragment_CoordinateSystem

class UpdateCoordinateSystemInput(BaseModel):
    """Input for renaming a shared coordinate system, anchoring its clock or giving it a reference. Shared spaces only: every other system is named by the container that owns it"""
    id: ID
    name: str | None = None
    epoch: datetime | None = None
    reference: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, epoch: 'datetime | None'=None, reference: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateCoordinateSystemMutation(BaseModel):
    """No documentation found for this operation."""
    update_coordinate_system: CoordinateSystem = Field(alias='updateCoordinateSystem')
    "Rename a shared coordinate system or anchor its clock. Shared spaces only -- an owned system's name is its container's business, and where data sits is an edge (updateTransformation), not a property of the space"

    class Arguments(BaseModel):
        input: UpdateCoordinateSystemInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, 'mutation UpdateCoordinateSystem($input: UpdateCoordinateSystemInput!) {\n  updateCoordinateSystem(input: $input) {\n    ...CoordinateSystem\n    __typename\n  }\n}'))
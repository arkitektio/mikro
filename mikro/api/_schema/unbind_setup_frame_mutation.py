from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_Setup
from .setup import Setup

class UnbindSetupFrameInput(BaseModel):
    """Make a space no longer a setup's frame"""
    frame: ID

    @_signature_only
    def __init__(self, *, frame: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UnbindSetupFrameMutation(BaseModel):
    """No documentation found for this operation."""
    unbind_setup_frame: Setup = Field(alias='unbindSetupFrame')
    "Make a space no longer a setup's frame"

    class Arguments(BaseModel):
        input: UnbindSetupFrameInput

    class Meta:
        document = '\n\n'.join((_fragment_Setup, 'mutation UnbindSetupFrame($input: UnbindSetupFrameInput!) {\n  unbindSetupFrame(input: $input) {\n    ...Setup\n    __typename\n  }\n}'))
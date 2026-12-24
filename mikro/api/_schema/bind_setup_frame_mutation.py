from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Setup
from .setup import Setup

class BindSetupFrameInput(_DeferredModel):
    """Make a space a setup's own frame: its stage, its bore"""
    setup: ID
    frame: ID = Field(description='The coordinate system')

    @_signature_only
    def __init__(self, *, setup: 'IDCoercible', frame: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BindSetupFrameMutation(_DeferredModel):
    """No documentation found for this operation."""
    bind_setup_frame: Setup = Field(alias='bindSetupFrame')
    "Make a space a setup's own frame (its stage, its bore)"

    class Arguments(_DeferredModel):
        input: BindSetupFrameInput

    class Meta:
        document = '\n\n'.join((_fragment_Setup, 'mutation BindSetupFrame($input: BindSetupFrameInput!) {\n  bindSetupFrame(input: $input) {\n    ...Setup\n    __typename\n  }\n}'))
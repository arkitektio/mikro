from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Setup
from .setup import Setup

class UpdateSetupInput(_DeferredModel):
    """Input for renaming or describing a setup. Unset fields stay"""
    id: ID
    name: str | None = None
    category: str | None = None
    description: str | None = None
    thing: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, category: 'str | None'=None, description: 'str | None'=None, thing: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateSetupMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_setup: Setup = Field(alias='updateSetup')
    'Rename or describe a setup'

    class Arguments(_DeferredModel):
        input: UpdateSetupInput

    class Meta:
        document = '\n\n'.join((_fragment_Setup, 'mutation UpdateSetup($input: UpdateSetupInput!) {\n  updateSetup(input: $input) {\n    ...Setup\n    __typename\n  }\n}'))
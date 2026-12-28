from collections.abc import Iterable
from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_Setup
from .setup import Setup

class CreateSetupInput(_DeferredModel):
    """Input for a setup: a name, and the instruments that are its revisions"""
    name: str
    category: str | None = None
    description: str | None = None
    instruments: Annotated[tuple[ID, ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = None
    'Default: []'
    thing: ID | None = None

    @_signature_only
    def __init__(self, *, name: 'str', category: 'str | None'=None, description: 'str | None'=None, instruments: 'Iterable[IDCoercible]'=..., thing: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSetupMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_setup: Setup = Field(alias='createSetup')
    "Make a setup -- a physical setup whose instruments are revisions of each other, e.g. 'Prisma, room 0.12' -- and group instruments in it"

    class Arguments(_DeferredModel):
        input: CreateSetupInput

    class Meta:
        document = '\n\n'.join((_fragment_Setup, 'mutation CreateSetup($input: CreateSetupInput!) {\n  createSetup(input: $input) {\n    ...Setup\n    __typename\n  }\n}'))
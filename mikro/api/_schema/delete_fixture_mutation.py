from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only

class DeleteFixtureInput(_DeferredModel):
    """Input for deleting a fixture by ID"""
    id: ID = Field(description='The ID of the fixture to delete')
    cascade: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(default=None, description='Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what')
    'Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what\nDefault: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteFixtureMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_fixture: ID = Field(alias='deleteFixture')
    'Delete an existing fixture'

    class Arguments(_DeferredModel):
        input: DeleteFixtureInput

    class Meta:
        document = 'mutation DeleteFixture($input: DeleteFixtureInput!) {\n  deleteFixture(input: $input)\n}'
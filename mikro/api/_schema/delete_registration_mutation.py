from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteRegistrationInput(_DeferredModel):
    """Input for un-registering a source from a shared space by naming the source and the space, not the edge. Provide exactly one source -- the same selector registering it took"""
    dataset: ID | None = None
    table_dataset: ID | None = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset', default=None)
    mesh_collection: ID | None = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection', default=None)
    annotation_collection: ID | None = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection', default=None)
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None)
    world: ID = Field(description='The shared space the registration goes into')

    @_signature_only
    def __init__(self, *, dataset: 'IDCoercible | None'=None, table_dataset: 'IDCoercible | None'=None, mesh_collection: 'IDCoercible | None'=None, annotation_collection: 'IDCoercible | None'=None, coordinate_system: 'IDCoercible | None'=None, world: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteRegistrationMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_registration: tuple[ID, ...] = Field(alias='deleteRegistration')
    "Un-register a source from a space by naming the source and the space rather than the edge. Deletes every edge from the source's space into that one -- rivals are allowed, so there is no single edge to mean -- and returns their ids. An UNMAPPABLE declaration is not a placement and is never matched"

    class Arguments(_DeferredModel):
        input: DeleteRegistrationInput

    class Meta:
        document = 'mutation DeleteRegistration($input: DeleteRegistrationInput!) {\n  deleteRegistration(input: $input)\n}'
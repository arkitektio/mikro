from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_MeshLens, _fragment_Window
from .mesh_lens import MeshLens
from .window_input import WindowInput

class CreateMeshLensInput(BaseModel):
    """Input for the lens making a selection over a mesh collection, by windows in its own space"""
    mesh_collection: ID | None = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection', default=None, description='The mesh collection to select over. Exactly one of this and `lens`')
    lens: ID | None = Field(default=None, description="A lens over the mesh collection to select within, in place of the container: the windows then intersect with its own, and the result is the mesh collection's lens for what that keeps")
    windows: tuple['WindowInput', ...] | None = Field(default=None, description="Windows, one per axis to restrict, each keeping the positions whose value lies between its min and its max (an omitted side is open). Omit for everything: the mesh collection's whole lens, or the lens cut from")

    @_signature_only
    def __init__(self, *, mesh_collection: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, windows: 'Iterable[WindowInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateMeshLensMutation(BaseModel):
    """No documentation found for this operation."""
    create_mesh_lens: MeshLens = Field(alias='createMeshLens')
    "The lens keeping these windows of a mesh collection's own space: the one that exists, or a new one"

    class Arguments(BaseModel):
        input: CreateMeshLensInput

    class Meta:
        document = '\n\n'.join((_fragment_Window, _fragment_MeshLens, 'mutation CreateMeshLens($input: CreateMeshLensInput!) {\n  createMeshLens(input: $input) {\n    ...MeshLens\n    __typename\n  }\n}'))
CreateMeshLensInput.model_rebuild()
from collections.abc import Iterable
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .collaboration import Collaboration
from .documents import _fragment_Collaboration

class AddManyToCollaborationInput(BaseModel):
    """Objects to put in a collaboration at once: all of them, or none"""
    collaboration: ID = Field(description="The collaboration's key (lok's)")
    objects: tuple['CollaborationObjectRef', ...] = Field(description='What to put in; a whole before its parts')
    name: str | None = Field(default=None, description="The collaboration's name, kept here when these are the first things put in")

    @_signature_only
    def __init__(self, *, collaboration: 'IDCoercible', objects: 'Iterable[CollaborationObjectRef]', name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CollaborationObjectRef(BaseModel):
    """An object, by its structure and id"""
    identifier: str = Field(description='The structure the object is known by: @mikro/scene')
    object: ID = Field(description="The object's id")

    @_signature_only
    def __init__(self, *, identifier: 'str', object: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AddManyToCollaborationMutation(BaseModel):
    """No documentation found for this operation."""
    add_many_to_collaboration: Collaboration = Field(alias='addManyToCollaboration')
    'Put several objects in a collaboration at once, each with what it needs to be seen; all or none. How a dataset goes in with what was derived from it'

    class Arguments(BaseModel):
        input: AddManyToCollaborationInput

    class Meta:
        document = '\n\n'.join((_fragment_Collaboration, 'mutation AddManyToCollaboration($input: AddManyToCollaborationInput!) {\n  addManyToCollaboration(input: $input) {\n    ...Collaboration\n    __typename\n  }\n}'))
AddManyToCollaborationInput.model_rebuild()
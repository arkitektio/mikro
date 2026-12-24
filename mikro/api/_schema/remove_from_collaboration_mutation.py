from pydantic import BaseModel, Field
from .collaboration import Collaboration
from .collaboration_object_input import CollaborationObjectInput
from .documents import _fragment_Collaboration

class RemoveFromCollaborationMutation(BaseModel):
    """No documentation found for this operation."""
    remove_from_collaboration: Collaboration = Field(alias='removeFromCollaboration')
    'Take an object out of a collaboration, with what it brought that nothing else there needs'

    class Arguments(BaseModel):
        input: CollaborationObjectInput

    class Meta:
        document = '\n\n'.join((_fragment_Collaboration, 'mutation RemoveFromCollaboration($input: CollaborationObjectInput!) {\n  removeFromCollaboration(input: $input) {\n    ...Collaboration\n    __typename\n  }\n}'))
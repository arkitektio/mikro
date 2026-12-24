from pydantic import Field
from .base import _DeferredModel
from .collaboration import Collaboration
from .collaboration_object_input import CollaborationObjectInput
from .documents import _fragment_Collaboration

class AddToCollaborationMutation(_DeferredModel):
    """No documentation found for this operation."""
    add_to_collaboration: Collaboration = Field(alias='addToCollaboration')
    "Put an object in a collaboration (lok's, by its key), with what it needs to be seen: a scene brings the data its layers draw. The first thing put in makes mikro's row of the collaboration"

    class Arguments(_DeferredModel):
        input: CollaborationObjectInput

    class Meta:
        document = '\n\n'.join((_fragment_Collaboration, 'mutation AddToCollaboration($input: CollaborationObjectInput!) {\n  addToCollaboration(input: $input) {\n    ...Collaboration\n    __typename\n  }\n}'))
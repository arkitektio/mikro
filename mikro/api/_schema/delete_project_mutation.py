from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only

class DeleteProjectInput(BaseModel):
    """Delete a project; its entities stay"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteProjectMutation(BaseModel):
    """No documentation found for this operation."""
    delete_project: ID = Field(alias='deleteProject')
    'Delete a project; its entities stay'

    class Arguments(BaseModel):
        input: DeleteProjectInput

    class Meta:
        document = 'mutation DeleteProject($input: DeleteProjectInput!) {\n  deleteProject(input: $input)\n}'
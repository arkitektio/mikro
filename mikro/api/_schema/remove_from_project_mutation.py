from pydantic import BaseModel, Field
from .documents import _fragment_Project
from .project import Project
from .project_members_input import ProjectMembersInput

class RemoveFromProjectMutation(BaseModel):
    """No documentation found for this operation."""
    remove_from_project: Project = Field(alias='removeFromProject')
    'Take entities out of a project; the entities stay'

    class Arguments(BaseModel):
        input: ProjectMembersInput

    class Meta:
        document = '\n\n'.join((_fragment_Project, 'mutation RemoveFromProject($input: ProjectMembersInput!) {\n  removeFromProject(input: $input) {\n    ...Project\n    __typename\n  }\n}'))
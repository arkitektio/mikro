from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_Project
from .project import Project
from .project_members_input import ProjectMembersInput

class AddToProjectMutation(_DeferredModel):
    """No documentation found for this operation."""
    add_to_project: Project = Field(alias='addToProject')
    'Add entities to a project; their parts come along'

    class Arguments(_DeferredModel):
        input: ProjectMembersInput

    class Meta:
        document = '\n\n'.join((_fragment_Project, 'mutation AddToProject($input: ProjectMembersInput!) {\n  addToProject(input: $input) {\n    ...Project\n    __typename\n  }\n}'))
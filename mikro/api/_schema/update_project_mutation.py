from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Project
from .project import Project

class UpdateProjectInput(_DeferredModel):
    """Rename or redescribe a project"""
    id: ID
    name: str | None = None
    description: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateProjectMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_project: Project = Field(alias='updateProject')
    'Rename or redescribe a project'

    class Arguments(_DeferredModel):
        input: UpdateProjectInput

    class Meta:
        document = '\n\n'.join((_fragment_Project, 'mutation UpdateProject($input: UpdateProjectInput!) {\n  updateProject(input: $input) {\n    ...Project\n    __typename\n  }\n}'))
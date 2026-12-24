from collections.abc import Iterable
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_Project
from .project import Project

class CreateProjectInput(BaseModel):
    """A project, with the entities it starts with"""
    name: str
    description: str | None = None
    entities: tuple[ID, ...] | None = None

    @_signature_only
    def __init__(self, *, name: 'str', description: 'str | None'=None, entities: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateProjectMutation(BaseModel):
    """No documentation found for this operation."""
    create_project: Project = Field(alias='createProject')
    'Create a project, with the entities it starts with'

    class Arguments(BaseModel):
        input: CreateProjectInput

    class Meta:
        document = '\n\n'.join((_fragment_Project, 'mutation CreateProject($input: CreateProjectInput!) {\n  createProject(input: $input) {\n    ...Project\n    __typename\n  }\n}'))
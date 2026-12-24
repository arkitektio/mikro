from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .archived_project import ArchivedProject
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Archive, _fragment_ArchivedProject, _fragment_Project

class UnarchiveProjectInput(_DeferredModel):
    """Unarchive a project: writable and listed again"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UnarchiveProjectMutation(_DeferredModel):
    """No documentation found for this operation."""
    unarchive_project: ArchivedProject = Field(alias='unarchiveProject')
    'Unarchive a project: writable and listed again; the archive keeps who did it'

    class Arguments(_DeferredModel):
        input: UnarchiveProjectInput

    class Meta:
        document = '\n\n'.join((_fragment_Archive, _fragment_Project, _fragment_ArchivedProject, 'mutation UnarchiveProject($input: UnarchiveProjectInput!) {\n  unarchiveProject(input: $input) {\n    ...ArchivedProject\n    __typename\n  }\n}'))
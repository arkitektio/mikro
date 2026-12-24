from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .archived_project import ArchivedProject
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Archive, _fragment_ArchivedProject, _fragment_Project

class ArchiveProjectInput(_DeferredModel):
    """Archive a project: read-only and out of lists until unarchived"""
    id: ID
    reason: str | None = Field(default=None, description='Why: the work ended, the project moved, ...')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', reason: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ArchiveProjectMutation(_DeferredModel):
    """No documentation found for this operation."""
    archive_project: ArchivedProject = Field(alias='archiveProject')
    'Archive a project: read-only and out of lists until unarchived. Curators, admins and (unless this mikro says otherwise) its owner'

    class Arguments(_DeferredModel):
        input: ArchiveProjectInput

    class Meta:
        document = '\n\n'.join((_fragment_Archive, _fragment_Project, _fragment_ArchivedProject, 'mutation ArchiveProject($input: ArchiveProjectInput!) {\n  archiveProject(input: $input) {\n    ...ArchivedProject\n    __typename\n  }\n}'))
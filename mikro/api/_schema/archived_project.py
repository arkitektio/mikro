from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_Archive, _fragment_ArchivedProject, _fragment_Project
from .project import Project

class ArchiveUser(_DeferredModel):
    """A user account. The sub is the stable subject identifier from the identity provider; creator and assigner fields across the API reference this type."""
    typename: Literal['User'] = Field(alias='__typename', default='User', exclude=True)
    sub: str
    model_config = ConfigDict(frozen=True)

class Archive(MikroFetchable, _DeferredModel):
    """Rows archived together: read-only until unarchived."""
    typename: Literal['Archive'] = Field(alias='__typename', default='Archive', exclude=True)
    id: ID
    reason: str
    'Why it was archived.'
    contents: Any
    "How many rows of each model went with it: {'app.Model': 3}."
    created_at: datetime = Field(alias='createdAt')
    'When it was archived.'
    unarchived_at: datetime | None = Field(default=None, alias='unarchivedAt')
    'When it was unarchived; null while it holds.'
    user: ArchiveUser | None = Field(default=None)
    'Who archived it.'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_Archive
        name = 'Archive'
        type = 'Archive'

class ArchivedProject(Project, MikroFetchable, _DeferredModel):
    """One piece of work, such as a study: the entities added to it, and everything they are made of"""
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    archive: Archive | None = Field(default=None)
    'The archiving holding it: who archived it, when and why. Null while it is active'
    model_config = ConfigDict(frozen=True)

    class Meta(Project.Meta):
        document = '\n\n'.join((_fragment_Archive, _fragment_Project, _fragment_ArchivedProject))
        name = 'ArchivedProject'
        type = 'Project'
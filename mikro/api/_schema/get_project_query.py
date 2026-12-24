from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_Project
from .project import Project

class GetProjectQuery(_DeferredModel):
    """No documentation found for this operation."""
    project: Project
    'Get a project by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Project, 'query GetProject($id: ID!) {\n  project(id: $id) {\n    ...Project\n    __typename\n  }\n}'))
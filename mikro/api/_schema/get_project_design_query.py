from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_EventRule, _fragment_ProjectDesign
from .project_design import ProjectDesign

class GetProjectDesignQuery(_DeferredModel):
    """No documentation found for this operation."""
    project: ProjectDesign
    'Get a project by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_EventRule, _fragment_ProjectDesign, 'query GetProjectDesign($id: ID!) {\n  project(id: $id) {\n    ...ProjectDesign\n    __typename\n  }\n}'))
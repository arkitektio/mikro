from pydantic import Field
from .base import _DeferredModel
from .design_project_input import DesignProjectInput
from .documents import _fragment_EventRule, _fragment_ProjectDesign
from .project_design import ProjectDesign

class DesignProjectMutation(_DeferredModel):
    """No documentation found for this operation."""
    design_project: ProjectDesign = Field(alias='designProject')
    'Make a project or change its design in one go: name, layout (slots that decide what may be in it, and whom a rule brings in), groups (sorted by recorded events), members to add, users to keep blind'

    class Arguments(_DeferredModel):
        input: DesignProjectInput

    class Meta:
        document = '\n\n'.join((_fragment_EventRule, _fragment_ProjectDesign, 'mutation DesignProject($input: DesignProjectInput!) {\n  designProject(input: $input) {\n    ...ProjectDesign\n    __typename\n  }\n}'))
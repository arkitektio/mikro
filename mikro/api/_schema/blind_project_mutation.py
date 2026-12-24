from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_EventRule, _fragment_ProjectDesign
from .project_blind_input import ProjectBlindInput
from .project_design import ProjectDesign

class BlindProjectMutation(_DeferredModel):
    """No documentation found for this operation."""
    blind_project: ProjectDesign = Field(alias='blindProject')
    "Keep users blind to a project's groups: they see its members by code, not the events that sorted them. Its owner only"

    class Arguments(_DeferredModel):
        input: ProjectBlindInput

    class Meta:
        document = '\n\n'.join((_fragment_EventRule, _fragment_ProjectDesign, 'mutation BlindProject($input: ProjectBlindInput!) {\n  blindProject(input: $input) {\n    ...ProjectDesign\n    __typename\n  }\n}'))
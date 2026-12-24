from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_EventRule, _fragment_ProjectDesign
from .project_blind_input import ProjectBlindInput
from .project_design import ProjectDesign

class UnblindProjectMutation(_DeferredModel):
    """No documentation found for this operation."""
    unblind_project: ProjectDesign = Field(alias='unblindProject')
    'Lift the blinding for some users, or for everyone; each lifting is recorded. Its owner only'

    class Arguments(_DeferredModel):
        input: ProjectBlindInput

    class Meta:
        document = '\n\n'.join((_fragment_EventRule, _fragment_ProjectDesign, 'mutation UnblindProject($input: ProjectBlindInput!) {\n  unblindProject(input: $input) {\n    ...ProjectDesign\n    __typename\n  }\n}'))
from collections.abc import Iterable
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_ScheduleTemplate
from .schedule_step_input import ScheduleStepInput
from .schedule_template import ScheduleTemplate

class UpdateScheduleTemplateInput(_DeferredModel):
    """Edit a schedule; plans made from it stay as they are"""
    id: ID
    name: str | None = None
    description: str | None = None
    steps: tuple[ScheduleStepInput, ...] | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None, steps: 'Iterable[ScheduleStepInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateScheduleTemplateMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_schedule_template: ScheduleTemplate = Field(alias='updateScheduleTemplate')
    'Edit a schedule; plans made from it stay'

    class Arguments(_DeferredModel):
        input: UpdateScheduleTemplateInput

    class Meta:
        document = '\n\n'.join((_fragment_ScheduleTemplate, 'mutation UpdateScheduleTemplate($input: UpdateScheduleTemplateInput!) {\n  updateScheduleTemplate(input: $input) {\n    ...ScheduleTemplate\n    __typename\n  }\n}'))
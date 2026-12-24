from collections.abc import Iterable
from pydantic import ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .documents import _fragment_ScheduleTemplate
from .schedule_step_input import ScheduleStepInput
from .schedule_template import ScheduleTemplate

class CreateScheduleTemplateInput(_DeferredModel):
    """A reusable experiment timeline: perfuse at P60, section a day later, image two days after"""
    name: str
    description: str | None = None
    steps: tuple['ScheduleStepInput', ...]

    @_signature_only
    def __init__(self, *, name: 'str', description: 'str | None'=None, steps: 'Iterable[ScheduleStepInput]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateScheduleTemplateMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_schedule_template: ScheduleTemplate = Field(alias='createScheduleTemplate')
    'Make a reusable experiment timeline'

    class Arguments(_DeferredModel):
        input: CreateScheduleTemplateInput

    class Meta:
        document = '\n\n'.join((_fragment_ScheduleTemplate, 'mutation CreateScheduleTemplate($input: CreateScheduleTemplateInput!) {\n  createScheduleTemplate(input: $input) {\n    ...ScheduleTemplate\n    __typename\n  }\n}'))
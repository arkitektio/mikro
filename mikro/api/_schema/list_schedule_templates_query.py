from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_ScheduleTemplate
from .schedule_template import ScheduleTemplate

class ListScheduleTemplatesQuery(_DeferredModel):
    """No documentation found for this operation."""
    schedule_templates: tuple[ScheduleTemplate, ...] = Field(alias='scheduleTemplates')
    'Reusable experiment timelines'

    class Arguments(_DeferredModel):
        pass

    class Meta:
        document = '\n\n'.join((_fragment_ScheduleTemplate, 'query ListScheduleTemplates {\n  scheduleTemplates {\n    ...ScheduleTemplate\n    __typename\n  }\n}'))
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, Literal
from .base import _DeferredModel
from .documents import _fragment_ScheduleTemplate
from .enums import EventCategory

class ScheduleTemplateStepsParticipants(_DeferredModel):
    """Who or what a schedule step involves"""
    typename: Literal['ScheduleStepParticipant'] = Field(alias='__typename', default='ScheduleStepParticipant', exclude=True)
    role: str
    subject: bool
    'The entity the schedule is applied to'
    kind: ID | None = Field(default=None)
    'Else a kind still to be made, `count` of it'
    count: int
    model_config = ConfigDict(frozen=True)

class ScheduleTemplateSteps(_DeferredModel):
    """One step of a schedule: a plan, timed after an earlier step or the anchor"""
    typename: Literal['ScheduleStep'] = Field(alias='__typename', default='ScheduleStep', exclude=True)
    key: str
    category: EventCategory
    protocol: ID | None = Field(default=None)
    name: str | None = Field(default=None)
    after: str | None = Field(default=None)
    'The step it follows; null, the anchor (the start, or the event the entity was made by)'
    offset_days: float = Field(alias='offsetDays')
    setup: ID | None = Field(default=None)
    parameters: Any
    participants: tuple[ScheduleTemplateStepsParticipants, ...]
    model_config = ConfigDict(frozen=True)

class ScheduleTemplate(MikroFetchable, _DeferredModel):
    """A reusable experiment timeline: `applySchedule` makes it each entity's chain of plans"""
    typename: Literal['ScheduleTemplate'] = Field(alias='__typename', default='ScheduleTemplate', exclude=True)
    id: ID
    name: str
    description: str | None = Field(default=None)
    steps: tuple[ScheduleTemplateSteps, ...]
    'Its steps, in order'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ScheduleTemplate
        name = 'ScheduleTemplate'
        type = 'ScheduleTemplate'
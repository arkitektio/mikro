from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteScheduleTemplateInput(_DeferredModel):
    """Delete a schedule; plans made from it stay"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteScheduleTemplateMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_schedule_template: ID = Field(alias='deleteScheduleTemplate')
    'Delete a schedule; plans made from it stay'

    class Arguments(_DeferredModel):
        input: DeleteScheduleTemplateInput

    class Meta:
        document = 'mutation DeleteScheduleTemplate($input: DeleteScheduleTemplateInput!) {\n  deleteScheduleTemplate(input: $input)\n}'
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only

class DeleteScheduleTemplateInput(BaseModel):
    """Delete a schedule; plans made from it stay"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteScheduleTemplateMutation(BaseModel):
    """No documentation found for this operation."""
    delete_schedule_template: ID = Field(alias='deleteScheduleTemplate')
    'Delete a schedule; plans made from it stay'

    class Arguments(BaseModel):
        input: DeleteScheduleTemplateInput

    class Meta:
        document = 'mutation DeleteScheduleTemplate($input: DeleteScheduleTemplateInput!) {\n  deleteScheduleTemplate(input: $input)\n}'
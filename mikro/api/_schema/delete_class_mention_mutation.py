from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel
from .delete_mention_input import DeleteMentionInput

class DeleteClassMentionMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_class_mention: ID = Field(alias='deleteClassMention')
    'Delete a class mention'

    class Arguments(_DeferredModel):
        input: DeleteMentionInput

    class Meta:
        document = 'mutation DeleteClassMention($input: DeleteMentionInput!) {\n  deleteClassMention(input: $input)\n}'
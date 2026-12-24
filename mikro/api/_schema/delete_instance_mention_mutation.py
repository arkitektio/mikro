from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel
from .delete_mention_input import DeleteMentionInput

class DeleteInstanceMentionMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_instance_mention: ID = Field(alias='deleteInstanceMention')
    'Delete an instance mention'

    class Arguments(_DeferredModel):
        input: DeleteMentionInput

    class Meta:
        document = 'mutation DeleteInstanceMention($input: DeleteMentionInput!) {\n  deleteInstanceMention(input: $input)\n}'
from pydantic import BaseModel, Field
from rath.scalars import ID
from .delete_mention_input import DeleteMentionInput

class DeleteInstanceMentionMutation(BaseModel):
    """No documentation found for this operation."""
    delete_instance_mention: ID = Field(alias='deleteInstanceMention')
    'Delete an instance mention'

    class Arguments(BaseModel):
        input: DeleteMentionInput

    class Meta:
        document = 'mutation DeleteInstanceMention($input: DeleteMentionInput!) {\n  deleteInstanceMention(input: $input)\n}'
from pydantic import BaseModel, Field
from rath.scalars import ID
from .delete_mention_input import DeleteMentionInput

class DeleteClassMentionMutation(BaseModel):
    """No documentation found for this operation."""
    delete_class_mention: ID = Field(alias='deleteClassMention')
    'Delete a class mention'

    class Arguments(BaseModel):
        input: DeleteMentionInput

    class Meta:
        document = 'mutation DeleteClassMention($input: DeleteMentionInput!) {\n  deleteClassMention(input: $input)\n}'
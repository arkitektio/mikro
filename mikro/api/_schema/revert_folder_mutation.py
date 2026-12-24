from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_Folder
from .folder import Folder

class RevertInput(BaseModel):
    """Input for reverting a folder to a previous history revision"""
    id: ID = Field(description='The ID of the folder to revert')
    history_id: ID = Field(validation_alias=AliasChoices('history_id', 'historyId'), serialization_alias='historyId', description='The ID of the provenance history entry to revert the folder to')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', history_id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RevertFolderMutation(BaseModel):
    """No documentation found for this operation."""
    revert_folder: Folder = Field(alias='revertFolder')
    'Revert folder to a previous version'

    class Arguments(BaseModel):
        input: RevertInput

    class Meta:
        document = '\n\n'.join((_fragment_Folder, 'mutation RevertFolder($input: RevertInput!) {\n  revertFolder(input: $input) {\n    ...Folder\n    __typename\n  }\n}'))
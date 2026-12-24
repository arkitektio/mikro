from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Folder
from .folder import Folder

class ChangeFolderInput(_DeferredModel):
    """Input for changing an existing folder's name or parent"""
    name: str = Field(description='The name of the folder')
    parent: ID | None = Field(default=None, description='The ID of the parent folder to nest this folder under')
    id: ID = Field(description='The ID of the folder to change')

    @_signature_only
    def __init__(self, *, name: 'str', parent: 'IDCoercible | None'=None, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateFolderMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_folder: Folder = Field(alias='updateFolder')
    'Update folder metadata'

    class Arguments(_DeferredModel):
        input: ChangeFolderInput

    class Meta:
        document = '\n\n'.join((_fragment_Folder, 'mutation UpdateFolder($input: ChangeFolderInput!) {\n  updateFolder(input: $input) {\n    ...Folder\n    __typename\n  }\n}'))
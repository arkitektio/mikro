from pydantic import Field
from .base import _DeferredModel
from .create_folder_input import CreateFolderInput
from .documents import _fragment_Folder
from .folder import Folder

class CreateFolderMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_folder: Folder = Field(alias='createFolder')
    'Create a new folder to organize data'

    class Arguments(_DeferredModel):
        input: CreateFolderInput

    class Meta:
        document = '\n\n'.join((_fragment_Folder, 'mutation CreateFolder($input: CreateFolderInput!) {\n  createFolder(input: $input) {\n    ...Folder\n    __typename\n  }\n}'))
from pydantic import BaseModel, Field
from .create_folder_input import CreateFolderInput
from .documents import _fragment_Folder
from .folder import Folder

class CreateFolderMutation(BaseModel):
    """No documentation found for this operation."""
    create_folder: Folder = Field(alias='createFolder')
    'Create a new folder to organize data'

    class Arguments(BaseModel):
        input: CreateFolderInput

    class Meta:
        document = '\n\n'.join((_fragment_Folder, 'mutation CreateFolder($input: CreateFolderInput!) {\n  createFolder(input: $input) {\n    ...Folder\n    __typename\n  }\n}'))
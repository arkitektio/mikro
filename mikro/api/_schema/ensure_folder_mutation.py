from pydantic import Field
from .base import _DeferredModel
from .create_folder_input import CreateFolderInput
from .documents import _fragment_Folder
from .folder import Folder

class EnsureFolderMutation(_DeferredModel):
    """No documentation found for this operation."""
    ensure_folder: Folder = Field(alias='ensureFolder')
    'Create a new folder to organize data'

    class Arguments(_DeferredModel):
        input: CreateFolderInput

    class Meta:
        document = '\n\n'.join((_fragment_Folder, 'mutation EnsureFolder($input: CreateFolderInput!) {\n  ensureFolder(input: $input) {\n    ...Folder\n    __typename\n  }\n}'))
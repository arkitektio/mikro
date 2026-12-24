from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_Folder
from .folder import Folder

class GetFolderQuery(_DeferredModel):
    """No documentation found for this operation."""
    folder: Folder
    'Get a single folder by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Folder, 'query GetFolder($id: ID!) {\n  folder(id: $id) {\n    ...Folder\n    __typename\n  }\n}'))
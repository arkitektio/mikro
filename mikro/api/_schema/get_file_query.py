from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_BigFileStore, _fragment_File
from .file import File

class GetFileQuery(_DeferredModel):
    """No documentation found for this operation."""
    file: File
    'Get a single file by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_BigFileStore, _fragment_File, 'query GetFile($id: ID!) {\n  file(id: $id) {\n    ...File\n    __typename\n  }\n}'))
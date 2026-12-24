from pydantic import BaseModel
from rath.scalars import ID
from .documents import _fragment_BigFileStore, _fragment_File
from .file import File

class GetFileQuery(BaseModel):
    """No documentation found for this operation."""
    file: File
    'Get a single file by ID'

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_BigFileStore, _fragment_File, 'query GetFile($id: ID!) {\n  file(id: $id) {\n    ...File\n    __typename\n  }\n}'))
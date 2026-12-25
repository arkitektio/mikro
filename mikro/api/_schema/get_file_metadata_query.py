from datetime import datetime
from mikro.traits import FileTrait, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_FileMetadata

class FileMetadata(MikroFetchable, _DeferredModel):
    """What a file says of itself, as an app read it out: Leica's XML, a DICOM header, an OME document. Kept once with the bytes, however many datasets were made of them"""
    typename: Literal['FileMetadata'] = Field(alias='__typename', default='FileMetadata', exclude=True)
    id: ID
    series_identifier: str = Field(alias='seriesIdentifier')
    'The part of the file it is of, as `FileLink.seriesIdentifier` names it. Empty: the whole file'
    format: str | None = Field(default=None)
    "The format it was read from, e.g. 'leica-lif'"
    read_at: datetime = Field(alias='readAt')
    'When it was last read out of the file'
    metadata: Any
    'What it says, as a JSON object'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_FileMetadata
        name = 'FileMetadata'
        type = 'FileMetadata'

class GetFileMetadataQueryFile(FileTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/file']] = '@mikro/file'
    typename: Literal['File'] = Field(alias='__typename', default='File', exclude=True)
    id: ID
    metadata: tuple[FileMetadata, ...]
    'What this file says of itself, as apps read it out: one entry per part read (the images of a LIF), and one of the whole file where that was read. Ask for `metadata` inside only where it is shown: a header can be large'
    model_config = ConfigDict(frozen=True)

class GetFileMetadataQuery(_DeferredModel):
    """ What a file says of itself, every part of it that was read."""
    file: GetFileMetadataQueryFile
    'Get a single file by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_FileMetadata, 'query GetFileMetadata($id: ID!) {\n  file(id: $id) {\n    id\n    metadata {\n      ...FileMetadata\n      __typename\n    }\n    __typename\n  }\n}'))
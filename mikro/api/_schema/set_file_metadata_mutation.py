from datetime import datetime
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Literal
from .base import _DeferredModel, _signature_only

class SetFileMetadataInput(_DeferredModel):
    """Input for keeping what a file says of itself (Leica's XML, a DICOM header, an OME document) beside its bytes"""
    file: ID = Field(description='The ID of the file that says it')
    metadata_string: str = Field(validation_alias=AliasChoices('metadata_string', 'metadataString'), serialization_alias='metadataString', description='What it says, as a JSON string. Must be a JSON object. Replaces what was read of this part before')
    series_identifier: str | None = Field(validation_alias=AliasChoices('series_identifier', 'seriesIdentifier'), serialization_alias='seriesIdentifier', default=None, description='The part of the file it is of: the `seriesIdentifier` its datasets name in `sourceFiles`. Omit for the whole file')
    format: str | None = Field(default=None, description="The format it was read from, e.g. 'leica-lif', 'nikon-nd2', 'dicom'")

    @_signature_only
    def __init__(self, *, file: 'IDCoercible', metadata_string: 'str', series_identifier: 'str | None'=None, format: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetFileMetadataMutationSetFileMetadata(_DeferredModel):
    typename: Literal['FileMetadata'] = Field(alias='__typename', default='FileMetadata', exclude=True)
    id: ID
    series_identifier: str = Field(alias='seriesIdentifier')
    'The part of the file it is of, as `FileLink.seriesIdentifier` names it. Empty: the whole file'
    format: str | None = Field(default=None)
    "The format it was read from, e.g. 'leica-lif'"
    read_at: datetime = Field(alias='readAt')
    'When it was last read out of the file'
    model_config = ConfigDict(frozen=True)

class SetFileMetadataMutation(_DeferredModel):
    """ Without the metadata itself: whoever sends a header has it."""
    set_file_metadata: SetFileMetadataMutationSetFileMetadata = Field(alias='setFileMetadata')
    'Keep what a file, or one image in it, says of itself beside its bytes. Read again, it is replaced'

    class Arguments(_DeferredModel):
        input: SetFileMetadataInput

    class Meta:
        document = 'mutation SetFileMetadata($input: SetFileMetadataInput!) {\n  setFileMetadata(input: $input) {\n    id\n    seriesIdentifier\n    format\n    readAt\n    __typename\n  }\n}'
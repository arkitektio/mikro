from mikro.scalars import ByteCount, ByteCountCoercible
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .big_file_upload_grant import BigFileUploadGrant
from .documents import _fragment_BigFileUploadGrant

class RequestBigFileUploadInput(_DeferredModel):
    """No documentation"""
    original_file_name: str = Field(validation_alias=AliasChoices('original_file_name', 'originalFileName'), serialization_alias='originalFileName')
    file_size: ByteCount = Field(validation_alias=AliasChoices('file_size', 'fileSize'), serialization_alias='fileSize')
    content_type: str | None = Field(validation_alias=AliasChoices('content_type', 'contentType'), serialization_alias='contentType', default=None)

    @_signature_only
    def __init__(self, *, original_file_name: 'str', file_size: 'ByteCountCoercible', content_type: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestBigfileUploadMutation(_DeferredModel):
    """No documentation found for this operation."""
    request_bigfile_upload: BigFileUploadGrant = Field(alias='requestBigfileUpload')
    'Request an upload grant for a big file store'

    class Arguments(_DeferredModel):
        input: RequestBigFileUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_BigFileUploadGrant, 'mutation RequestBigfileUpload($input: RequestBigFileUploadInput!) {\n  requestBigfileUpload(input: $input) {\n    ...BigFileUploadGrant\n    __typename\n  }\n}'))
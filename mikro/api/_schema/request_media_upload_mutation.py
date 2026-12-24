from mikro.scalars import ByteCount, ByteCountCoercible
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .documents import _fragment_MediaUploadGrant
from .media_upload_grant import MediaUploadGrant

class RequestMediaUploadInput(_DeferredModel):
    """No documentation"""
    original_file_name: str = Field(validation_alias=AliasChoices('original_file_name', 'originalFileName'), serialization_alias='originalFileName')
    file_size: ByteCount = Field(validation_alias=AliasChoices('file_size', 'fileSize'), serialization_alias='fileSize')
    content_type: str | None = Field(validation_alias=AliasChoices('content_type', 'contentType'), serialization_alias='contentType', default=None)

    @_signature_only
    def __init__(self, *, original_file_name: 'str', file_size: 'ByteCountCoercible', content_type: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestMediaUploadMutation(_DeferredModel):
    """No documentation found for this operation."""
    request_media_upload: MediaUploadGrant = Field(alias='requestMediaUpload')
    'Upload media and return a URL for access'

    class Arguments(_DeferredModel):
        input: RequestMediaUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_MediaUploadGrant, 'mutation RequestMediaUpload($input: RequestMediaUploadInput!) {\n  requestMediaUpload(input: $input) {\n    ...MediaUploadGrant\n    __typename\n  }\n}'))
from mikro.scalars import ByteCount, ByteCountCoercible
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .documents import _fragment_KulisseUploadGrant
from .kulisse_upload_grant import KulisseUploadGrant

class RequestKulisseUploadInput(_DeferredModel):
    """No documentation"""
    original_file_name: str = Field(validation_alias=AliasChoices('original_file_name', 'originalFileName'), serialization_alias='originalFileName')
    file_size: ByteCount = Field(validation_alias=AliasChoices('file_size', 'fileSize'), serialization_alias='fileSize')

    @_signature_only
    def __init__(self, *, original_file_name: 'str', file_size: 'ByteCountCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestKulisseUploadMutation(_DeferredModel):
    """No documentation found for this operation."""
    request_kulisse_upload: KulisseUploadGrant = Field(alias='requestKulisseUpload')
    'Request an upload grant for a kulisse store: one device or scene model, a self-contained binary glTF'

    class Arguments(_DeferredModel):
        input: RequestKulisseUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_KulisseUploadGrant, 'mutation RequestKulisseUpload($input: RequestKulisseUploadInput!) {\n  requestKulisseUpload(input: $input) {\n    ...KulisseUploadGrant\n    __typename\n  }\n}'))
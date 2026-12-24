from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel
from .documents import _fragment_ParquetUploadGrant
from .parquet_upload_grant import ParquetUploadGrant

class RequestParquetUploadInput(_DeferredModel):
    """No documentation"""
    content_type: str | None = Field(validation_alias=AliasChoices('content_type', 'contentType'), serialization_alias='contentType', default=None)
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestParquetUploadMutation(_DeferredModel):
    """No documentation found for this operation."""
    request_parquet_upload: ParquetUploadGrant = Field(alias='requestParquetUpload')
    'Request an upload grant for a Parquet store'

    class Arguments(_DeferredModel):
        input: RequestParquetUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_ParquetUploadGrant, 'mutation RequestParquetUpload($input: RequestParquetUploadInput!) {\n  requestParquetUpload(input: $input) {\n    ...ParquetUploadGrant\n    __typename\n  }\n}'))
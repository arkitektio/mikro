from pydantic import Field
from .base import _DeferredModel
from .documents import _fragment_ParquetUploadGrant
from .parquet_upload_grant import ParquetUploadGrant
from .refresh_upload_input import RefreshUploadInput

class RefreshParquetUploadMutation(_DeferredModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_parquet_upload: ParquetUploadGrant = Field(alias='refreshParquetUpload')
    "Reissue upload credentials for a parquet upload still in flight, to the same key, so a write that outlives its credentials carries on. Only the uploader may, never for a finished store, and never past the upload's time limit"

    class Arguments(_DeferredModel):
        input: RefreshUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_ParquetUploadGrant, 'mutation RefreshParquetUpload($input: RefreshUploadInput!) {\n  refreshParquetUpload(input: $input) {\n    ...ParquetUploadGrant\n    __typename\n  }\n}'))
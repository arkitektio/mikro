from mikro.scalars import ByteCount
from mikro.traits import MikroFetchable
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal
from .documents import _fragment_ParquetUploadGrant

class ParquetUploadGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for uploading a parquet store."""
    typename: Literal['ParquetUploadGrant'] = Field(alias='__typename', default='ParquetUploadGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    path: str
    key: str
    bucket: str
    expires_in: int = Field(alias='expiresIn')
    max_bytes: ByteCount = Field(alias='maxBytes')
    store: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ParquetUploadGrant
        name = 'ParquetUploadGrant'
        type = 'ParquetUploadGrant'
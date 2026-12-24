from mikro.scalars import ByteCount
from mikro.traits import MikroFetchable
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal
from .documents import _fragment_KulisseUploadGrant

class KulisseUploadGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for uploading a kulisse model: one self-contained GLB, written once, then finished."""
    typename: Literal['KulisseUploadGrant'] = Field(alias='__typename', default='KulisseUploadGrant', exclude=True)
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
        document = _fragment_KulisseUploadGrant
        name = 'KulisseUploadGrant'
        type = 'KulisseUploadGrant'
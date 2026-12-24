from mikro.scalars import ByteCount
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_MediaUploadGrant

class MediaUploadGrant(MikroFetchable, _DeferredModel):
    """Temporary S3 credentials for uploading a media object."""
    typename: Literal['MediaUploadGrant'] = Field(alias='__typename', default='MediaUploadGrant', exclude=True)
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
        document = _fragment_MediaUploadGrant
        name = 'MediaUploadGrant'
        type = 'MediaUploadGrant'
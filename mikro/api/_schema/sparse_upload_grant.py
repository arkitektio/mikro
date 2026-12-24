from mikro.scalars import ByteCount
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_SparseUploadGrant

class SparseUploadGrant(MikroFetchable, _DeferredModel):
    """Temporary S3 credentials for uploading a sparse store. Scoped to the prefix and permitted to read back and delete inside it, because the three arrays are written incrementally."""
    typename: Literal['SparseUploadGrant'] = Field(alias='__typename', default='SparseUploadGrant', exclude=True)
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
        document = _fragment_SparseUploadGrant
        name = 'SparseUploadGrant'
        type = 'SparseUploadGrant'
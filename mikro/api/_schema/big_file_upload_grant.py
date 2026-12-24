from mikro.traits import MikroFetchable
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal
from .documents import _fragment_BigFileUploadGrant

class BigFileUploadGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for uploading a big file."""
    typename: Literal['BigFileUploadGrant'] = Field(alias='__typename', default='BigFileUploadGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    path: str
    key: str
    bucket: str
    expires_in: int = Field(alias='expiresIn')
    store: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_BigFileUploadGrant
        name = 'BigFileUploadGrant'
        type = 'BigFileUploadGrant'
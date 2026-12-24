from mikro.traits import MikroFetchable
from pydantic import AliasChoices, ConfigDict, Field
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_MediaAccessGrant

class RequestMediaAccessInput(_DeferredModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')

class MediaAccessGrant(MikroFetchable, _DeferredModel):
    """Temporary S3 credentials for reading a media object."""
    typename: Literal['MediaAccessGrant'] = Field(alias='__typename', default='MediaAccessGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    expires_in: int = Field(alias='expiresIn')
    path: str
    key: str
    bucket: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_MediaAccessGrant
        name = 'MediaAccessGrant'
        type = 'MediaAccessGrant'

class RequestMediaAccessMutation(_DeferredModel):
    """No documentation found for this operation."""
    request_media_access: MediaAccessGrant = Field(alias='requestMediaAccess')
    'Request temporary S3 read credentials for a media file'

    class Arguments(_DeferredModel):
        input: RequestMediaAccessInput

    class Meta:
        document = '\n\n'.join((_fragment_MediaAccessGrant, 'mutation RequestMediaAccess($input: RequestMediaAccessInput!) {\n  requestMediaAccess(input: $input) {\n    ...MediaAccessGrant\n    __typename\n  }\n}'))
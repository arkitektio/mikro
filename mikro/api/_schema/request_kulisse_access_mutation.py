from mikro.traits import MikroFetchable
from pydantic import AliasChoices, ConfigDict, Field
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_KulisseAccessGrant

class RequestKulisseAccessInput(_DeferredModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')

class KulisseAccessGrant(MikroFetchable, _DeferredModel):
    """Temporary S3 credentials for reading a kulisse model."""
    typename: Literal['KulisseAccessGrant'] = Field(alias='__typename', default='KulisseAccessGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    path: str
    key: str
    bucket: str
    region: str
    expires_in: int = Field(alias='expiresIn')
    store: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_KulisseAccessGrant
        name = 'KulisseAccessGrant'
        type = 'KulisseAccessGrant'

class RequestKulisseAccessMutation(_DeferredModel):
    """No documentation found for this operation."""
    request_kulisse_access: KulisseAccessGrant = Field(alias='requestKulisseAccess')
    'Request temporary S3 read credentials for a kulisse model'

    class Arguments(_DeferredModel):
        input: RequestKulisseAccessInput

    class Meta:
        document = '\n\n'.join((_fragment_KulisseAccessGrant, 'mutation RequestKulisseAccess($input: RequestKulisseAccessInput!) {\n  requestKulisseAccess(input: $input) {\n    ...KulisseAccessGrant\n    __typename\n  }\n}'))
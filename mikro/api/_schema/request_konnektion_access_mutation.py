from mikro.traits import MikroFetchable
from pydantic import AliasChoices, ConfigDict, Field
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_KonnektionAccessGrant

class RequestKonnektionAccessInput(_DeferredModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')

class KonnektionAccessGrant(MikroFetchable, _DeferredModel):
    """Temporary S3 credentials for reading a konnektion store. Covers the whole prefix, so one grant reads the manifest, both catalogs and every level."""
    typename: Literal['KonnektionAccessGrant'] = Field(alias='__typename', default='KonnektionAccessGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    expires_in: int = Field(alias='expiresIn')
    path: str
    key: str
    bucket: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_KonnektionAccessGrant
        name = 'KonnektionAccessGrant'
        type = 'KonnektionAccessGrant'

class RequestKonnektionAccessMutation(_DeferredModel):
    """No documentation found for this operation."""
    request_konnektion_access: KonnektionAccessGrant = Field(alias='requestKonnektionAccess')
    "Request temporary S3 read credentials covering a konnektion store's whole prefix"

    class Arguments(_DeferredModel):
        input: RequestKonnektionAccessInput

    class Meta:
        document = '\n\n'.join((_fragment_KonnektionAccessGrant, 'mutation RequestKonnektionAccess($input: RequestKonnektionAccessInput!) {\n  requestKonnektionAccess(input: $input) {\n    ...KonnektionAccessGrant\n    __typename\n  }\n}'))
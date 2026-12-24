from mikro.traits import MikroFetchable
from pydantic import AliasChoices, ConfigDict, Field
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_ZarrAccessGrant

class RequestZarrAccessInput(_DeferredModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')

class ZarrAccessGrant(MikroFetchable, _DeferredModel):
    """Temporary S3 credentials for reading a Zarr store."""
    typename: Literal['ZarrAccessGrant'] = Field(alias='__typename', default='ZarrAccessGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    expires_in: int = Field(alias='expiresIn')
    path: str
    key: str
    bucket: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ZarrAccessGrant
        name = 'ZarrAccessGrant'
        type = 'ZarrAccessGrant'

class RequestZarrAccessMutation(_DeferredModel):
    """No documentation found for this operation."""
    request_zarr_access: ZarrAccessGrant = Field(alias='requestZarrAccess')
    'Request temporary S3 read credentials for a Zarr store'

    class Arguments(_DeferredModel):
        input: RequestZarrAccessInput

    class Meta:
        document = '\n\n'.join((_fragment_ZarrAccessGrant, 'mutation RequestZarrAccess($input: RequestZarrAccessInput!) {\n  requestZarrAccess(input: $input) {\n    ...ZarrAccessGrant\n    __typename\n  }\n}'))
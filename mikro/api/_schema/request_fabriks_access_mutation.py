from mikro.traits import MikroFetchable
from pydantic import AliasChoices, ConfigDict, Field
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_FabriksAccessGrant

class RequestFabriksAccessInput(_DeferredModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')

class FabriksAccessGrant(MikroFetchable, _DeferredModel):
    """Temporary S3 credentials for reading a fabriks store. Covers the whole prefix, so one grant reads the manifest, both catalogs and every level."""
    typename: Literal['FabriksAccessGrant'] = Field(alias='__typename', default='FabriksAccessGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    expires_in: int = Field(alias='expiresIn')
    path: str
    key: str
    bucket: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_FabriksAccessGrant
        name = 'FabriksAccessGrant'
        type = 'FabriksAccessGrant'

class RequestFabriksAccessMutation(_DeferredModel):
    """No documentation found for this operation."""
    request_fabriks_access: FabriksAccessGrant = Field(alias='requestFabriksAccess')
    "Request temporary S3 read credentials covering a fabriks store's whole prefix"

    class Arguments(_DeferredModel):
        input: RequestFabriksAccessInput

    class Meta:
        document = '\n\n'.join((_fragment_FabriksAccessGrant, 'mutation RequestFabriksAccess($input: RequestFabriksAccessInput!) {\n  requestFabriksAccess(input: $input) {\n    ...FabriksAccessGrant\n    __typename\n  }\n}'))
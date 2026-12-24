from mikro.traits import MikroFetchable
from pydantic import AliasChoices, ConfigDict, Field
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_ParquetAccessGrant

class RequestParquetAccessInput(_DeferredModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')

class ParquetAccessGrant(MikroFetchable, _DeferredModel):
    """Temporary S3 credentials for reading a parquet object."""
    typename: Literal['ParquetAccessGrant'] = Field(alias='__typename', default='ParquetAccessGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    expires_in: int = Field(alias='expiresIn')
    path: str
    key: str
    bucket: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ParquetAccessGrant
        name = 'ParquetAccessGrant'
        type = 'ParquetAccessGrant'

class RequestParquetAccessMutation(_DeferredModel):
    """No documentation found for this operation."""
    request_parquet_access: ParquetAccessGrant = Field(alias='requestParquetAccess')
    'Request temporary S3 read credentials for a Parquet file'

    class Arguments(_DeferredModel):
        input: RequestParquetAccessInput

    class Meta:
        document = '\n\n'.join((_fragment_ParquetAccessGrant, 'mutation RequestParquetAccess($input: RequestParquetAccessInput!) {\n  requestParquetAccess(input: $input) {\n    ...ParquetAccessGrant\n    __typename\n  }\n}'))
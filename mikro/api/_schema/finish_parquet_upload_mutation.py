from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_ParquetStore
from .parquet_store import ParquetStore

class FinishParquetUploadInput(_DeferredModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = None
    'Default: True'

    @_signature_only
    def __init__(self, *, store_id: 'str', valid: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishParquetUploadMutation(_DeferredModel):
    """No documentation found for this operation."""
    finish_parquet_upload: ParquetStore = Field(alias='finishParquetUpload')
    'Finalize a Parquet upload after the client has written the object'

    class Arguments(_DeferredModel):
        input: FinishParquetUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_ParquetStore, 'mutation FinishParquetUpload($input: FinishParquetUploadInput!) {\n  finishParquetUpload(input: $input) {\n    ...ParquetStore\n    __typename\n  }\n}'))
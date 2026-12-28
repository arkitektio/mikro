from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .big_file_store import BigFileStore
from .documents import _fragment_BigFileStore

class FinishBigFileUploadInput(_DeferredModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = None
    'Default: True'

    @_signature_only
    def __init__(self, *, store_id: 'str', valid: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishBigfileUploadMutation(_DeferredModel):
    """No documentation found for this operation."""
    finish_bigfile_upload: BigFileStore = Field(alias='finishBigfileUpload')
    'Finalize a big file upload after the client has written the object'

    class Arguments(_DeferredModel):
        input: FinishBigFileUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_BigFileStore, 'mutation FinishBigfileUpload($input: FinishBigFileUploadInput!) {\n  finishBigfileUpload(input: $input) {\n    ...BigFileStore\n    __typename\n  }\n}'))
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault
from .big_file_store import BigFileStore
from .documents import _fragment_BigFileStore

class FinishBigFileUploadInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishBigfileUploadMutation(BaseModel):
    """No documentation found for this operation."""
    finish_bigfile_upload: BigFileStore = Field(alias='finishBigfileUpload')
    'Finalize a big file upload after the client has written the object'

    class Arguments(BaseModel):
        input: FinishBigFileUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_BigFileStore, 'mutation FinishBigfileUpload($input: FinishBigFileUploadInput!) {\n  finishBigfileUpload(input: $input) {\n    ...BigFileStore\n    __typename\n  }\n}'))
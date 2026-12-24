from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault
from .documents import _fragment_MediaStore
from .media_store import MediaStore

class FinishMediaUploadInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishMediaUploadMutation(BaseModel):
    """No documentation found for this operation."""
    finish_media_upload: MediaStore = Field(alias='finishMediaUpload')
    'Finalize a media upload after the client has written the object'

    class Arguments(BaseModel):
        input: FinishMediaUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_MediaStore, 'mutation FinishMediaUpload($input: FinishMediaUploadInput!) {\n  finishMediaUpload(input: $input) {\n    ...MediaStore\n    __typename\n  }\n}'))
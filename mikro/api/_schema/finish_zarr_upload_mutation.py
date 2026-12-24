from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault
from .documents import _fragment_ZarrStore
from .zarr_store import ZarrStore

class FinishZarrUploadInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishZarrUploadMutation(BaseModel):
    """No documentation found for this operation."""
    finish_zarr_upload: ZarrStore = Field(alias='finishZarrUpload')
    'Finalize a Zarr upload after the client has written the object'

    class Arguments(BaseModel):
        input: FinishZarrUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_ZarrStore, 'mutation FinishZarrUpload($input: FinishZarrUploadInput!) {\n  finishZarrUpload(input: $input) {\n    ...ZarrStore\n    __typename\n  }\n}'))
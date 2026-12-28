from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_ZarrStore
from .zarr_store import ZarrStore

class FinishZarrUploadInput(_DeferredModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = None
    'Default: True'

    @_signature_only
    def __init__(self, *, store_id: 'str', valid: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishZarrUploadMutation(_DeferredModel):
    """No documentation found for this operation."""
    finish_zarr_upload: ZarrStore = Field(alias='finishZarrUpload')
    'Finalize a Zarr upload after the client has written the object'

    class Arguments(_DeferredModel):
        input: FinishZarrUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_ZarrStore, 'mutation FinishZarrUpload($input: FinishZarrUploadInput!) {\n  finishZarrUpload(input: $input) {\n    ...ZarrStore\n    __typename\n  }\n}'))
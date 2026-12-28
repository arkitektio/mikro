from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_KonnektionStore
from .konnektion_store import KonnektionStore

class FinishKonnektionUploadInput(_DeferredModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = None
    'Default: True'

    @_signature_only
    def __init__(self, *, store_id: 'str', valid: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishKonnektionUploadMutation(_DeferredModel):
    """ Reads the store's `konnektion.json` and refuses a prefix without one -- which is exactly what an
 interrupted upload looks like, since the manifest is written last. So this is the completion
 protocol, not a formality, and the store it returns carries the grid and encoding it read."""
    finish_konnektion_upload: KonnektionStore = Field(alias='finishKonnektionUpload')
    "Finalize a konnektion upload. This reads the store's `konnektion.json` and refuses a prefix that has none -- which is what an interrupted upload looks like, since the manifest is written last"

    class Arguments(_DeferredModel):
        input: FinishKonnektionUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_KonnektionStore, 'mutation FinishKonnektionUpload($input: FinishKonnektionUploadInput!) {\n  finishKonnektionUpload(input: $input) {\n    ...KonnektionStore\n    __typename\n  }\n}'))
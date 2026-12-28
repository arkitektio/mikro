from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_FabriksStore
from .fabriks_store import FabriksStore

class FinishFabriksUploadInput(_DeferredModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = None
    'Default: True'

    @_signature_only
    def __init__(self, *, store_id: 'str', valid: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishFabriksUploadMutation(_DeferredModel):
    """ Reads the store's `fabriks.json` and refuses a prefix without one -- which is exactly what an
 interrupted upload looks like, since the manifest is written last. So this is the completion
 protocol, not a formality, and the store it returns carries the grid and encoding it read."""
    finish_fabriks_upload: FabriksStore = Field(alias='finishFabriksUpload')
    "Finalize a fabriks upload. This reads the store's `fabriks.json` and refuses a prefix that has none -- which is what an interrupted upload looks like, since the manifest is written last"

    class Arguments(_DeferredModel):
        input: FinishFabriksUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_FabriksStore, 'mutation FinishFabriksUpload($input: FinishFabriksUploadInput!) {\n  finishFabriksUpload(input: $input) {\n    ...FabriksStore\n    __typename\n  }\n}'))
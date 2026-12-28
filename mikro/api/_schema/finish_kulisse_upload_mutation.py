from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_KulisseStore
from .kulisse_store import KulisseStore

class FinishKulisseUploadInput(_DeferredModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = None
    'Default: True'

    @_signature_only
    def __init__(self, *, store_id: 'str', valid: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishKulisseUploadMutation(_DeferredModel):
    """ Reads the model's header and JSON chunk and refuses a file that is not a self-contained
 glTF 2.0 model; the store it returns carries the nodes, joints and bounds it read."""
    finish_kulisse_upload: KulisseStore = Field(alias='finishKulisseUpload')
    "Finalize a kulisse upload. This reads the model's header and JSON chunk, records what it says (bounds, nodes, joints) and refuses a file that is not a self-contained glTF 2.0 model"

    class Arguments(_DeferredModel):
        input: FinishKulisseUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_KulisseStore, 'mutation FinishKulisseUpload($input: FinishKulisseUploadInput!) {\n  finishKulisseUpload(input: $input) {\n    ...KulisseStore\n    __typename\n  }\n}'))
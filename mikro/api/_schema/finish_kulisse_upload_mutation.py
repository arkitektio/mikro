from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault
from .documents import _fragment_KulisseStore
from .kulisse_store import KulisseStore

class FinishKulisseUploadInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishKulisseUploadMutation(BaseModel):
    """ Reads the model's header and JSON chunk and refuses a file that is not a self-contained
 glTF 2.0 model; the store it returns carries the nodes, joints and bounds it read."""
    finish_kulisse_upload: KulisseStore = Field(alias='finishKulisseUpload')
    "Finalize a kulisse upload. This reads the model's header and JSON chunk, records what it says (bounds, nodes, joints) and refuses a file that is not a self-contained glTF 2.0 model"

    class Arguments(BaseModel):
        input: FinishKulisseUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_KulisseStore, 'mutation FinishKulisseUpload($input: FinishKulisseUploadInput!) {\n  finishKulisseUpload(input: $input) {\n    ...KulisseStore\n    __typename\n  }\n}'))
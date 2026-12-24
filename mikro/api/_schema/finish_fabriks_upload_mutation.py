from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault
from .documents import _fragment_FabriksStore
from .fabriks_store import FabriksStore

class FinishFabriksUploadInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishFabriksUploadMutation(BaseModel):
    """ Reads the store's `fabriks.json` and refuses a prefix without one -- which is exactly what an
 interrupted upload looks like, since the manifest is written last. So this is the completion
 protocol, not a formality, and the store it returns carries the grid and encoding it read."""
    finish_fabriks_upload: FabriksStore = Field(alias='finishFabriksUpload')
    "Finalize a fabriks upload. This reads the store's `fabriks.json` and refuses a prefix that has none -- which is what an interrupted upload looks like, since the manifest is written last"

    class Arguments(BaseModel):
        input: FinishFabriksUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_FabriksStore, 'mutation FinishFabriksUpload($input: FinishFabriksUploadInput!) {\n  finishFabriksUpload(input: $input) {\n    ...FabriksStore\n    __typename\n  }\n}'))
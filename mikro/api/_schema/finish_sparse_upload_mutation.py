from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_SparseStore
from .sparse_store import SparseStore

class FinishSparseUploadInput(_DeferredModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = None
    'Default: True'

    @_signature_only
    def __init__(self, *, store_id: 'str', valid: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishSparseUploadMutation(_DeferredModel):
    """No documentation found for this operation."""
    finish_sparse_upload: SparseStore = Field(alias='finishSparseUpload')
    "Finalize a sparse upload, which is when the group's own metadata is read. A missing encoding, a missing array, or an `indptr` whose length contradicts the declared shape are all refused here -- that is what an interrupted upload looks like, and catching it now beats a reader discovering it later"

    class Arguments(_DeferredModel):
        input: FinishSparseUploadInput

    class Meta:
        document = '\n\n'.join((_fragment_SparseStore, 'mutation FinishSparseUpload($input: FinishSparseUploadInput!) {\n  finishSparseUpload(input: $input) {\n    ...SparseStore\n    __typename\n  }\n}'))
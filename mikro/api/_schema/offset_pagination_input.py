from pydantic import BeforeValidator, ConfigDict
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only

class OffsetPaginationInput(_DeferredModel):
    """No documentation"""
    offset: Annotated[int | None, GraphQLDefault('0'), BeforeValidator(_not_null)] = None
    'Default: 0'
    limit: int | None = None

    @_signature_only
    def __init__(self, *, offset: 'int'=..., limit: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
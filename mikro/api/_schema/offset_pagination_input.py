from pydantic import ConfigDict
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel

class OffsetPaginationInput(_DeferredModel):
    """No documentation"""
    offset: Annotated[int | None, GraphQLDefault('0')] = None
    'Default: 0'
    limit: int | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
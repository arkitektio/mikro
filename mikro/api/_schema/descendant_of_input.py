from pydantic import BeforeValidator, ConfigDict
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only

class DescendantOfInput(_DeferredModel):
    """Where a lineage walk down starts: a dataset, or a lens' dataset"""
    dataset: ID | None = None
    lens: ID | None = None
    depth: Annotated[int | None, GraphQLDefault('5'), BeforeValidator(_not_null)] = None
    'Default: 5'

    @_signature_only
    def __init__(self, *, dataset: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, depth: 'int'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
from pydantic import ConfigDict
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteMentionInput(_DeferredModel):
    """Delete a mention by id"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
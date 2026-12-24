from collections.abc import Iterable
from pydantic import ConfigDict
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeviceComponentGroupInput(_DeferredModel):
    """Components of which at most one is engaged at a time"""
    name: str
    components: tuple[ID, ...]

    @_signature_only
    def __init__(self, *, name: 'str', components: 'Iterable[IDCoercible]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
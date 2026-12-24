from collections.abc import Iterable
from pydantic import BaseModel, ConfigDict
from rath.scalars import ID, IDCoercible
from .base import _signature_only

class DeviceComponentGroupInput(BaseModel):
    """Components of which at most one is engaged at a time"""
    name: str
    components: tuple[ID, ...]

    @_signature_only
    def __init__(self, *, name: 'str', components: 'Iterable[IDCoercible]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
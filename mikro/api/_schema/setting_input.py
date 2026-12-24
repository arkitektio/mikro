from kanne.scalars import GenericQuantity, GenericQuantityCoercible
from pydantic import ConfigDict
from .base import _DeferredModel, _signature_only

class SettingInput(_DeferredModel):
    """One named device setting with exactly one value slot filled: a quantity when the setting carries a unit, else a number, text or flag. A setting holding two values is two settings"""
    name: str
    quantity: GenericQuantity | None = None
    number: float | None = None
    text: str | None = None
    flag: bool | None = None

    @_signature_only
    def __init__(self, *, name: 'str', quantity: 'GenericQuantityCoercible | None'=None, number: 'float | None'=None, text: 'str | None'=None, flag: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
from collections.abc import Iterable
from pydantic import ConfigDict
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class SetupNeedInput(_DeferredModel):
    """The setup a protocol runs on: any one of `setups`, or of a setup of one of `categories`; both empty, any setup"""
    setups: tuple[ID, ...] | None = None
    categories: tuple[str, ...] | None = None

    @_signature_only
    def __init__(self, *, setups: 'Iterable[IDCoercible] | None'=None, categories: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
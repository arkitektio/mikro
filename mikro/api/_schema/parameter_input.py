from collections.abc import Iterable
from pydantic import ConfigDict
from .base import _DeferredModel, _signature_only
from .enums import ParameterType

class ChoiceInput(_DeferredModel):
    """One choice of a CHOICE: its value is what is stored, its label what is shown"""
    value: str
    label: str | None = None
    description: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class ParameterInput(_DeferredModel):
    """A parameter or attribute (a column): its key, type, how it reads, and what a value may be"""
    key: str
    type: ParameterType
    label: str | None = None
    description: str | None = None
    unit: str | None = None
    choices: tuple[ChoiceInput, ...] | None = None
    min: float | None = None
    max: float | None = None

    @_signature_only
    def __init__(self, *, key: 'str', type: 'ParameterType', label: 'str | None'=None, description: 'str | None'=None, unit: 'str | None'=None, choices: 'Iterable[ChoiceInput] | None'=None, min: 'float | None'=None, max: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
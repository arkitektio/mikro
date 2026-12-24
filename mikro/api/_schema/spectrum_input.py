from kanne.scalars import Length, LengthCoercible
from mikro.traits import RangeInputTrait
from pydantic import BaseModel, ConfigDict
from .base import _signature_only

class SpectrumInput(RangeInputTrait, BaseModel):
    """Spectral window for wavelength-dependent components."""
    min: Length
    max: Length

    @_signature_only
    def __init__(self, *, min: 'LengthCoercible', max: 'LengthCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
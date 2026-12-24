from collections.abc import Iterable
from kanne.scalars import Duration, DurationCoercible, Frequency, FrequencyCoercible, Length, LengthCoercible
from mikro.scalars import LengthRange
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .nominal_basis_input import NominalBasisInput
from .spectrum_input import SpectrumInput

class SourceNominalInput(_DeferredModel):
    """What LASER is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    wavelength: Length | None = Field(default=None, description="A source's line, e.g. '488 nm'")
    bandwidth: Length | None = Field(default=None, description='How broad a source is: the full width at half maximum')
    pulse_width: Duration | None = Field(validation_alias=AliasChoices('pulse_width', 'pulseWidth'), serialization_alias='pulseWidth', default=None, description="How long a pulse is, of a laser that knows only one length, e.g. '650 ps'")
    repetition_rate: Frequency | None = Field(validation_alias=AliasChoices('repetition_rate', 'repetitionRate'), serialization_alias='repetitionRate', default=None, description="How often a laser pulses that knows only one rate, e.g. '80 MHz'")
    tunable: 'SpectrumInput | None' = Field(default=None, description='The range a source can be tuned over')
    lamp_type: str | None = Field(validation_alias=AliasChoices('lamp_type', 'lampType'), serialization_alias='lampType', default=None, description="e.g. 'halogen', 'led'")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, wavelength: 'LengthCoercible | None'=None, bandwidth: 'LengthCoercible | None'=None, pulse_width: 'DurationCoercible | None'=None, repetition_rate: 'FrequencyCoercible | None'=None, tunable: 'SpectrumInput | LengthRange | None'=None, lamp_type: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
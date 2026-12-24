from collections.abc import Iterable
from kanne.scalars import Duration, DurationCoercible, Frequency, FrequencyCoercible, Length, LengthCoercible
from mikro.scalars import LengthRange
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from .base import _signature_only
from .enums import DetectorMode
from .nominal_basis_input import NominalBasisInput
from .spectrum_input import SpectrumInput

class NominalInput(BaseModel):
    """What a piece is sold as. Only the fields its kind has: LASER and LAMP wavelength/bandwidth/pulseWidth/repetitionRate/tunable/lampType; LENS focalLength/numericalAperture/magnification; OBJECTIVE magnification/designTubeLength/numericalAperture/immersion/workingDistance; FILTER bands; BEAM_SPLITTER reflects; WAVEPLATE retardance; PHASE_PLATE retardance/vortexCharge; DISPERSER lineSpacing/freeSpectralRange; DETECTOR elements/modes; CCD pixelSize/width/height/modes; every kind basis"""
    wavelength: Length | None = Field(default=None, description="A source's line, e.g. '488 nm'")
    bandwidth: Length | None = Field(default=None, description='How broad a source is: the full width at half maximum')
    pulse_width: Duration | None = Field(validation_alias=AliasChoices('pulse_width', 'pulseWidth'), serialization_alias='pulseWidth', default=None, description="How long a pulse is, of a laser that knows only one length, e.g. '650 ps'")
    repetition_rate: Frequency | None = Field(validation_alias=AliasChoices('repetition_rate', 'repetitionRate'), serialization_alias='repetitionRate', default=None, description="How often a laser pulses that knows only one rate, e.g. '80 MHz'")
    tunable: 'SpectrumInput | None' = Field(default=None, description='The range a source can be tuned over')
    lamp_type: str | None = Field(validation_alias=AliasChoices('lamp_type', 'lampType'), serialization_alias='lampType', default=None, description="e.g. 'halogen', 'led'")
    focal_length: Length | None = Field(validation_alias=AliasChoices('focal_length', 'focalLength'), serialization_alias='focalLength', default=None, description="A lens' focal length")
    numerical_aperture: float | None = Field(validation_alias=AliasChoices('numerical_aperture', 'numericalAperture'), serialization_alias='numericalAperture', default=None, description='Numerical aperture')
    magnification: float | None = Field(default=None, description="An objective's engraved magnification, or a camera adapter's")
    design_tube_length: Length | None = Field(validation_alias=AliasChoices('design_tube_length', 'designTubeLength'), serialization_alias='designTubeLength', default=None, description="The tube lens an objective's magnification is engraved for, e.g. '200 mm'")
    immersion: str | None = Field(default=None, description='The medium an objective is made for')
    working_distance: Length | None = Field(validation_alias=AliasChoices('working_distance', 'workingDistance'), serialization_alias='workingDistance', default=None, description='Working distance')
    bands: tuple['SpectrumInput', ...] | None = Field(default=None, description='What a filter lets through')
    reflects: float | None = Field(default=None, description='The fraction a splitter reflects, 0-1')
    pixel_size: Length | None = Field(validation_alias=AliasChoices('pixel_size', 'pixelSize'), serialization_alias='pixelSize', default=None, description="A camera's physical pixel, unbinned")
    width: int | None = Field(default=None, description='Pixels across')
    height: int | None = Field(default=None, description='Pixels down')
    retardance: float | None = Field(default=None, description="Retardance in waves: a waveplate's, or a phase ring's")
    vortex_charge: int | None = Field(validation_alias=AliasChoices('vortex_charge', 'vortexCharge'), serialization_alias='vortexCharge', default=None, description='Turns of phase a vortex plate adds around the axis: 1 makes a doughnut beam')
    line_spacing: Length | None = Field(validation_alias=AliasChoices('line_spacing', 'lineSpacing'), serialization_alias='lineSpacing', default=None, description='From one line of a grating to the next')
    free_spectral_range: Frequency | None = Field(validation_alias=AliasChoices('free_spectral_range', 'freeSpectralRange'), serialization_alias='freeSpectralRange', default=None, description="After how much an etalon's spectrum repeats")
    elements: int | None = Field(default=None, description='How many detectors are read as this one: 32 for an Airyscan')
    modes: tuple[DetectorMode, ...] | None = Field(default=None, description='The modes a detector or camera can work in. One: it can only ever work in that')
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')

    @_signature_only
    def __init__(self, *, wavelength: 'LengthCoercible | None'=None, bandwidth: 'LengthCoercible | None'=None, pulse_width: 'DurationCoercible | None'=None, repetition_rate: 'FrequencyCoercible | None'=None, tunable: 'SpectrumInput | LengthRange | None'=None, lamp_type: 'str | None'=None, focal_length: 'LengthCoercible | None'=None, numerical_aperture: 'float | None'=None, magnification: 'float | None'=None, design_tube_length: 'LengthCoercible | None'=None, immersion: 'str | None'=None, working_distance: 'LengthCoercible | None'=None, bands: 'Iterable[SpectrumInput | LengthRange] | None'=None, reflects: 'float | None'=None, pixel_size: 'LengthCoercible | None'=None, width: 'int | None'=None, height: 'int | None'=None, retardance: 'float | None'=None, vortex_charge: 'int | None'=None, line_spacing: 'LengthCoercible | None'=None, free_spectral_range: 'FrequencyCoercible | None'=None, elements: 'int | None'=None, modes: 'Iterable[DetectorMode] | None'=None, basis: 'Iterable[NominalBasisInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
NominalInput.model_rebuild()
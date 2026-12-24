from collections.abc import Iterable
from kanne.scalars import Angle, AngleCoercible, Duration, DurationCoercible, ElectricPotential, ElectricPotentialCoercible, Frequency, FrequencyCoercible, Length, LengthCoercible, Power, PowerCoercible, Temperature, TemperatureCoercible
from mikro.scalars import LengthRange
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from .base import _signature_only
from .detector_gate_input import DetectorGateInput
from .enums import DetectorMode
from .setting_input import SettingInput
from .spectrum_input import SpectrumInput
from .stage_state_input import StageStateInput

class ElementConfigInput(BaseModel):
    """How an element was set. Only the fields its kind has: LASER and LAMP wavelength/power/intensity/repetitionRate/pulseWidth/pulseDelay; FILTER band/transmission; DETECTOR and CCD mode/exposure/gain/offset/voltage/binning/gate/deadTime/timeResolution; SCANNER zoom/dwellTime/averaging/bidirectional; OBJECTIVE focus/correctionCollar/iris; PINHOLE and APERTURE diameter/innerDiameter; POLARIZER and WAVEPLATE angle; MODULATOR transmission/period/angle/phase/frequency; STAGE position; SAMPLE temperature/humidity/co2; CUSTOM settings"""
    wavelength: Length | None = Field(default=None, description='The wavelength emitted')
    power: Power | None = Field(default=None, description="Output power, e.g. '20 mW'")
    intensity: float | None = Field(default=None, description='Relative intensity, 0-1')
    repetition_rate: Frequency | None = Field(validation_alias=AliasChoices('repetition_rate', 'repetitionRate'), serialization_alias='repetitionRate', default=None, description='Pulse repetition rate')
    pulse_width: Duration | None = Field(validation_alias=AliasChoices('pulse_width', 'pulseWidth'), serialization_alias='pulseWidth', default=None, description="How long each pulse is, e.g. '100 ps'")
    pulse_delay: Duration | None = Field(validation_alias=AliasChoices('pulse_delay', 'pulseDelay'), serialization_alias='pulseDelay', default=None, description="When it fires, on the clock a detector's gate counts from")
    band: 'SpectrumInput | None' = Field(default=None, description='What a tunable filter let through')
    transmission: float | None = Field(default=None, description='Fraction let through, 0-1')
    mode: DetectorMode | None = Field(default=None, description='The mode a detector worked in, of those it has')
    exposure: Duration | None = Field(default=None, description='Exposure')
    gain: float | None = Field(default=None, description='Gain')
    offset: float | None = Field(default=None, description='Offset')
    voltage: ElectricPotential | None = Field(default=None, description='Detector voltage')
    binning: int | None = Field(default=None, description='Binning')
    gate: DetectorGateInput | None = Field(default=None, description='When it counted, within each laser period')
    dead_time: Duration | None = Field(validation_alias=AliasChoices('dead_time', 'deadTime'), serialization_alias='deadTime', default=None, description='How long it is blind after a photon')
    time_resolution: Duration | None = Field(validation_alias=AliasChoices('time_resolution', 'timeResolution'), serialization_alias='timeResolution', default=None, description="How finely a photon's arrival was timed (FLIM)")
    zoom: float | None = Field(default=None, description='Scan zoom')
    dwell_time: Duration | None = Field(validation_alias=AliasChoices('dwell_time', 'dwellTime'), serialization_alias='dwellTime', default=None, description='Pixel dwell time')
    averaging: int | None = Field(default=None, description='Averages per line or frame')
    bidirectional: bool | None = Field(default=None, description='Scanned both ways')
    focus: Length | None = Field(default=None, description='The focus drive, when the objective moves. When the stage does, its `position.z`')
    correction_collar: Length | None = Field(validation_alias=AliasChoices('correction_collar', 'correctionCollar'), serialization_alias='correctionCollar', default=None, description='Correction collar, as the coverslip thickness')
    iris: Length | None = Field(default=None, description='Objective iris diameter')
    diameter: Length | None = Field(default=None, description='Pinhole or aperture diameter')
    inner_diameter: Length | None = Field(validation_alias=AliasChoices('inner_diameter', 'innerDiameter'), serialization_alias='innerDiameter', default=None, description='Up to where a ring stop blocks the light: dark field, phase contrast')
    angle: Angle | None = Field(default=None, description="Rotation of a polarizer or waveplate, or of a modulator's stripes")
    period: Length | None = Field(default=None, description='From one stripe of a modulator to the next, at the sample')
    phase: Angle | None = Field(default=None, description="How far a modulator's stripes are shifted; 360 deg is one period")
    frequency: Frequency | None = Field(default=None, description='How fast a modulator switches the beam')
    position: 'StageStateInput | None' = Field(default=None, description='Where the stage was, as it reads')
    temperature: Temperature | None = Field(default=None, description="Around the sample, e.g. '37 degC'")
    humidity: float | None = Field(default=None, description='Relative humidity, 0-1')
    co2: float | None = Field(default=None, description='CO2 fraction, 0-1')
    settings: tuple['SettingInput', ...] | None = Field(default=None, description='Named settings of a CUSTOM element')

    @_signature_only
    def __init__(self, *, wavelength: 'LengthCoercible | None'=None, power: 'PowerCoercible | None'=None, intensity: 'float | None'=None, repetition_rate: 'FrequencyCoercible | None'=None, pulse_width: 'DurationCoercible | None'=None, pulse_delay: 'DurationCoercible | None'=None, band: 'SpectrumInput | LengthRange | None'=None, transmission: 'float | None'=None, mode: 'DetectorMode | None'=None, exposure: 'DurationCoercible | None'=None, gain: 'float | None'=None, offset: 'float | None'=None, voltage: 'ElectricPotentialCoercible | None'=None, binning: 'int | None'=None, gate: 'DetectorGateInput | None'=None, dead_time: 'DurationCoercible | None'=None, time_resolution: 'DurationCoercible | None'=None, zoom: 'float | None'=None, dwell_time: 'DurationCoercible | None'=None, averaging: 'int | None'=None, bidirectional: 'bool | None'=None, focus: 'LengthCoercible | None'=None, correction_collar: 'LengthCoercible | None'=None, iris: 'LengthCoercible | None'=None, diameter: 'LengthCoercible | None'=None, inner_diameter: 'LengthCoercible | None'=None, angle: 'AngleCoercible | None'=None, period: 'LengthCoercible | None'=None, phase: 'AngleCoercible | None'=None, frequency: 'FrequencyCoercible | None'=None, position: 'StageStateInput | None'=None, temperature: 'TemperatureCoercible | None'=None, humidity: 'float | None'=None, co2: 'float | None'=None, settings: 'Iterable[SettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
ElementConfigInput.model_rebuild()
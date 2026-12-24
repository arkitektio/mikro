from collections.abc import Iterable
from kanne.scalars import Angle, AngleCoercible, Duration, DurationCoercible, ElectricalResistance, ElectricalResistanceCoercible, Frequency, FrequencyCoercible, GenericQuantity, GenericQuantityCoercible, Length, LengthCoercible, MagneticFluxDensity, MagneticFluxDensityCoercible
from mikro.scalars import LengthRange
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .enums import Aberration, CoilType, ColumnPosition, DetectorMode, DetectorType, ElectrodeType, EmitterType, MrNucleus
from .nominal_basis_input import NominalBasisInput
from .setting_input import SettingInput
from .spectrum_input import SpectrumInput

class NominalInput(_DeferredModel):
    """What a piece is sold as. Only the fields its kind has: LASER and LAMP wavelength/bandwidth/pulseWidth/repetitionRate/tunable/lampType; LENS focalLength/numericalAperture/magnification; OBJECTIVE magnification/designTubeLength/numericalAperture/immersion/workingDistance; FILTER bands/material/thickness; BEAM_SPLITTER reflects; WAVEPLATE retardance; PHASE_PLATE retardance/vortexCharge; DISPERSER lineSpacing/freeSpectralRange; DETECTOR elements/modes/detectorType/pixelSize/rows; CCD and CAMERA pixelSize/width/height/modes/detectorType; the other kinds of an instrument's parts as their own inputs say; every kind basis"""
    wavelength: Length | None = Field(default=None, description="A source's line, e.g. '488 nm'")
    bandwidth: Length | None = Field(default=None, description='How broad a source is: the full width at half maximum')
    pulse_width: Duration | None = Field(validation_alias=AliasChoices('pulse_width', 'pulseWidth'), serialization_alias='pulseWidth', default=None, description="How long a pulse is, of a laser that knows only one length, e.g. '650 ps'")
    repetition_rate: Frequency | None = Field(validation_alias=AliasChoices('repetition_rate', 'repetitionRate'), serialization_alias='repetitionRate', default=None, description="How often a laser pulses that knows only one rate, e.g. '80 MHz'")
    tunable: 'SpectrumInput | None' = Field(default=None, description='The range a source can be tuned over')
    lamp_type: str | None = Field(validation_alias=AliasChoices('lamp_type', 'lampType'), serialization_alias='lampType', default=None, description="e.g. 'halogen', 'led'")
    focal_length: Length | None = Field(validation_alias=AliasChoices('focal_length', 'focalLength'), serialization_alias='focalLength', default=None, description="A lens' focal length, of glass or an electron lens")
    numerical_aperture: float | None = Field(validation_alias=AliasChoices('numerical_aperture', 'numericalAperture'), serialization_alias='numericalAperture', default=None, description='Numerical aperture')
    magnification: float | None = Field(default=None, description="An objective's engraved magnification, or a camera adapter's")
    design_tube_length: Length | None = Field(validation_alias=AliasChoices('design_tube_length', 'designTubeLength'), serialization_alias='designTubeLength', default=None, description="The tube lens an objective's magnification is engraved for, e.g. '200 mm'")
    immersion: str | None = Field(default=None, description='The medium an objective is made for')
    working_distance: Length | None = Field(validation_alias=AliasChoices('working_distance', 'workingDistance'), serialization_alias='workingDistance', default=None, description='Working distance')
    bands: tuple['SpectrumInput', ...] | None = Field(default=None, description='What a filter lets through')
    reflects: float | None = Field(default=None, description='The fraction a splitter reflects, 0-1')
    pixel_size: Length | None = Field(validation_alias=AliasChoices('pixel_size', 'pixelSize'), serialization_alias='pixelSize', default=None, description="A camera's or detector's physical pixel, unbinned")
    width: int | None = Field(default=None, description='Pixels across')
    height: int | None = Field(default=None, description='Pixels down')
    retardance: float | None = Field(default=None, description="Retardance in waves: a waveplate's, or a phase ring's")
    vortex_charge: int | None = Field(validation_alias=AliasChoices('vortex_charge', 'vortexCharge'), serialization_alias='vortexCharge', default=None, description='Turns of phase a vortex plate adds around the axis: 1 makes a doughnut beam')
    line_spacing: Length | None = Field(validation_alias=AliasChoices('line_spacing', 'lineSpacing'), serialization_alias='lineSpacing', default=None, description='From one line of a grating to the next')
    free_spectral_range: Frequency | None = Field(validation_alias=AliasChoices('free_spectral_range', 'freeSpectralRange'), serialization_alias='freeSpectralRange', default=None, description="After how much an etalon's spectrum repeats")
    elements: int | None = Field(default=None, description='How many detectors are read as this one: 32 for an Airyscan')
    modes: tuple[DetectorMode, ...] | None = Field(default=None, description='The modes a detector or camera can work in. One: it can only ever work in that')
    detector_type: DetectorType | None = Field(validation_alias=AliasChoices('detector_type', 'detectorType'), serialization_alias='detectorType', default=None, description='How a detector or camera turns what hits it into a signal')
    rows: int | None = Field(default=None, description="How many rows of pixels a CT scanner's detector has")
    material: str | None = Field(default=None, description="What an electron source's tip, an X-ray tube's anode or a filter's sheet is of, e.g. 'W'")
    thickness: Length | None = Field(default=None, description="How thick a filter's sheet is")
    diameter: Length | None = Field(default=None, description="The diameter of an aperture's hole")
    column: ColumnPosition | None = Field(default=None, description='Where in an electron column it acts, or for an aperture: which lens it belongs to')
    emitter: EmitterType | None = Field(default=None, description='How an electron source frees its electrons')
    energy_spread: GenericQuantity | None = Field(validation_alias=AliasChoices('energy_spread', 'energySpread'), serialization_alias='energySpread', default=None, description="The width of the beam's energies, e.g. '0.7 eV'")
    spherical_aberration: Length | None = Field(validation_alias=AliasChoices('spherical_aberration', 'sphericalAberration'), serialization_alias='sphericalAberration', default=None, description="An electron lens's Cs, e.g. '2.7 mm'")
    chromatic_aberration: Length | None = Field(validation_alias=AliasChoices('chromatic_aberration', 'chromaticAberration'), serialization_alias='chromaticAberration', default=None, description="An electron lens's Cc")
    corrects: tuple[Aberration, ...] | None = Field(default=None, description='What a corrector takes away')
    in_column: bool | None = Field(validation_alias=AliasChoices('in_column', 'inColumn'), serialization_alias='inColumn', default=None, description='Whether an energy filter is in the column, and not behind it')
    species: str | None = Field(default=None, description="The ions a column sends, e.g. 'Ga'")
    field_strength: MagneticFluxDensity | None = Field(validation_alias=AliasChoices('field_strength', 'fieldStrength'), serialization_alias='fieldStrength', default=None, description="A magnet's field, e.g. '3 T'")
    bore: Length | None = Field(default=None, description="How wide a magnet's or a gantry's opening is")
    max_amplitude: GenericQuantity | None = Field(validation_alias=AliasChoices('max_amplitude', 'maxAmplitude'), serialization_alias='maxAmplitude', default=None, description="The strongest gradient per axis, e.g. '45 mT/m'")
    max_slew_rate: GenericQuantity | None = Field(validation_alias=AliasChoices('max_slew_rate', 'maxSlewRate'), serialization_alias='maxSlewRate', default=None, description="How fast a gradient rises, e.g. '200 T/m/s'")
    coil_type: CoilType | None = Field(validation_alias=AliasChoices('coil_type', 'coilType'), serialization_alias='coilType', default=None, description='How a coil is built')
    transmits: bool | None = Field(default=None, description='Whether a coil sends pulses. Null: not stated')
    receives: bool | None = Field(default=None, description='Whether a coil hears echoes. Null: not stated')
    channels: int | None = Field(default=None, description='How many channels a coil receives with')
    nuclei: tuple[MrNucleus, ...] | None = Field(default=None, description='The nuclei a coil is tuned to')
    electrode_type: ElectrodeType | None = Field(validation_alias=AliasChoices('electrode_type', 'electrodeType'), serialization_alias='electrodeType', default=None, description='What sort of electrode it is')
    resistance: ElectricalResistance | None = Field(default=None, description="An electrode's resistance in the bath, before it was sealed, e.g. '5 Mohm'")
    contacts: int | None = Field(default=None, description='How many contacts an electrode has')
    filling: str | None = Field(default=None, description='What a pipette is filled with, as the lab names it')
    bits: int | None = Field(default=None, description='How finely a digitizer reads, e.g. 16')
    max_tilt: Angle | None = Field(validation_alias=AliasChoices('max_tilt', 'maxTilt'), serialization_alias='maxTilt', default=None, description="How far a stage tilts, e.g. '70 deg'")
    cryo: bool | None = Field(default=None, description='Whether a stage is cooled for frozen specimens. Null: not stated')
    specs: tuple['SettingInput', ...] | None = Field(default=None, description="What a CUSTOM part is sold as, under the maker's own names")
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')

    @_signature_only
    def __init__(self, *, wavelength: 'LengthCoercible | None'=None, bandwidth: 'LengthCoercible | None'=None, pulse_width: 'DurationCoercible | None'=None, repetition_rate: 'FrequencyCoercible | None'=None, tunable: 'SpectrumInput | LengthRange | None'=None, lamp_type: 'str | None'=None, focal_length: 'LengthCoercible | None'=None, numerical_aperture: 'float | None'=None, magnification: 'float | None'=None, design_tube_length: 'LengthCoercible | None'=None, immersion: 'str | None'=None, working_distance: 'LengthCoercible | None'=None, bands: 'Iterable[SpectrumInput | LengthRange] | None'=None, reflects: 'float | None'=None, pixel_size: 'LengthCoercible | None'=None, width: 'int | None'=None, height: 'int | None'=None, retardance: 'float | None'=None, vortex_charge: 'int | None'=None, line_spacing: 'LengthCoercible | None'=None, free_spectral_range: 'FrequencyCoercible | None'=None, elements: 'int | None'=None, modes: 'Iterable[DetectorMode] | None'=None, detector_type: 'DetectorType | None'=None, rows: 'int | None'=None, material: 'str | None'=None, thickness: 'LengthCoercible | None'=None, diameter: 'LengthCoercible | None'=None, column: 'ColumnPosition | None'=None, emitter: 'EmitterType | None'=None, energy_spread: 'GenericQuantityCoercible | None'=None, spherical_aberration: 'LengthCoercible | None'=None, chromatic_aberration: 'LengthCoercible | None'=None, corrects: 'Iterable[Aberration] | None'=None, in_column: 'bool | None'=None, species: 'str | None'=None, field_strength: 'MagneticFluxDensityCoercible | None'=None, bore: 'LengthCoercible | None'=None, max_amplitude: 'GenericQuantityCoercible | None'=None, max_slew_rate: 'GenericQuantityCoercible | None'=None, coil_type: 'CoilType | None'=None, transmits: 'bool | None'=None, receives: 'bool | None'=None, channels: 'int | None'=None, nuclei: 'Iterable[MrNucleus] | None'=None, electrode_type: 'ElectrodeType | None'=None, resistance: 'ElectricalResistanceCoercible | None'=None, contacts: 'int | None'=None, filling: 'str | None'=None, bits: 'int | None'=None, max_tilt: 'AngleCoercible | None'=None, cryo: 'bool | None'=None, specs: 'Iterable[SettingInput] | None'=None, basis: 'Iterable[NominalBasisInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
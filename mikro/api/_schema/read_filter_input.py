from collections.abc import Iterable
from mikro.scalars import PlainValue, QuantityOrNumber, ValueRange
from mikro.traits import RangeInputTrait
from pydantic import AliasChoices, ConfigDict, Field
from typing import Annotated, Literal
from .base import _DeferredModel, _signature_only
from .enums import ClaimKind

class AmplifierFilterInput(_DeferredModel):
    """The fields AMPLIFIER reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['AMPLIFIER'] = Field(default='AMPLIFIER')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    clamp: tuple[str, ...] | None = Field(default=None, description='(HEADSTAGE, AMPLIFIER) What it held, and so what it left to the cell: VOLTAGE_CLAMP, CURRENT_CLAMP, ZERO_CURRENT. Any of these')
    voltage: 'RangeInput | None' = Field(default=None, description="(DETECTOR, CAMERA, ELECTRON_SOURCE, ION_COLUMN, XRAY_TUBE, COIL, HEADSTAGE, AMPLIFIER, STIMULATOR) Its voltage: a detector's, or what an MR pulse was sent with, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'RangeInput | None' = Field(default=None, description="(ELECTRON_SOURCE, ELECTRON_LENS, ION_COLUMN, XRAY_TUBE, HEADSTAGE, AMPLIFIER, STIMULATOR) The current of its beam, e.g. '50 pA', of its tube, e.g. '250 mA', or through its lens, or what a cell was held at, e.g. '-50 pA'")
    gain: 'RangeInput | None' = Field(default=None, description='(DETECTOR, CAMERA, HEADSTAGE, AMPLIFIER) Its gain')
    high_pass: 'RangeInput | None' = Field(validation_alias=AliasChoices('high_pass', 'highPass'), serialization_alias='highPass', default=None, description="(HEADSTAGE, AMPLIFIER) What is slower than this it took out of the signal, e.g. '300 Hz'")
    low_pass: 'RangeInput | None' = Field(validation_alias=AliasChoices('low_pass', 'lowPass'), serialization_alias='lowPass', default=None, description="(HEADSTAGE, AMPLIFIER) What is faster than this it took out of the signal, e.g. '10 kHz'")
    series_compensation: 'RangeInput | None' = Field(validation_alias=AliasChoices('series_compensation', 'seriesCompensation'), serialization_alias='seriesCompensation', default=None, description='(HEADSTAGE, AMPLIFIER) The share of the series resistance it made up for, 0-1')
    capacitance_compensation: 'RangeInput | None' = Field(validation_alias=AliasChoices('capacitance_compensation', 'capacitanceCompensation'), serialization_alias='capacitanceCompensation', default=None, description="(HEADSTAGE, AMPLIFIER) The capacitance of the cell it was set to make up for, e.g. '25 pF'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['AMPLIFIER']"='AMPLIFIER', named: 'Iterable[NamedFilterInput] | None'=None, clamp: 'Iterable[str] | None'=None, voltage: 'RangeInput | ValueRange | None'=None, current: 'RangeInput | ValueRange | None'=None, gain: 'RangeInput | ValueRange | None'=None, high_pass: 'RangeInput | ValueRange | None'=None, low_pass: 'RangeInput | ValueRange | None'=None, series_compensation: 'RangeInput | ValueRange | None'=None, capacitance_compensation: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ApertureFilterInput(_DeferredModel):
    """The fields APERTURE reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['APERTURE'] = Field(default='APERTURE')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    diameter: 'RangeInput | None' = Field(default=None, description='(PINHOLE, APERTURE) Its diameter')
    column: tuple[str, ...] | None = Field(default=None, description='(APERTURE, CORRECTOR, ELECTRON_LENS) Where in an electron column it acts, or for an aperture: which lens it belongs to. Any of these')
    inner_diameter: 'RangeInput | None' = Field(validation_alias=AliasChoices('inner_diameter', 'innerDiameter'), serialization_alias='innerDiameter', default=None, description='(PINHOLE, APERTURE) Up to where a ring blocks the light')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['APERTURE']"='APERTURE', named: 'Iterable[NamedFilterInput] | None'=None, diameter: 'RangeInput | ValueRange | None'=None, column: 'Iterable[str] | None'=None, inner_diameter: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BathFilterInput(_DeferredModel):
    """The fields BATH reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['BATH'] = Field(default='BATH')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    temperature: 'RangeInput | None' = Field(default=None, description='(STAGE, BATH) The temperature it kept')
    solution: tuple[str, ...] | None = Field(default=None, description='(BATH) The solution that ran through it, as the lab names it. Any of these')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['BATH']"='BATH', named: 'Iterable[NamedFilterInput] | None'=None, temperature: 'RangeInput | ValueRange | None'=None, solution: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BeamSplitterFilterInput(_DeferredModel):
    """The fields BEAM_SPLITTER reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['BEAM_SPLITTER'] = Field(default='BEAM_SPLITTER')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    reflects: 'RangeInput | None' = Field(default=None, description='(BEAM_SPLITTER) The fraction a splitter reflects, 0-1')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['BEAM_SPLITTER']"='BEAM_SPLITTER', named: 'Iterable[NamedFilterInput] | None'=None, reflects: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CameraFilterInput(_DeferredModel):
    """The fields CAMERA reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['CAMERA'] = Field(default='CAMERA')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    pixel_size: 'RangeInput | None' = Field(validation_alias=AliasChoices('pixel_size', 'pixelSize'), serialization_alias='pixelSize', default=None, description="(DETECTOR, CAMERA) A camera's or detector's physical pixel, unbinned")
    width: 'RangeInput | None' = Field(default=None, description='(CAMERA) Pixels across')
    height: 'RangeInput | None' = Field(default=None, description='(CAMERA) Pixels down')
    modes: tuple[str, ...] | None = Field(default=None, description='(DETECTOR, CAMERA) The modes a detector or camera can work in. One: it can only ever work in that. Any of these')
    detector_type: tuple[str, ...] | None = Field(validation_alias=AliasChoices('detector_type', 'detectorType'), serialization_alias='detectorType', default=None, description='(DETECTOR, CAMERA) How a detector or camera turns what hits it into a signal. Any of these')
    mode: tuple[str, ...] | None = Field(default=None, description='(DETECTOR, CAMERA) What made it report: INTEGRATING, COUNTING, CHANGES. One of the `modes` its part has, where those are known; a part that has only one need not say it. Any of these')
    gain: 'RangeInput | None' = Field(default=None, description='(DETECTOR, CAMERA, HEADSTAGE, AMPLIFIER) Its gain')
    offset: 'RangeInput | None' = Field(default=None, description='(DETECTOR, CAMERA) Its offset')
    voltage: 'RangeInput | None' = Field(default=None, description="(DETECTOR, CAMERA, ELECTRON_SOURCE, ION_COLUMN, XRAY_TUBE, COIL, HEADSTAGE, AMPLIFIER, STIMULATOR) Its voltage: a detector's, or what an MR pulse was sent with, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    binning: 'RangeInput | None' = Field(default=None, description='(DETECTOR, CAMERA) Its binning')
    dead_time: 'RangeInput | None' = Field(validation_alias=AliasChoices('dead_time', 'deadTime'), serialization_alias='deadTime', default=None, description='(DETECTOR, CAMERA) How long it is blind after a photon')
    time_resolution: 'RangeInput | None' = Field(validation_alias=AliasChoices('time_resolution', 'timeResolution'), serialization_alias='timeResolution', default=None, description="(DETECTOR, CAMERA) How finely a photon's arrival was timed")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CAMERA']"='CAMERA', named: 'Iterable[NamedFilterInput] | None'=None, pixel_size: 'RangeInput | ValueRange | None'=None, width: 'RangeInput | ValueRange | None'=None, height: 'RangeInput | ValueRange | None'=None, modes: 'Iterable[str] | None'=None, detector_type: 'Iterable[str] | None'=None, mode: 'Iterable[str] | None'=None, gain: 'RangeInput | ValueRange | None'=None, offset: 'RangeInput | ValueRange | None'=None, voltage: 'RangeInput | ValueRange | None'=None, binning: 'RangeInput | ValueRange | None'=None, dead_time: 'RangeInput | ValueRange | None'=None, time_resolution: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChangerFilterInput(_DeferredModel):
    """The fields CHANGER reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['CHANGER'] = Field(default='CHANGER')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    slot: tuple[str, ...] | None = Field(default=None, description='(CHANGER) The slot it was at, by its name. Any of these')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CHANGER']"='CHANGER', named: 'Iterable[NamedFilterInput] | None'=None, slot: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CoilFilterInput(_DeferredModel):
    """The fields COIL reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['COIL'] = Field(default='COIL')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    coil_type: tuple[str, ...] | None = Field(validation_alias=AliasChoices('coil_type', 'coilType'), serialization_alias='coilType', default=None, description='(COIL) How a coil is built. Any of these')
    transmits: bool | None = Field(default=None, description='(COIL) Whether a coil sends pulses. Null: not stated')
    receives: bool | None = Field(default=None, description='(COIL) Whether a coil hears echoes. Null: not stated')
    channels: 'RangeInput | None' = Field(default=None, description='(COIL) How many channels a coil receives with')
    nuclei: tuple[str, ...] | None = Field(default=None, description='(COIL) The nuclei a coil is tuned to. Any of these')
    voltage: 'RangeInput | None' = Field(default=None, description="(DETECTOR, CAMERA, ELECTRON_SOURCE, ION_COLUMN, XRAY_TUBE, COIL, HEADSTAGE, AMPLIFIER, STIMULATOR) Its voltage: a detector's, or what an MR pulse was sent with, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    reference_voltage: 'RangeInput | None' = Field(validation_alias=AliasChoices('reference_voltage', 'referenceVoltage'), serialization_alias='referenceVoltage', default=None, description="(COIL) What it was calibrated to need for a standard pulse, e.g. '213.4 V'")
    elements: tuple[str, ...] | None = Field(default=None, description="(COIL) Which of its elements were used, as the scanner names them, e.g. 'HEA;HEP'. Any of these")
    role: tuple[str, ...] | None = Field(default=None, description='(LASER, LAMP, GRADIENT, COIL) What it was there for, as a HOLD or an edge says: any of these, e.g. DEPLETION')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['COIL']"='COIL', named: 'Iterable[NamedFilterInput] | None'=None, coil_type: 'Iterable[str] | None'=None, transmits: 'bool | None'=None, receives: 'bool | None'=None, channels: 'RangeInput | ValueRange | None'=None, nuclei: 'Iterable[str] | None'=None, voltage: 'RangeInput | ValueRange | None'=None, reference_voltage: 'RangeInput | ValueRange | None'=None, elements: 'Iterable[str] | None'=None, role: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ConsoleFilterInput(_DeferredModel):
    """The fields CONSOLE reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['CONSOLE'] = Field(default='CONSOLE')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    imaging_frequency: 'RangeInput | None' = Field(validation_alias=AliasChoices('imaging_frequency', 'imagingFrequency'), serialization_alias='imagingFrequency', default=None, description='(CONSOLE) The resonance frequency it was tuned to')
    nucleus: tuple[str, ...] | None = Field(default=None, description='(CONSOLE) The nucleus it was tuned to: H1, H2, HE3, LI7, C13, O17, F19, NA23, P31, XE129. Any of these')
    pressure: 'RangeInput | None' = Field(default=None, description='(CONSOLE) The pressure in its chamber')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CONSOLE']"='CONSOLE', named: 'Iterable[NamedFilterInput] | None'=None, imaging_frequency: 'RangeInput | ValueRange | None'=None, nucleus: 'Iterable[str] | None'=None, pressure: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CorrectorFilterInput(_DeferredModel):
    """The fields CORRECTOR reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['CORRECTOR'] = Field(default='CORRECTOR')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    corrects: tuple[str, ...] | None = Field(default=None, description='(CORRECTOR) What a corrector takes away. Any of these')
    column: tuple[str, ...] | None = Field(default=None, description='(APERTURE, CORRECTOR, ELECTRON_LENS) Where in an electron column it acts, or for an aperture: which lens it belongs to. Any of these')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CORRECTOR']"='CORRECTOR', named: 'Iterable[NamedFilterInput] | None'=None, corrects: 'Iterable[str] | None'=None, column: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CustomFilterInput(_DeferredModel):
    """The fields CUSTOM reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', named: 'Iterable[NamedFilterInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DetectorFilterInput(_DeferredModel):
    """The fields DETECTOR reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['DETECTOR'] = Field(default='DETECTOR')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    element_count: 'RangeInput | None' = Field(validation_alias=AliasChoices('element_count', 'elementCount'), serialization_alias='elementCount', default=None, description='(DETECTOR) How many detectors are read as this one: 32 for an Airyscan')
    modes: tuple[str, ...] | None = Field(default=None, description='(DETECTOR, CAMERA) The modes a detector or camera can work in. One: it can only ever work in that. Any of these')
    detector_type: tuple[str, ...] | None = Field(validation_alias=AliasChoices('detector_type', 'detectorType'), serialization_alias='detectorType', default=None, description='(DETECTOR, CAMERA) How a detector or camera turns what hits it into a signal. Any of these')
    pixel_size: 'RangeInput | None' = Field(validation_alias=AliasChoices('pixel_size', 'pixelSize'), serialization_alias='pixelSize', default=None, description="(DETECTOR, CAMERA) A camera's or detector's physical pixel, unbinned")
    rows: 'RangeInput | None' = Field(default=None, description="(DETECTOR) How many rows of pixels a CT scanner's detector has")
    mode: tuple[str, ...] | None = Field(default=None, description='(DETECTOR, CAMERA) What made it report: INTEGRATING, COUNTING, CHANGES. One of the `modes` its part has, where those are known; a part that has only one need not say it. Any of these')
    gain: 'RangeInput | None' = Field(default=None, description='(DETECTOR, CAMERA, HEADSTAGE, AMPLIFIER) Its gain')
    offset: 'RangeInput | None' = Field(default=None, description='(DETECTOR, CAMERA) Its offset')
    voltage: 'RangeInput | None' = Field(default=None, description="(DETECTOR, CAMERA, ELECTRON_SOURCE, ION_COLUMN, XRAY_TUBE, COIL, HEADSTAGE, AMPLIFIER, STIMULATOR) Its voltage: a detector's, or what an MR pulse was sent with, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    binning: 'RangeInput | None' = Field(default=None, description='(DETECTOR, CAMERA) Its binning')
    dead_time: 'RangeInput | None' = Field(validation_alias=AliasChoices('dead_time', 'deadTime'), serialization_alias='deadTime', default=None, description='(DETECTOR, CAMERA) How long it is blind after a photon')
    time_resolution: 'RangeInput | None' = Field(validation_alias=AliasChoices('time_resolution', 'timeResolution'), serialization_alias='timeResolution', default=None, description="(DETECTOR, CAMERA) How finely a photon's arrival was timed")
    signal: tuple[str, ...] | None = Field(default=None, description='(DETECTOR) What it heard: TRANSMITTED, BRIGHT_FIELD, DARK_FIELD, HIGH_ANGLE_DARK_FIELD, DIFFRACTION, ENERGY_LOSS, SECONDARY, BACKSCATTERED, XRAY, CATHODOLUMINESCENCE, SPECIMEN_CURRENT. Any of these')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DETECTOR']"='DETECTOR', named: 'Iterable[NamedFilterInput] | None'=None, element_count: 'RangeInput | ValueRange | None'=None, modes: 'Iterable[str] | None'=None, detector_type: 'Iterable[str] | None'=None, pixel_size: 'RangeInput | ValueRange | None'=None, rows: 'RangeInput | ValueRange | None'=None, mode: 'Iterable[str] | None'=None, gain: 'RangeInput | ValueRange | None'=None, offset: 'RangeInput | ValueRange | None'=None, voltage: 'RangeInput | ValueRange | None'=None, binning: 'RangeInput | ValueRange | None'=None, dead_time: 'RangeInput | ValueRange | None'=None, time_resolution: 'RangeInput | ValueRange | None'=None, signal: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DigitizerFilterInput(_DeferredModel):
    """The fields DIGITIZER reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['DIGITIZER'] = Field(default='DIGITIZER')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    bits: 'RangeInput | None' = Field(default=None, description='(DIGITIZER) How finely a digitizer reads, e.g. 16')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DIGITIZER']"='DIGITIZER', named: 'Iterable[NamedFilterInput] | None'=None, bits: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DisperserFilterInput(_DeferredModel):
    """The fields DISPERSER reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['DISPERSER'] = Field(default='DISPERSER')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    line_spacing: 'RangeInput | None' = Field(validation_alias=AliasChoices('line_spacing', 'lineSpacing'), serialization_alias='lineSpacing', default=None, description='(DISPERSER) From one line of a grating to the next')
    free_spectral_range: 'RangeInput | None' = Field(validation_alias=AliasChoices('free_spectral_range', 'freeSpectralRange'), serialization_alias='freeSpectralRange', default=None, description="(DISPERSER) After how much an etalon's spectrum repeats")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DISPERSER']"='DISPERSER', named: 'Iterable[NamedFilterInput] | None'=None, line_spacing: 'RangeInput | ValueRange | None'=None, free_spectral_range: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ElectrodeFilterInput(_DeferredModel):
    """The fields ELECTRODE reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['ELECTRODE'] = Field(default='ELECTRODE')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    electrode_type: tuple[str, ...] | None = Field(validation_alias=AliasChoices('electrode_type', 'electrodeType'), serialization_alias='electrodeType', default=None, description='(ELECTRODE) What sort of electrode it is. Any of these')
    resistance: 'RangeInput | None' = Field(default=None, description="(ELECTRODE) An electrode's resistance in the bath, before it was sealed, e.g. '5 Mohm'")
    contacts: 'RangeInput | None' = Field(default=None, description='(ELECTRODE) How many contacts an electrode has')
    filling: tuple[str, ...] | None = Field(default=None, description='(ELECTRODE) What a pipette is filled with, as the lab names it. Any of these')
    x: 'RangeInput | None' = Field(default=None, description='(ELECTRODE, STAGE) Where it was along x, as it reads itself')
    y: 'RangeInput | None' = Field(default=None, description='(ELECTRODE, STAGE) Where it was along y, as it reads itself')
    z: 'RangeInput | None' = Field(default=None, description='(ELECTRODE, STAGE) Where it was along z, as it reads itself')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ELECTRODE']"='ELECTRODE', named: 'Iterable[NamedFilterInput] | None'=None, electrode_type: 'Iterable[str] | None'=None, resistance: 'RangeInput | ValueRange | None'=None, contacts: 'RangeInput | ValueRange | None'=None, filling: 'Iterable[str] | None'=None, x: 'RangeInput | ValueRange | None'=None, y: 'RangeInput | ValueRange | None'=None, z: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ElectronLensFilterInput(_DeferredModel):
    """The fields ELECTRON_LENS reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['ELECTRON_LENS'] = Field(default='ELECTRON_LENS')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    column: tuple[str, ...] | None = Field(default=None, description='(APERTURE, CORRECTOR, ELECTRON_LENS) Where in an electron column it acts, or for an aperture: which lens it belongs to. Any of these')
    spherical_aberration: 'RangeInput | None' = Field(validation_alias=AliasChoices('spherical_aberration', 'sphericalAberration'), serialization_alias='sphericalAberration', default=None, description="(ELECTRON_LENS) An electron lens's Cs, e.g. '2.7 mm'")
    chromatic_aberration: 'RangeInput | None' = Field(validation_alias=AliasChoices('chromatic_aberration', 'chromaticAberration'), serialization_alias='chromaticAberration', default=None, description="(ELECTRON_LENS) An electron lens's Cc")
    focal_length: 'RangeInput | None' = Field(validation_alias=AliasChoices('focal_length', 'focalLength'), serialization_alias='focalLength', default=None, description="(LENS, ELECTRON_LENS) A lens' focal length, of glass or an electron lens")
    current: 'RangeInput | None' = Field(default=None, description="(ELECTRON_SOURCE, ELECTRON_LENS, ION_COLUMN, XRAY_TUBE, HEADSTAGE, AMPLIFIER, STIMULATOR) The current of its beam, e.g. '50 pA', of its tube, e.g. '250 mA', or through its lens, or what a cell was held at, e.g. '-50 pA'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ELECTRON_LENS']"='ELECTRON_LENS', named: 'Iterable[NamedFilterInput] | None'=None, column: 'Iterable[str] | None'=None, spherical_aberration: 'RangeInput | ValueRange | None'=None, chromatic_aberration: 'RangeInput | ValueRange | None'=None, focal_length: 'RangeInput | ValueRange | None'=None, current: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ElectronSourceFilterInput(_DeferredModel):
    """The fields ELECTRON_SOURCE reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['ELECTRON_SOURCE'] = Field(default='ELECTRON_SOURCE')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    emitter: tuple[str, ...] | None = Field(default=None, description='(ELECTRON_SOURCE) How an electron source frees its electrons. Any of these')
    material: tuple[str, ...] | None = Field(default=None, description="(FILTER, ELECTRON_SOURCE, XRAY_TUBE) What an electron source's tip, an X-ray tube's anode or a filter's sheet is of, e.g. 'W'. Any of these")
    energy_spread: 'RangeInput | None' = Field(validation_alias=AliasChoices('energy_spread', 'energySpread'), serialization_alias='energySpread', default=None, description="(MONOCHROMATOR, ELECTRON_SOURCE) The width of the beam's energies, e.g. '0.7 eV'")
    voltage: 'RangeInput | None' = Field(default=None, description="(DETECTOR, CAMERA, ELECTRON_SOURCE, ION_COLUMN, XRAY_TUBE, COIL, HEADSTAGE, AMPLIFIER, STIMULATOR) Its voltage: a detector's, or what an MR pulse was sent with, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'RangeInput | None' = Field(default=None, description="(ELECTRON_SOURCE, ELECTRON_LENS, ION_COLUMN, XRAY_TUBE, HEADSTAGE, AMPLIFIER, STIMULATOR) The current of its beam, e.g. '50 pA', of its tube, e.g. '250 mA', or through its lens, or what a cell was held at, e.g. '-50 pA'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ELECTRON_SOURCE']"='ELECTRON_SOURCE', named: 'Iterable[NamedFilterInput] | None'=None, emitter: 'Iterable[str] | None'=None, material: 'Iterable[str] | None'=None, energy_spread: 'RangeInput | ValueRange | None'=None, voltage: 'RangeInput | ValueRange | None'=None, current: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EnergyFilterFilterInput(_DeferredModel):
    """The fields ENERGY_FILTER reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['ENERGY_FILTER'] = Field(default='ENERGY_FILTER')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_column: bool | None = Field(validation_alias=AliasChoices('in_column', 'inColumn'), serialization_alias='inColumn', default=None, description='(ENERGY_FILTER) Whether an energy filter is in the column, and not behind it')
    energy_loss: 'RangeInput | None' = Field(validation_alias=AliasChoices('energy_loss', 'energyLoss'), serialization_alias='energyLoss', default=None, description="(ENERGY_FILTER) The energy loss at the centre of its window, e.g. '20 eV'. '0 eV' keeps the zero-loss peak")
    energy_width: 'RangeInput | None' = Field(validation_alias=AliasChoices('energy_width', 'energyWidth'), serialization_alias='energyWidth', default=None, description='(ENERGY_FILTER) How wide its window was')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ENERGY_FILTER']"='ENERGY_FILTER', named: 'Iterable[NamedFilterInput] | None'=None, in_column: 'bool | None'=None, energy_loss: 'RangeInput | ValueRange | None'=None, energy_width: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FilterFilterInput(_DeferredModel):
    """The fields FILTER reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['FILTER'] = Field(default='FILTER')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    bands: 'RangeInput | None' = Field(default=None, description='(FILTER) What a filter lets through')
    material: tuple[str, ...] | None = Field(default=None, description="(FILTER, ELECTRON_SOURCE, XRAY_TUBE) What an electron source's tip, an X-ray tube's anode or a filter's sheet is of, e.g. 'W'. Any of these")
    thickness: 'RangeInput | None' = Field(default=None, description="(FILTER) How thick a filter's sheet is")
    band_min: 'RangeInput | None' = Field(validation_alias=AliasChoices('band_min', 'bandMin'), serialization_alias='bandMin', default=None, description='(FILTER) Where the band it let through begins')
    band_max: 'RangeInput | None' = Field(validation_alias=AliasChoices('band_max', 'bandMax'), serialization_alias='bandMax', default=None, description='(FILTER) Where the band it let through ends')
    transmission: 'RangeInput | None' = Field(default=None, description='(FILTER, MODULATOR) The fraction let through, 0-1')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['FILTER']"='FILTER', named: 'Iterable[NamedFilterInput] | None'=None, bands: 'RangeInput | ValueRange | None'=None, material: 'Iterable[str] | None'=None, thickness: 'RangeInput | ValueRange | None'=None, band_min: 'RangeInput | ValueRange | None'=None, band_max: 'RangeInput | ValueRange | None'=None, transmission: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GantryFilterInput(_DeferredModel):
    """The fields GANTRY reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['GANTRY'] = Field(default='GANTRY')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    bore: 'RangeInput | None' = Field(default=None, description="(MAGNET, GANTRY) How wide a magnet's or a gantry's opening is")
    angle: 'RangeInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, GRADIENT, GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")
    tilt: 'RangeInput | None' = Field(default=None, description="(MIRROR, STAGE, GANTRY) Its own tilt: a mirror's, a gantry's, or a stage's first (alpha). Not the angle the light met the sample at, which is `stated`")
    source_to_detector: 'RangeInput | None' = Field(validation_alias=AliasChoices('source_to_detector', 'sourceToDetector'), serialization_alias='sourceToDetector', default=None, description='(GANTRY) From the X-ray source to the detector')
    source_to_isocenter: 'RangeInput | None' = Field(validation_alias=AliasChoices('source_to_isocenter', 'sourceToIsocenter'), serialization_alias='sourceToIsocenter', default=None, description='(GANTRY) From the X-ray source to the rotation axis')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['GANTRY']"='GANTRY', named: 'Iterable[NamedFilterInput] | None'=None, bore: 'RangeInput | ValueRange | None'=None, angle: 'RangeInput | ValueRange | None'=None, tilt: 'RangeInput | ValueRange | None'=None, source_to_detector: 'RangeInput | ValueRange | None'=None, source_to_isocenter: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GradientFilterInput(_DeferredModel):
    """The fields GRADIENT reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['GRADIENT'] = Field(default='GRADIENT')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    max_amplitude: 'RangeInput | None' = Field(validation_alias=AliasChoices('max_amplitude', 'maxAmplitude'), serialization_alias='maxAmplitude', default=None, description="(GRADIENT) The strongest gradient per axis, e.g. '45 mT/m'")
    max_slew_rate: 'RangeInput | None' = Field(validation_alias=AliasChoices('max_slew_rate', 'maxSlewRate'), serialization_alias='maxSlewRate', default=None, description="(GRADIENT) How fast a gradient rises, e.g. '200 T/m/s'")
    strength: 'RangeInput | None' = Field(default=None, description="(GRADIENT) How strong a gradient it made, e.g. '40 mT/m'")
    direction_x: 'RangeInput | None' = Field(validation_alias=AliasChoices('direction_x', 'directionX'), serialization_alias='directionX', default=None, description="(GRADIENT) The x of the unit gradient direction, in SCANNER space and not the image's")
    direction_y: 'RangeInput | None' = Field(validation_alias=AliasChoices('direction_y', 'directionY'), serialization_alias='directionY', default=None, description="(GRADIENT) The y of the unit gradient direction, in SCANNER space and not the image's")
    direction_z: 'RangeInput | None' = Field(validation_alias=AliasChoices('direction_z', 'directionZ'), serialization_alias='directionZ', default=None, description="(GRADIENT) The z of the unit gradient direction, in SCANNER space and not the image's")
    gradient_duration: 'RangeInput | None' = Field(validation_alias=AliasChoices('gradient_duration', 'gradientDuration'), serialization_alias='gradientDuration', default=None, description='(GRADIENT) How long each gradient lobe lasted (delta)')
    gradient_separation: 'RangeInput | None' = Field(validation_alias=AliasChoices('gradient_separation', 'gradientSeparation'), serialization_alias='gradientSeparation', default=None, description="(GRADIENT) The time between the lobes' leading edges (big delta)")
    angle: 'RangeInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, GRADIENT, GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")
    role: tuple[str, ...] | None = Field(default=None, description='(LASER, LAMP, GRADIENT, COIL) What it was there for, as a HOLD or an edge says: any of these, e.g. DEPLETION')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['GRADIENT']"='GRADIENT', named: 'Iterable[NamedFilterInput] | None'=None, max_amplitude: 'RangeInput | ValueRange | None'=None, max_slew_rate: 'RangeInput | ValueRange | None'=None, strength: 'RangeInput | ValueRange | None'=None, direction_x: 'RangeInput | ValueRange | None'=None, direction_y: 'RangeInput | ValueRange | None'=None, direction_z: 'RangeInput | ValueRange | None'=None, gradient_duration: 'RangeInput | ValueRange | None'=None, gradient_separation: 'RangeInput | ValueRange | None'=None, angle: 'RangeInput | ValueRange | None'=None, role: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class HeadstageFilterInput(_DeferredModel):
    """The fields HEADSTAGE reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['HEADSTAGE'] = Field(default='HEADSTAGE')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    clamp: tuple[str, ...] | None = Field(default=None, description='(HEADSTAGE, AMPLIFIER) What it held, and so what it left to the cell: VOLTAGE_CLAMP, CURRENT_CLAMP, ZERO_CURRENT. Any of these')
    voltage: 'RangeInput | None' = Field(default=None, description="(DETECTOR, CAMERA, ELECTRON_SOURCE, ION_COLUMN, XRAY_TUBE, COIL, HEADSTAGE, AMPLIFIER, STIMULATOR) Its voltage: a detector's, or what an MR pulse was sent with, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'RangeInput | None' = Field(default=None, description="(ELECTRON_SOURCE, ELECTRON_LENS, ION_COLUMN, XRAY_TUBE, HEADSTAGE, AMPLIFIER, STIMULATOR) The current of its beam, e.g. '50 pA', of its tube, e.g. '250 mA', or through its lens, or what a cell was held at, e.g. '-50 pA'")
    gain: 'RangeInput | None' = Field(default=None, description='(DETECTOR, CAMERA, HEADSTAGE, AMPLIFIER) Its gain')
    high_pass: 'RangeInput | None' = Field(validation_alias=AliasChoices('high_pass', 'highPass'), serialization_alias='highPass', default=None, description="(HEADSTAGE, AMPLIFIER) What is slower than this it took out of the signal, e.g. '300 Hz'")
    low_pass: 'RangeInput | None' = Field(validation_alias=AliasChoices('low_pass', 'lowPass'), serialization_alias='lowPass', default=None, description="(HEADSTAGE, AMPLIFIER) What is faster than this it took out of the signal, e.g. '10 kHz'")
    series_compensation: 'RangeInput | None' = Field(validation_alias=AliasChoices('series_compensation', 'seriesCompensation'), serialization_alias='seriesCompensation', default=None, description='(HEADSTAGE, AMPLIFIER) The share of the series resistance it made up for, 0-1')
    capacitance_compensation: 'RangeInput | None' = Field(validation_alias=AliasChoices('capacitance_compensation', 'capacitanceCompensation'), serialization_alias='capacitanceCompensation', default=None, description="(HEADSTAGE, AMPLIFIER) The capacitance of the cell it was set to make up for, e.g. '25 pF'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['HEADSTAGE']"='HEADSTAGE', named: 'Iterable[NamedFilterInput] | None'=None, clamp: 'Iterable[str] | None'=None, voltage: 'RangeInput | ValueRange | None'=None, current: 'RangeInput | ValueRange | None'=None, gain: 'RangeInput | ValueRange | None'=None, high_pass: 'RangeInput | ValueRange | None'=None, low_pass: 'RangeInput | ValueRange | None'=None, series_compensation: 'RangeInput | ValueRange | None'=None, capacitance_compensation: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class IonColumnFilterInput(_DeferredModel):
    """The fields ION_COLUMN reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['ION_COLUMN'] = Field(default='ION_COLUMN')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    species: tuple[str, ...] | None = Field(default=None, description="(ION_COLUMN) The ions a column sends, e.g. 'Ga'. Any of these")
    voltage: 'RangeInput | None' = Field(default=None, description="(DETECTOR, CAMERA, ELECTRON_SOURCE, ION_COLUMN, XRAY_TUBE, COIL, HEADSTAGE, AMPLIFIER, STIMULATOR) Its voltage: a detector's, or what an MR pulse was sent with, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'RangeInput | None' = Field(default=None, description="(ELECTRON_SOURCE, ELECTRON_LENS, ION_COLUMN, XRAY_TUBE, HEADSTAGE, AMPLIFIER, STIMULATOR) The current of its beam, e.g. '50 pA', of its tube, e.g. '250 mA', or through its lens, or what a cell was held at, e.g. '-50 pA'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ION_COLUMN']"='ION_COLUMN', named: 'Iterable[NamedFilterInput] | None'=None, species: 'Iterable[str] | None'=None, voltage: 'RangeInput | ValueRange | None'=None, current: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LampFilterInput(_DeferredModel):
    """The fields LAMP reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['LAMP'] = Field(default='LAMP')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    wavelength: 'RangeInput | None' = Field(default=None, description='(LASER, LAMP) The wavelength it was tuned to')
    bandwidth: 'RangeInput | None' = Field(default=None, description='(LASER, LAMP) How broad a source is: the full width at half maximum')
    pulse_width: 'RangeInput | None' = Field(validation_alias=AliasChoices('pulse_width', 'pulseWidth'), serialization_alias='pulseWidth', default=None, description="(LASER, LAMP) How long a pulse is, of a laser that knows only one length, e.g. '650 ps'")
    repetition_rate: 'RangeInput | None' = Field(validation_alias=AliasChoices('repetition_rate', 'repetitionRate'), serialization_alias='repetitionRate', default=None, description="(LASER, LAMP) How often it pulsed, e.g. '80 MHz': the clock a fluorescence lifetime is read against")
    tunable: 'RangeInput | None' = Field(default=None, description='(LASER, LAMP) The range a source can be tuned over')
    lamp_type: tuple[str, ...] | None = Field(validation_alias=AliasChoices('lamp_type', 'lampType'), serialization_alias='lampType', default=None, description="(LASER, LAMP) e.g. 'halogen', 'led'. Any of these")
    power: 'RangeInput | None' = Field(default=None, description='(LASER, LAMP) Its power. At zero it gave no light')
    intensity: 'RangeInput | None' = Field(default=None, description='(LASER, LAMP) Its share of full power, 0-1. At zero it gave no light')
    role: tuple[str, ...] | None = Field(default=None, description='(LASER, LAMP, GRADIENT, COIL) What it was there for, as a HOLD or an edge says: any of these, e.g. DEPLETION')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LAMP']"='LAMP', named: 'Iterable[NamedFilterInput] | None'=None, wavelength: 'RangeInput | ValueRange | None'=None, bandwidth: 'RangeInput | ValueRange | None'=None, pulse_width: 'RangeInput | ValueRange | None'=None, repetition_rate: 'RangeInput | ValueRange | None'=None, tunable: 'RangeInput | ValueRange | None'=None, lamp_type: 'Iterable[str] | None'=None, power: 'RangeInput | ValueRange | None'=None, intensity: 'RangeInput | ValueRange | None'=None, role: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LaserFilterInput(_DeferredModel):
    """The fields LASER reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['LASER'] = Field(default='LASER')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    wavelength: 'RangeInput | None' = Field(default=None, description='(LASER, LAMP) The wavelength it was tuned to')
    bandwidth: 'RangeInput | None' = Field(default=None, description='(LASER, LAMP) How broad a source is: the full width at half maximum')
    pulse_width: 'RangeInput | None' = Field(validation_alias=AliasChoices('pulse_width', 'pulseWidth'), serialization_alias='pulseWidth', default=None, description="(LASER, LAMP) How long a pulse is, of a laser that knows only one length, e.g. '650 ps'")
    repetition_rate: 'RangeInput | None' = Field(validation_alias=AliasChoices('repetition_rate', 'repetitionRate'), serialization_alias='repetitionRate', default=None, description="(LASER, LAMP) How often it pulsed, e.g. '80 MHz': the clock a fluorescence lifetime is read against")
    tunable: 'RangeInput | None' = Field(default=None, description='(LASER, LAMP) The range a source can be tuned over')
    lamp_type: tuple[str, ...] | None = Field(validation_alias=AliasChoices('lamp_type', 'lampType'), serialization_alias='lampType', default=None, description="(LASER, LAMP) e.g. 'halogen', 'led'. Any of these")
    power: 'RangeInput | None' = Field(default=None, description='(LASER, LAMP) Its power. At zero it gave no light')
    intensity: 'RangeInput | None' = Field(default=None, description='(LASER, LAMP) Its share of full power, 0-1. At zero it gave no light')
    role: tuple[str, ...] | None = Field(default=None, description='(LASER, LAMP, GRADIENT, COIL) What it was there for, as a HOLD or an edge says: any of these, e.g. DEPLETION')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LASER']"='LASER', named: 'Iterable[NamedFilterInput] | None'=None, wavelength: 'RangeInput | ValueRange | None'=None, bandwidth: 'RangeInput | ValueRange | None'=None, pulse_width: 'RangeInput | ValueRange | None'=None, repetition_rate: 'RangeInput | ValueRange | None'=None, tunable: 'RangeInput | ValueRange | None'=None, lamp_type: 'Iterable[str] | None'=None, power: 'RangeInput | ValueRange | None'=None, intensity: 'RangeInput | ValueRange | None'=None, role: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensFilterInput(_DeferredModel):
    """The fields LENS reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['LENS'] = Field(default='LENS')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    focal_length: 'RangeInput | None' = Field(validation_alias=AliasChoices('focal_length', 'focalLength'), serialization_alias='focalLength', default=None, description="(LENS, ELECTRON_LENS) A lens' focal length, of glass or an electron lens")
    numerical_aperture: 'RangeInput | None' = Field(validation_alias=AliasChoices('numerical_aperture', 'numericalAperture'), serialization_alias='numericalAperture', default=None, description='(LENS, OBJECTIVE) Numerical aperture')
    magnification: 'RangeInput | None' = Field(default=None, description="(LENS, OBJECTIVE) An objective's engraved magnification, or a camera adapter's")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LENS']"='LENS', named: 'Iterable[NamedFilterInput] | None'=None, focal_length: 'RangeInput | ValueRange | None'=None, numerical_aperture: 'RangeInput | ValueRange | None'=None, magnification: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MagnetFilterInput(_DeferredModel):
    """The fields MAGNET reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['MAGNET'] = Field(default='MAGNET')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    field_strength: 'RangeInput | None' = Field(validation_alias=AliasChoices('field_strength', 'fieldStrength'), serialization_alias='fieldStrength', default=None, description="(MAGNET) A magnet's field, e.g. '3 T'")
    bore: 'RangeInput | None' = Field(default=None, description="(MAGNET, GANTRY) How wide a magnet's or a gantry's opening is")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MAGNET']"='MAGNET', named: 'Iterable[NamedFilterInput] | None'=None, field_strength: 'RangeInput | ValueRange | None'=None, bore: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MirrorFilterInput(_DeferredModel):
    """The fields MIRROR reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['MIRROR'] = Field(default='MIRROR')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    tilt: 'RangeInput | None' = Field(default=None, description="(MIRROR, STAGE, GANTRY) Its own tilt: a mirror's, a gantry's, or a stage's first (alpha). Not the angle the light met the sample at, which is `stated`")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MIRROR']"='MIRROR', named: 'Iterable[NamedFilterInput] | None'=None, tilt: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ModulatorFilterInput(_DeferredModel):
    """The fields MODULATOR reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['MODULATOR'] = Field(default='MODULATOR')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    open: bool | None = Field(default=None, description='(MODULATOR) Whether it let light through: a shutter, or a modulator used as one')
    transmission: 'RangeInput | None' = Field(default=None, description='(FILTER, MODULATOR) The fraction let through, 0-1')
    angle: 'RangeInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, GRADIENT, GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")
    phase: 'RangeInput | None' = Field(default=None, description='(MODULATOR) How far its stripes were shifted; 360 deg is from one to the next')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MODULATOR']"='MODULATOR', named: 'Iterable[NamedFilterInput] | None'=None, open: 'bool | None'=None, transmission: 'RangeInput | ValueRange | None'=None, angle: 'RangeInput | ValueRange | None'=None, phase: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MonochromatorFilterInput(_DeferredModel):
    """The fields MONOCHROMATOR reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['MONOCHROMATOR'] = Field(default='MONOCHROMATOR')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    energy_spread: 'RangeInput | None' = Field(validation_alias=AliasChoices('energy_spread', 'energySpread'), serialization_alias='energySpread', default=None, description="(MONOCHROMATOR, ELECTRON_SOURCE) The width of the beam's energies, e.g. '0.7 eV'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MONOCHROMATOR']"='MONOCHROMATOR', named: 'Iterable[NamedFilterInput] | None'=None, energy_spread: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ObjectiveFilterInput(_DeferredModel):
    """The fields OBJECTIVE reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['OBJECTIVE'] = Field(default='OBJECTIVE')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    magnification: 'RangeInput | None' = Field(default=None, description="(LENS, OBJECTIVE) An objective's engraved magnification, or a camera adapter's")
    design_tube_length: 'RangeInput | None' = Field(validation_alias=AliasChoices('design_tube_length', 'designTubeLength'), serialization_alias='designTubeLength', default=None, description="(OBJECTIVE) The tube lens an objective's magnification is engraved for, e.g. '200 mm'")
    numerical_aperture: 'RangeInput | None' = Field(validation_alias=AliasChoices('numerical_aperture', 'numericalAperture'), serialization_alias='numericalAperture', default=None, description='(LENS, OBJECTIVE) Numerical aperture')
    immersion: tuple[str, ...] | None = Field(default=None, description='(OBJECTIVE) The medium an objective is made for. Any of these')
    working_distance: 'RangeInput | None' = Field(validation_alias=AliasChoices('working_distance', 'workingDistance'), serialization_alias='workingDistance', default=None, description='(OBJECTIVE) Working distance')
    focus: 'RangeInput | None' = Field(default=None, description='(OBJECTIVE) The focus drive, when the objective moves and not the stage')
    correction_collar: 'RangeInput | None' = Field(validation_alias=AliasChoices('correction_collar', 'correctionCollar'), serialization_alias='correctionCollar', default=None, description="(OBJECTIVE) The correction collar, as the coverslip's thickness")
    iris: 'RangeInput | None' = Field(default=None, description='(OBJECTIVE) The diameter of its iris')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['OBJECTIVE']"='OBJECTIVE', named: 'Iterable[NamedFilterInput] | None'=None, magnification: 'RangeInput | ValueRange | None'=None, design_tube_length: 'RangeInput | ValueRange | None'=None, numerical_aperture: 'RangeInput | ValueRange | None'=None, immersion: 'Iterable[str] | None'=None, working_distance: 'RangeInput | ValueRange | None'=None, focus: 'RangeInput | ValueRange | None'=None, correction_collar: 'RangeInput | ValueRange | None'=None, iris: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasePlateFilterInput(_DeferredModel):
    """The fields PHASE_PLATE reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['PHASE_PLATE'] = Field(default='PHASE_PLATE')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    retardance: 'RangeInput | None' = Field(default=None, description="(WAVEPLATE, PHASE_PLATE) Retardance in waves: a waveplate's, or a phase ring's")
    vortex_charge: 'RangeInput | None' = Field(validation_alias=AliasChoices('vortex_charge', 'vortexCharge'), serialization_alias='vortexCharge', default=None, description='(PHASE_PLATE) Turns of phase a vortex plate adds around the axis: 1 makes a doughnut beam')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PHASE_PLATE']"='PHASE_PLATE', named: 'Iterable[NamedFilterInput] | None'=None, retardance: 'RangeInput | ValueRange | None'=None, vortex_charge: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PinholeFilterInput(_DeferredModel):
    """The fields PINHOLE reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['PINHOLE'] = Field(default='PINHOLE')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    diameter: 'RangeInput | None' = Field(default=None, description='(PINHOLE, APERTURE) Its diameter')
    inner_diameter: 'RangeInput | None' = Field(validation_alias=AliasChoices('inner_diameter', 'innerDiameter'), serialization_alias='innerDiameter', default=None, description='(PINHOLE, APERTURE) Up to where a ring blocks the light')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PINHOLE']"='PINHOLE', named: 'Iterable[NamedFilterInput] | None'=None, diameter: 'RangeInput | ValueRange | None'=None, inner_diameter: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PolarizerFilterInput(_DeferredModel):
    """The fields POLARIZER reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['POLARIZER'] = Field(default='POLARIZER')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    angle: 'RangeInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, GRADIENT, GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['POLARIZER']"='POLARIZER', named: 'Iterable[NamedFilterInput] | None'=None, angle: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScannerFilterInput(_DeferredModel):
    """The fields SCANNER reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['SCANNER'] = Field(default='SCANNER')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    zoom: 'RangeInput | None' = Field(default=None, description='(SCANNER) The scan zoom')
    bidirectional: bool | None = Field(default=None, description='(SCANNER) Whether it scanned both ways')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SCANNER']"='SCANNER', named: 'Iterable[NamedFilterInput] | None'=None, zoom: 'RangeInput | ValueRange | None'=None, bidirectional: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ShimFilterInput(_DeferredModel):
    """The fields SHIM reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['SHIM'] = Field(default='SHIM')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SHIM']"='SHIM', named: 'Iterable[NamedFilterInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StageFilterInput(_DeferredModel):
    """The fields STAGE reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['STAGE'] = Field(default='STAGE')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    max_tilt: 'RangeInput | None' = Field(validation_alias=AliasChoices('max_tilt', 'maxTilt'), serialization_alias='maxTilt', default=None, description="(STAGE) How far a stage tilts, e.g. '70 deg'")
    cryo: bool | None = Field(default=None, description='(STAGE) Whether a stage is cooled for frozen specimens. Null: not stated')
    x: 'RangeInput | None' = Field(default=None, description='(ELECTRODE, STAGE) Where it was along x, as it reads itself')
    y: 'RangeInput | None' = Field(default=None, description='(ELECTRODE, STAGE) Where it was along y, as it reads itself')
    z: 'RangeInput | None' = Field(default=None, description='(ELECTRODE, STAGE) Where it was along z, as it reads itself')
    tilt: 'RangeInput | None' = Field(default=None, description="(MIRROR, STAGE, GANTRY) Its own tilt: a mirror's, a gantry's, or a stage's first (alpha). Not the angle the light met the sample at, which is `stated`")
    second_tilt: 'RangeInput | None' = Field(validation_alias=AliasChoices('second_tilt', 'secondTilt'), serialization_alias='secondTilt', default=None, description='(STAGE) Its second tilt (beta)')
    rotation: 'RangeInput | None' = Field(default=None, description='(STAGE) How it was turned in its plane')
    temperature: 'RangeInput | None' = Field(default=None, description='(STAGE, BATH) The temperature it kept')
    humidity: 'RangeInput | None' = Field(default=None, description='(STAGE) The relative humidity it kept, 0-1')
    co2: 'RangeInput | None' = Field(default=None, description='(STAGE) The fraction of CO2 it kept')
    bias: 'RangeInput | None' = Field(default=None, description="(STAGE) The specimen's own voltage, negative where it slows the beam")
    patient_position: tuple[str, ...] | None = Field(validation_alias=AliasChoices('patient_position', 'patientPosition'), serialization_alias='patientPosition', default=None, description="(STAGE) How the subject lay on it, as DICOM (0018,5100) names it, e.g. 'HFS' for head first, on the back. Any of these")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['STAGE']"='STAGE', named: 'Iterable[NamedFilterInput] | None'=None, max_tilt: 'RangeInput | ValueRange | None'=None, cryo: 'bool | None'=None, x: 'RangeInput | ValueRange | None'=None, y: 'RangeInput | ValueRange | None'=None, z: 'RangeInput | ValueRange | None'=None, tilt: 'RangeInput | ValueRange | None'=None, second_tilt: 'RangeInput | ValueRange | None'=None, rotation: 'RangeInput | ValueRange | None'=None, temperature: 'RangeInput | ValueRange | None'=None, humidity: 'RangeInput | ValueRange | None'=None, co2: 'RangeInput | ValueRange | None'=None, bias: 'RangeInput | ValueRange | None'=None, patient_position: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StimulatorFilterInput(_DeferredModel):
    """The fields STIMULATOR reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['STIMULATOR'] = Field(default='STIMULATOR')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    voltage: 'RangeInput | None' = Field(default=None, description="(DETECTOR, CAMERA, ELECTRON_SOURCE, ION_COLUMN, XRAY_TUBE, COIL, HEADSTAGE, AMPLIFIER, STIMULATOR) Its voltage: a detector's, or what an MR pulse was sent with, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'RangeInput | None' = Field(default=None, description="(ELECTRON_SOURCE, ELECTRON_LENS, ION_COLUMN, XRAY_TUBE, HEADSTAGE, AMPLIFIER, STIMULATOR) The current of its beam, e.g. '50 pA', of its tube, e.g. '250 mA', or through its lens, or what a cell was held at, e.g. '-50 pA'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['STIMULATOR']"='STIMULATOR', named: 'Iterable[NamedFilterInput] | None'=None, voltage: 'RangeInput | ValueRange | None'=None, current: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class WaveplateFilterInput(_DeferredModel):
    """The fields WAVEPLATE reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['WAVEPLATE'] = Field(default='WAVEPLATE')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    retardance: 'RangeInput | None' = Field(default=None, description="(WAVEPLATE, PHASE_PLATE) Retardance in waves: a waveplate's, or a phase ring's")
    angle: 'RangeInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, GRADIENT, GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['WAVEPLATE']"='WAVEPLATE', named: 'Iterable[NamedFilterInput] | None'=None, retardance: 'RangeInput | ValueRange | None'=None, angle: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class XrayTubeFilterInput(_DeferredModel):
    """The fields XRAY_TUBE reads. Published for codegen; the wire type is the flat RecordedPartFilterInput"""
    kind: Literal['XRAY_TUBE'] = Field(default='XRAY_TUBE')
    named: tuple['NamedFilterInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    material: tuple[str, ...] | None = Field(default=None, description="(FILTER, ELECTRON_SOURCE, XRAY_TUBE) What an electron source's tip, an X-ray tube's anode or a filter's sheet is of, e.g. 'W'. Any of these")
    voltage: 'RangeInput | None' = Field(default=None, description="(DETECTOR, CAMERA, ELECTRON_SOURCE, ION_COLUMN, XRAY_TUBE, COIL, HEADSTAGE, AMPLIFIER, STIMULATOR) Its voltage: a detector's, or what an MR pulse was sent with, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'RangeInput | None' = Field(default=None, description="(ELECTRON_SOURCE, ELECTRON_LENS, ION_COLUMN, XRAY_TUBE, HEADSTAGE, AMPLIFIER, STIMULATOR) The current of its beam, e.g. '50 pA', of its tube, e.g. '250 mA', or through its lens, or what a cell was held at, e.g. '-50 pA'")
    focal_spot: 'RangeInput | None' = Field(validation_alias=AliasChoices('focal_spot', 'focalSpot'), serialization_alias='focalSpot', default=None, description='(XRAY_TUBE) The size of its focal spot')
    current_modulation: tuple[str, ...] | None = Field(validation_alias=AliasChoices('current_modulation', 'currentModulation'), serialization_alias='currentModulation', default=None, description='(XRAY_TUBE) How its current followed the subject, as the scanner names it. Any of these')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['XRAY_TUBE']"='XRAY_TUBE', named: 'Iterable[NamedFilterInput] | None'=None, material: 'Iterable[str] | None'=None, voltage: 'RangeInput | ValueRange | None'=None, current: 'RangeInput | ValueRange | None'=None, focal_spot: 'RangeInput | ValueRange | None'=None, current_modulation: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ClaimFilterInput(_DeferredModel):
    """Something the machine stated, wherever it stands. With nothing but its `kind`: that it was stated"""
    kind: ClaimKind = Field(description='What it claims')
    name: str | None = Field(default=None, description='(OTHER) What the maker calls it')
    number: 'RangeInput | None' = Field(default=None, description="Its value, with the unit it has: '1000 s/mm**2' for a B_VALUE")
    text: tuple[str, ...] | None = Field(default=None, description='Its text: any of these')
    flag: bool | None = Field(default=None, description='Yes or no')

    @_signature_only
    def __init__(self, *, kind: 'ClaimKind', name: 'str | None'=None, number: 'RangeInput | ValueRange | None'=None, text: 'Iterable[str] | None'=None, flag: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class NamedFilterInput(_DeferredModel):
    """A setting only the maker has a name for. With nothing but its `name`: that it was said"""
    name: str = Field(description='What the maker calls it, exactly')
    number: 'RangeInput | None' = Field(default=None, description='Its number. With a unit, only values measuring the same are found')
    text: tuple[str, ...] | None = Field(default=None, description='Its text: any of these')
    flag: bool | None = Field(default=None, description='Yes or no')

    @_signature_only
    def __init__(self, *, name: 'str', number: 'RangeInput | ValueRange | None'=None, text: 'Iterable[str] | None'=None, flag: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RangeInput(RangeInputTrait, _DeferredModel):
    """From one value to another, both included. What varied, a power that rose with depth, is found when some of it is in the range"""
    min: QuantityOrNumber | None = Field(default=None, description="The lowest, with its unit where it has one: '556 nm', or 1.3. Left out: no lower end")
    max: QuantityOrNumber | None = Field(default=None, description='The highest. Left out: no upper end')

    @_signature_only
    def __init__(self, *, min: 'PlainValue | None'=None, max: 'PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReadFilterInput(_DeferredModel):
    """What was so during one read: everything said here is true of the same one, so a laser and a filter of two different channels do not match together. For several reads, join filters with `AND`"""
    parts: tuple['RecordedPartFilterInput', ...] | None = Field(default=None, description='Every one of these was used')
    without: tuple['RecordedPartFilterInput', ...] | None = Field(default=None, description='None of these was, as far as anybody said: a recording that does not mention a pinhole is one without')
    stated: tuple[ClaimFilterInput, ...] | None = Field(default=None, description='The machine stated every one of these')
    duration: RangeInput | None = Field(default=None, description="How long one readout took: an exposure, e.g. '100 ms'")

    @_signature_only
    def __init__(self, *, parts: 'Iterable[RecordedPartFilterInput] | None'=None, without: 'Iterable[RecordedPartFilterInput] | None'=None, stated: 'Iterable[ClaimFilterInput] | None'=None, duration: 'RangeInput | ValueRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
RecordedPartFilterInput = Annotated[AmplifierFilterInput | ApertureFilterInput | BathFilterInput | BeamSplitterFilterInput | CameraFilterInput | ChangerFilterInput | CoilFilterInput | ConsoleFilterInput | CorrectorFilterInput | CustomFilterInput | DetectorFilterInput | DigitizerFilterInput | DisperserFilterInput | ElectrodeFilterInput | ElectronLensFilterInput | ElectronSourceFilterInput | EnergyFilterFilterInput | FilterFilterInput | GantryFilterInput | GradientFilterInput | HeadstageFilterInput | IonColumnFilterInput | LampFilterInput | LaserFilterInput | LensFilterInput | MagnetFilterInput | MirrorFilterInput | ModulatorFilterInput | MonochromatorFilterInput | ObjectiveFilterInput | PhasePlateFilterInput | PinholeFilterInput | PolarizerFilterInput | ScannerFilterInput | ShimFilterInput | StageFilterInput | StimulatorFilterInput | WaveplateFilterInput | XrayTubeFilterInput, Field(discriminator='kind')]
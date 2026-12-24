from collections.abc import Iterable
from mikro.scalars import PlainValue
from mikro.traits import NamedValueSettingsInputTrait
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import _signature_only
from .enums import BlockOrder, Combination, HoldRole, ReconstructedBy
from .pieces_value_input import AxisValueInput
from .slice_input import SliceInput

class ApertureSettingsInput(BaseModel):
    """The fields APERTURE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['APERTURE'] = Field(default='APERTURE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    diameter: 'AxisValueInput | None' = Field(default=None, description='(PINHOLE, APERTURE) Its diameter')
    inner_diameter: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('inner_diameter', 'innerDiameter'), serialization_alias='innerDiameter', default=None, description='(PINHOLE, APERTURE) Up to where a ring blocks the light')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['APERTURE']"='APERTURE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, diameter: 'AxisValueInput | PlainValue | None'=None, inner_diameter: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BeamSplitterSettingsInput(BaseModel):
    """The fields BEAM_SPLITTER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['BEAM_SPLITTER'] = Field(default='BEAM_SPLITTER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['BEAM_SPLITTER']"='BEAM_SPLITTER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BlockInput(BaseModel):
    """The fields BLOCK reads. Published for codegen; the wire type is the flat RecordingBlockInput"""
    kind: Literal['BLOCK'] = Field(default='BLOCK')
    where: tuple['SliceInput', ...] | None = Field(default=None, description='Only at these positions, e.g. every fifth frame. `stop` is excluded. Left out: at all')
    at: 'AxisValueInput | None' = Field(default=None, description="When it began, counted from the start of what is around it: a loop's turn, a hold, or at the outside the recording's `startedAt`. Can be negative. On an MR scanner, the middle of a pulse or a readout, counted from the middle of the first excitation: TE, and -TI")
    how: BlockOrder | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) How the blocks in `do` ran. Left out: UNKNOWN')
    do: tuple['RecordingBlockInput', ...] | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) The blocks in it. Those in a HOLD or a ROUTINE ran while it lasted. A ROUTINE without any ran once')
    combined: Combination | None = Field(default=None, description='(LOOP, HOLD, BLOCK) How the reads in it became one value, where several made the same data: the turns of a loop the data does not show, or several detectors. A RECONSTRUCTION around them says so by itself. Only what was done before the data was there; what was calculated from it later is a dataset of its own. Left out: nobody said')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['BLOCK']"='BLOCK', where: 'Iterable[SliceInput] | None'=None, at: 'AxisValueInput | PlainValue | None'=None, how: 'BlockOrder | None'=None, do: 'Iterable[RecordingBlockInput] | None'=None, combined: 'Combination | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CameraSettingsInput(BaseModel):
    """The fields CCD reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CCD'] = Field(default='CCD')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    mode: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD, EM_DETECTOR) What made it report: INTEGRATING, COUNTING, CHANGES. One of the `modes` its part has, where those are known; a part that has only one need not say it')
    gain: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD, RIG_HEADSTAGE, RIG_AMPLIFIER) Its gain')
    offset: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD) Its offset')
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    binning: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD) Its binning')
    dead_time: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('dead_time', 'deadTime'), serialization_alias='deadTime', default=None, description='(DETECTOR, CCD) How long it is blind after a photon')
    time_resolution: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('time_resolution', 'timeResolution'), serialization_alias='timeResolution', default=None, description="(DETECTOR, CCD) How finely a photon's arrival was timed")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CCD']"='CCD', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, mode: 'AxisValueInput | PlainValue | None'=None, gain: 'AxisValueInput | PlainValue | None'=None, offset: 'AxisValueInput | PlainValue | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, binning: 'AxisValueInput | PlainValue | None'=None, dead_time: 'AxisValueInput | PlainValue | None'=None, time_resolution: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChangerSettingsInput(NamedValueSettingsInputTrait, BaseModel):
    """The fields CHANGER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CHANGER'] = Field(default='CHANGER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    slot: 'AxisValueInput | None' = Field(default=None, description='(CHANGER) The slot it was at, by its name')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CHANGER']"='CHANGER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, slot: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtDetectorSettingsInput(BaseModel):
    """The fields CT_DETECTOR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CT_DETECTOR'] = Field(default='CT_DETECTOR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    row_width: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('row_width', 'rowWidth'), serialization_alias='rowWidth', default=None, description='(CT_DETECTOR) How wide one of its rows was, at the axis it turned around')
    collimation: 'AxisValueInput | None' = Field(default=None, description='(CT_DETECTOR) How wide all the rows it used were together, at the axis it turned around')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CT_DETECTOR']"='CT_DETECTOR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, row_width: 'AxisValueInput | PlainValue | None'=None, collimation: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtFilterSettingsInput(BaseModel):
    """The fields CT_FILTER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CT_FILTER'] = Field(default='CT_FILTER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CT_FILTER']"='CT_FILTER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtGantrySettingsInput(BaseModel):
    """The fields CT_GANTRY reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CT_GANTRY'] = Field(default='CT_GANTRY')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    angle: 'AxisValueInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, MR_GRADIENT, CT_GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")
    tilt: 'AxisValueInput | None' = Field(default=None, description="(MIRROR, EM_STAGE, CT_GANTRY) Its own tilt: a mirror's, a gantry's, or a stage's first (alpha). Not the angle the light met the sample at: a machine that says so makes a claim, in `stated`")
    source_to_detector: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('source_to_detector', 'sourceToDetector'), serialization_alias='sourceToDetector', default=None, description='(CT_GANTRY) From the X-ray source to the detector')
    source_to_isocenter: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('source_to_isocenter', 'sourceToIsocenter'), serialization_alias='sourceToIsocenter', default=None, description='(CT_GANTRY) From the X-ray source to the rotation axis')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CT_GANTRY']"='CT_GANTRY', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, angle: 'AxisValueInput | PlainValue | None'=None, tilt: 'AxisValueInput | PlainValue | None'=None, source_to_detector: 'AxisValueInput | PlainValue | None'=None, source_to_isocenter: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtScannerSettingsInput(BaseModel):
    """The fields CT_SCANNER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CT_SCANNER'] = Field(default='CT_SCANNER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CT_SCANNER']"='CT_SCANNER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtTableSettingsInput(BaseModel):
    """The fields CT_TABLE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CT_TABLE'] = Field(default='CT_TABLE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    pitch: 'AxisValueInput | None' = Field(default=None, description='(CT_TABLE) The spiral pitch factor: table feed per rotation over the total collimation')
    x: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along x, as the stage reads')
    y: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along y, as the stage reads')
    z: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along z, as the stage reads')
    patient_position: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('patient_position', 'patientPosition'), serialization_alias='patientPosition', default=None, description="(MR_TABLE, CT_TABLE) How the subject lay on it, as DICOM (0018,5100) names it, e.g. 'HFS' for head first, on the back")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CT_TABLE']"='CT_TABLE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, pitch: 'AxisValueInput | PlainValue | None'=None, x: 'AxisValueInput | PlainValue | None'=None, y: 'AxisValueInput | PlainValue | None'=None, z: 'AxisValueInput | PlainValue | None'=None, patient_position: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtTubeSettingsInput(BaseModel):
    """The fields CT_TUBE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CT_TUBE'] = Field(default='CT_TUBE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'AxisValueInput | None' = Field(default=None, description="(EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) The current of its beam, e.g. '50 pA', or of its tube, e.g. '250 mA', or what a cell was held at, e.g. '-50 pA'")
    focal_spot: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('focal_spot', 'focalSpot'), serialization_alias='focalSpot', default=None, description='(CT_TUBE) The size of its focal spot')
    current_modulation: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('current_modulation', 'currentModulation'), serialization_alias='currentModulation', default=None, description='(CT_TUBE) How its current followed the subject, as the scanner names it')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CT_TUBE']"='CT_TUBE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, current: 'AxisValueInput | PlainValue | None'=None, focal_spot: 'AxisValueInput | PlainValue | None'=None, current_modulation: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CustomSettingsInput(BaseModel):
    """The fields CUSTOM reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DetectorSettingsInput(BaseModel):
    """The fields DETECTOR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['DETECTOR'] = Field(default='DETECTOR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    mode: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD, EM_DETECTOR) What made it report: INTEGRATING, COUNTING, CHANGES. One of the `modes` its part has, where those are known; a part that has only one need not say it')
    gain: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD, RIG_HEADSTAGE, RIG_AMPLIFIER) Its gain')
    offset: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD) Its offset')
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    binning: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD) Its binning')
    dead_time: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('dead_time', 'deadTime'), serialization_alias='deadTime', default=None, description='(DETECTOR, CCD) How long it is blind after a photon')
    time_resolution: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('time_resolution', 'timeResolution'), serialization_alias='timeResolution', default=None, description="(DETECTOR, CCD) How finely a photon's arrival was timed")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DETECTOR']"='DETECTOR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, mode: 'AxisValueInput | PlainValue | None'=None, gain: 'AxisValueInput | PlainValue | None'=None, offset: 'AxisValueInput | PlainValue | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, binning: 'AxisValueInput | PlainValue | None'=None, dead_time: 'AxisValueInput | PlainValue | None'=None, time_resolution: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DisperserSettingsInput(BaseModel):
    """The fields DISPERSER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['DISPERSER'] = Field(default='DISPERSER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DISPERSER']"='DISPERSER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmApertureSettingsInput(BaseModel):
    """The fields EM_APERTURE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_APERTURE'] = Field(default='EM_APERTURE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_APERTURE']"='EM_APERTURE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmCorrectorSettingsInput(BaseModel):
    """The fields EM_CORRECTOR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_CORRECTOR'] = Field(default='EM_CORRECTOR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_CORRECTOR']"='EM_CORRECTOR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmDetectorSettingsInput(BaseModel):
    """The fields EM_DETECTOR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_DETECTOR'] = Field(default='EM_DETECTOR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    signal: 'AxisValueInput | None' = Field(default=None, description='(EM_DETECTOR) What it heard: TRANSMITTED, BRIGHT_FIELD, DARK_FIELD, HIGH_ANGLE_DARK_FIELD, DIFFRACTION, ENERGY_LOSS, SECONDARY, BACKSCATTERED, XRAY, CATHODOLUMINESCENCE, SPECIMEN_CURRENT')
    inner_angle: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('inner_angle', 'innerAngle'), serialization_alias='innerAngle', default=None, description='(EM_DETECTOR) The smallest scattering angle it collected')
    outer_angle: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('outer_angle', 'outerAngle'), serialization_alias='outerAngle', default=None, description='(EM_DETECTOR) The largest scattering angle it collected')
    mode: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD, EM_DETECTOR) What made it report: INTEGRATING, COUNTING, CHANGES. One of the `modes` its part has, where those are known; a part that has only one need not say it')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_DETECTOR']"='EM_DETECTOR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, signal: 'AxisValueInput | PlainValue | None'=None, inner_angle: 'AxisValueInput | PlainValue | None'=None, outer_angle: 'AxisValueInput | PlainValue | None'=None, mode: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmEnergyFilterSettingsInput(BaseModel):
    """The fields EM_ENERGY_FILTER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_ENERGY_FILTER'] = Field(default='EM_ENERGY_FILTER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    energy_loss: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('energy_loss', 'energyLoss'), serialization_alias='energyLoss', default=None, description="(EM_ENERGY_FILTER) The energy loss at the centre of its window, e.g. '20 eV'. '0 eV' keeps the zero-loss peak")
    energy_width: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('energy_width', 'energyWidth'), serialization_alias='energyWidth', default=None, description='(EM_ENERGY_FILTER) How wide its window was')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_ENERGY_FILTER']"='EM_ENERGY_FILTER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, energy_loss: 'AxisValueInput | PlainValue | None'=None, energy_width: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmIonColumnSettingsInput(BaseModel):
    """The fields EM_ION_COLUMN reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_ION_COLUMN'] = Field(default='EM_ION_COLUMN')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'AxisValueInput | None' = Field(default=None, description="(EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) The current of its beam, e.g. '50 pA', or of its tube, e.g. '250 mA', or what a cell was held at, e.g. '-50 pA'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_ION_COLUMN']"='EM_ION_COLUMN', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, current: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmLensSettingsInput(BaseModel):
    """The fields EM_LENS reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_LENS'] = Field(default='EM_LENS')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    defocus: 'AxisValueInput | None' = Field(default=None, description='(EM_LENS) How far out of focus it was; negative is underfocus')
    working_distance: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('working_distance', 'workingDistance'), serialization_alias='workingDistance', default=None, description='(EM_LENS) From the lens to the specimen')
    convergence_angle: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('convergence_angle', 'convergenceAngle'), serialization_alias='convergenceAngle', default=None, description="(EM_LENS) The half-angle of the beam's cone at the specimen")
    magnification: 'AxisValueInput | None' = Field(default=None, description='(EM_LENS) The nominal magnification')
    camera_length: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('camera_length', 'cameraLength'), serialization_alias='cameraLength', default=None, description='(EM_LENS) The camera length of a diffraction pattern')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_LENS']"='EM_LENS', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, defocus: 'AxisValueInput | PlainValue | None'=None, working_distance: 'AxisValueInput | PlainValue | None'=None, convergence_angle: 'AxisValueInput | PlainValue | None'=None, magnification: 'AxisValueInput | PlainValue | None'=None, camera_length: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmMicroscopeSettingsInput(BaseModel):
    """The fields EM_MICROSCOPE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_MICROSCOPE'] = Field(default='EM_MICROSCOPE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    pressure: 'AxisValueInput | None' = Field(default=None, description='(EM_MICROSCOPE) The pressure in its chamber')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_MICROSCOPE']"='EM_MICROSCOPE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, pressure: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmMonochromatorSettingsInput(BaseModel):
    """The fields EM_MONOCHROMATOR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_MONOCHROMATOR'] = Field(default='EM_MONOCHROMATOR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_MONOCHROMATOR']"='EM_MONOCHROMATOR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmPhasePlateSettingsInput(BaseModel):
    """The fields EM_PHASE_PLATE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_PHASE_PLATE'] = Field(default='EM_PHASE_PLATE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_PHASE_PLATE']"='EM_PHASE_PLATE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmSourceSettingsInput(BaseModel):
    """The fields EM_SOURCE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_SOURCE'] = Field(default='EM_SOURCE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'AxisValueInput | None' = Field(default=None, description="(EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) The current of its beam, e.g. '50 pA', or of its tube, e.g. '250 mA', or what a cell was held at, e.g. '-50 pA'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_SOURCE']"='EM_SOURCE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, current: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmSpecimenSettingsInput(BaseModel):
    """The fields EM_SPECIMEN reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_SPECIMEN'] = Field(default='EM_SPECIMEN')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    temperature: 'AxisValueInput | None' = Field(default=None, description='(SAMPLE, EM_SPECIMEN, RIG_BATH) Its temperature, or that around it')
    section_thickness: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('section_thickness', 'sectionThickness'), serialization_alias='sectionThickness', default=None, description='(EM_SPECIMEN) What was taken off between one section and the next')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_SPECIMEN']"='EM_SPECIMEN', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, temperature: 'AxisValueInput | PlainValue | None'=None, section_thickness: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmStageSettingsInput(BaseModel):
    """The fields EM_STAGE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_STAGE'] = Field(default='EM_STAGE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    x: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along x, as the stage reads')
    y: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along y, as the stage reads')
    z: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along z, as the stage reads')
    tilt: 'AxisValueInput | None' = Field(default=None, description="(MIRROR, EM_STAGE, CT_GANTRY) Its own tilt: a mirror's, a gantry's, or a stage's first (alpha). Not the angle the light met the sample at: a machine that says so makes a claim, in `stated`")
    second_tilt: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('second_tilt', 'secondTilt'), serialization_alias='secondTilt', default=None, description='(EM_STAGE) Its second tilt (beta)')
    rotation: 'AxisValueInput | None' = Field(default=None, description='(EM_STAGE) How it was turned in its plane')
    bias: 'AxisValueInput | None' = Field(default=None, description="(EM_STAGE) The specimen's own voltage, negative where it slows the beam")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_STAGE']"='EM_STAGE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, x: 'AxisValueInput | PlainValue | None'=None, y: 'AxisValueInput | PlainValue | None'=None, z: 'AxisValueInput | PlainValue | None'=None, tilt: 'AxisValueInput | PlainValue | None'=None, second_tilt: 'AxisValueInput | PlainValue | None'=None, rotation: 'AxisValueInput | PlainValue | None'=None, bias: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FilterSettingsInput(BaseModel):
    """The fields FILTER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['FILTER'] = Field(default='FILTER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    band_min: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('band_min', 'bandMin'), serialization_alias='bandMin', default=None, description='(FILTER) Where the band it let through begins')
    band_max: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('band_max', 'bandMax'), serialization_alias='bandMax', default=None, description='(FILTER) Where the band it let through ends')
    transmission: 'AxisValueInput | None' = Field(default=None, description='(FILTER) The fraction let through, 0-1')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['FILTER']"='FILTER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, band_min: 'AxisValueInput | PlainValue | None'=None, band_max: 'AxisValueInput | PlainValue | None'=None, transmission: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class HoldInput(BaseModel):
    """The fields HOLD reads. Published for codegen; the wire type is the flat RecordingBlockInput"""
    kind: Literal['HOLD'] = Field(default='HOLD')
    where: tuple['SliceInput', ...] | None = Field(default=None, description='Only at these positions, e.g. every fifth frame. `stop` is excluded. Left out: at all')
    at: 'AxisValueInput | None' = Field(default=None, description="When it began, counted from the start of what is around it: a loop's turn, a hold, or at the outside the recording's `startedAt`. Can be negative. On an MR scanner, the middle of a pulse or a readout, counted from the middle of the first excitation: TE, and -TI")
    how: BlockOrder | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) How the blocks in `do` ran. Left out: UNKNOWN')
    do: tuple['RecordingBlockInput', ...] | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) The blocks in it. Those in a HOLD or a ROUTINE ran while it lasted. A ROUTINE without any ran once')
    combined: Combination | None = Field(default=None, description='(LOOP, HOLD, BLOCK) How the reads in it became one value, where several made the same data: the turns of a loop the data does not show, or several detectors. A RECONSTRUCTION around them says so by itself. Only what was done before the data was there; what was calculated from it later is a dataset of its own. Left out: nobody said')
    settings: tuple['SettingsInput', ...] = Field(description='(HOLD, READ) What was held, one entry per part. A READ has those of its own part. A setting a block further in holds differently is overruled there')
    duration: 'AxisValueInput | None' = Field(default=None, description='(HOLD, READ, ROUTINE) How long it took: an exposure, a pulse, a pixel, a search. A HOLD without one lasted as long as what is in it; with nothing in it, nobody said how long')
    role: HoldRole | None = Field(default=None, description="(HOLD) What it was for: a laser's DEPLETION, where the light path does not say, or an MR pulse's INVERSION")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['HOLD']"='HOLD', where: 'Iterable[SliceInput] | None'=None, at: 'AxisValueInput | PlainValue | None'=None, how: 'BlockOrder | None'=None, do: 'Iterable[RecordingBlockInput] | None'=None, combined: 'Combination | None'=None, settings: 'Iterable[SettingsInput]', duration: 'AxisValueInput | PlainValue | None'=None, role: 'HoldRole | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LampSettingsInput(BaseModel):
    """The fields LAMP reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['LAMP'] = Field(default='LAMP')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    wavelength: 'AxisValueInput | None' = Field(default=None, description='(LASER, LAMP) The wavelength it was tuned to')
    power: 'AxisValueInput | None' = Field(default=None, description='(LASER, LAMP) Its power. At zero it gave no light')
    intensity: 'AxisValueInput | None' = Field(default=None, description='(LASER, LAMP) Its share of full power, 0-1. At zero it gave no light')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LAMP']"='LAMP', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, wavelength: 'AxisValueInput | PlainValue | None'=None, power: 'AxisValueInput | PlainValue | None'=None, intensity: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LaserSettingsInput(BaseModel):
    """The fields LASER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['LASER'] = Field(default='LASER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    wavelength: 'AxisValueInput | None' = Field(default=None, description='(LASER, LAMP) The wavelength it was tuned to')
    power: 'AxisValueInput | None' = Field(default=None, description='(LASER, LAMP) Its power. At zero it gave no light')
    intensity: 'AxisValueInput | None' = Field(default=None, description='(LASER, LAMP) Its share of full power, 0-1. At zero it gave no light')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LASER']"='LASER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, wavelength: 'AxisValueInput | PlainValue | None'=None, power: 'AxisValueInput | PlainValue | None'=None, intensity: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensSettingsInput(BaseModel):
    """The fields LENS reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['LENS'] = Field(default='LENS')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LENS']"='LENS', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LoopInput(BaseModel):
    """The fields LOOP reads. Published for codegen; the wire type is the flat RecordingBlockInput"""
    kind: Literal['LOOP'] = Field(default='LOOP')
    where: tuple['SliceInput', ...] | None = Field(default=None, description='Only at these positions, e.g. every fifth frame. `stop` is excluded. Left out: at all')
    at: 'AxisValueInput | None' = Field(default=None, description="When it began, counted from the start of what is around it: a loop's turn, a hold, or at the outside the recording's `startedAt`. Can be negative. On an MR scanner, the middle of a pulse or a readout, counted from the middle of the first excitation: TE, and -TI")
    how: BlockOrder | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) How the blocks in `do` ran. Left out: UNKNOWN')
    do: tuple['RecordingBlockInput', ...] | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) The blocks in it. Those in a HOLD or a ROUTINE ran while it lasted. A ROUTINE without any ran once')
    combined: Combination | None = Field(default=None, description='(LOOP, HOLD, BLOCK) How the reads in it became one value, where several made the same data: the turns of a loop the data does not show, or several detectors. A RECONSTRUCTION around them says so by itself. Only what was done before the data was there; what was calculated from it later is a dataset of its own. Left out: nobody said')
    over: tuple['SliceInput', ...] | None = Field(default=None, description="(LOOP) The axes it runs over, the slowest first, and which of their positions: the dataset's, or the raw ones of a RECONSTRUCTION around it. Or, when the data does not show it, a `name` or `times`")
    name: str | None = Field(default=None, description="(LOOP) What a loop the data does not show is called. With `times`, values in it can follow it as they follow an axis. (ROUTINE) What it is called, e.g. 'Autofocus'")
    times: int | None = Field(default=None, description='(LOOP) How often a loop the data does not show ran')
    every: 'AxisValueInput | None' = Field(default=None, description="(LOOP) From the start of one turn to the start of the next, e.g. '30 s'")
    starts: 'AxisValueInput | None' = Field(default=None, description="(LOOP) When each turn began, counted from the loop's start. This or `every`")
    ordered: bool | None = Field(default=None, description='(LOOP) False when nobody said in which order it went. Left out: from the first position to the last')
    triggered_by: ID | None = Field(validation_alias=AliasChoices('triggered_by', 'triggeredBy'), serialization_alias='triggeredBy', default=None, description="(LOOP) The id in `recordedWith` of what each turn waited for: a gate, a heartbeat's trace. Its turns then keep no pace, and an `every` is their average")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LOOP']"='LOOP', where: 'Iterable[SliceInput] | None'=None, at: 'AxisValueInput | PlainValue | None'=None, how: 'BlockOrder | None'=None, do: 'Iterable[RecordingBlockInput] | None'=None, combined: 'Combination | None'=None, over: 'Iterable[SliceInput] | None'=None, name: 'str | None'=None, times: 'int | None'=None, every: 'AxisValueInput | PlainValue | None'=None, starts: 'AxisValueInput | PlainValue | None'=None, ordered: 'bool | None'=None, triggered_by: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MirrorSettingsInput(BaseModel):
    """The fields MIRROR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MIRROR'] = Field(default='MIRROR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    tilt: 'AxisValueInput | None' = Field(default=None, description="(MIRROR, EM_STAGE, CT_GANTRY) Its own tilt: a mirror's, a gantry's, or a stage's first (alpha). Not the angle the light met the sample at: a machine that says so makes a claim, in `stated`")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MIRROR']"='MIRROR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, tilt: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ModulatorSettingsInput(BaseModel):
    """The fields MODULATOR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MODULATOR'] = Field(default='MODULATOR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    open: 'AxisValueInput | None' = Field(default=None, description='(MODULATOR) Whether it let light through: a shutter, or a modulator used as one')
    angle: 'AxisValueInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, MR_GRADIENT, CT_GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")
    phase: 'AxisValueInput | None' = Field(default=None, description='(MODULATOR) How far its stripes were shifted; 360 deg is from one to the next')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MODULATOR']"='MODULATOR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, open: 'AxisValueInput | PlainValue | None'=None, angle: 'AxisValueInput | PlainValue | None'=None, phase: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrCoilSettingsInput(NamedValueSettingsInputTrait, BaseModel):
    """The fields MR_COIL reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MR_COIL'] = Field(default='MR_COIL')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    flip_angle: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('flip_angle', 'flipAngle'), serialization_alias='flipAngle', default=None, description='(MR_COIL) How far its pulse tipped the magnetization, as it was asked for')
    thickness: 'AxisValueInput | None' = Field(default=None, description='(MR_COIL) The thickness excited: a slice, or a slab')
    pixel_bandwidth: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('pixel_bandwidth', 'pixelBandwidth'), serialization_alias='pixelBandwidth', default=None, description="(MR_COIL) The readout bandwidth per pixel, e.g. '240 Hz'")
    elements: 'AxisValueInput | None' = Field(default=None, description="(MR_COIL) Which of its elements were used, as the scanner names them, e.g. 'HEA;HEP'")
    reference_voltage: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('reference_voltage', 'referenceVoltage'), serialization_alias='referenceVoltage', default=None, description="(MR_COIL) What it was calibrated to need for a standard pulse, e.g. '213.4 V'")
    selects: 'AxisValueInput | None' = Field(default=None, description='(MR_COIL) What its pulse excited alone: WATER, FAT')
    multiband_factor: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('multiband_factor', 'multibandFactor'), serialization_alias='multibandFactor', default=None, description='(MR_COIL) How many slices its pulse excited at once')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MR_COIL']"='MR_COIL', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, flip_angle: 'AxisValueInput | PlainValue | None'=None, thickness: 'AxisValueInput | PlainValue | None'=None, pixel_bandwidth: 'AxisValueInput | PlainValue | None'=None, elements: 'AxisValueInput | PlainValue | None'=None, reference_voltage: 'AxisValueInput | PlainValue | None'=None, selects: 'AxisValueInput | PlainValue | None'=None, multiband_factor: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrGradientSettingsInput(BaseModel):
    """The fields MR_GRADIENT reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MR_GRADIENT'] = Field(default='MR_GRADIENT')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    b_value: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('b_value', 'bValue'), serialization_alias='bValue', default=None, description="(MR_GRADIENT) How strongly it weighted diffusion, e.g. '1000 s/mm**2'. '0 s/mm**2': not at all")
    direction_x: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('direction_x', 'directionX'), serialization_alias='directionX', default=None, description="(MR_GRADIENT) The x of the unit gradient direction, in SCANNER space and not the image's")
    direction_y: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('direction_y', 'directionY'), serialization_alias='directionY', default=None, description="(MR_GRADIENT) The y of the unit gradient direction, in SCANNER space and not the image's")
    direction_z: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('direction_z', 'directionZ'), serialization_alias='directionZ', default=None, description="(MR_GRADIENT) The z of the unit gradient direction, in SCANNER space and not the image's")
    gradient_duration: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('gradient_duration', 'gradientDuration'), serialization_alias='gradientDuration', default=None, description='(MR_GRADIENT) How long each gradient lobe lasted (delta)')
    gradient_separation: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('gradient_separation', 'gradientSeparation'), serialization_alias='gradientSeparation', default=None, description="(MR_GRADIENT) The time between the lobes' leading edges (big delta)")
    velocity_encoding: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('velocity_encoding', 'velocityEncoding'), serialization_alias='velocityEncoding', default=None, description="(MR_GRADIENT) The speed that turns the phase by half a turn, e.g. '150 cm/s'")
    flow_compensated: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('flow_compensated', 'flowCompensated'), serialization_alias='flowCompensated', default=None, description='(MR_GRADIENT) Whether it was played so that steady flow leaves no trace')
    angle: 'AxisValueInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, MR_GRADIENT, CT_GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")
    trajectory: 'AxisValueInput | None' = Field(default=None, description='(MR_GRADIENT) The path it took through the frequencies: RECTILINEAR, RADIAL, SPIRAL')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MR_GRADIENT']"='MR_GRADIENT', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, b_value: 'AxisValueInput | PlainValue | None'=None, direction_x: 'AxisValueInput | PlainValue | None'=None, direction_y: 'AxisValueInput | PlainValue | None'=None, direction_z: 'AxisValueInput | PlainValue | None'=None, gradient_duration: 'AxisValueInput | PlainValue | None'=None, gradient_separation: 'AxisValueInput | PlainValue | None'=None, velocity_encoding: 'AxisValueInput | PlainValue | None'=None, flow_compensated: 'AxisValueInput | PlainValue | None'=None, angle: 'AxisValueInput | PlainValue | None'=None, trajectory: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrMagnetSettingsInput(BaseModel):
    """The fields MR_MAGNET reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MR_MAGNET'] = Field(default='MR_MAGNET')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MR_MAGNET']"='MR_MAGNET', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrScannerSettingsInput(BaseModel):
    """The fields MR_SCANNER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MR_SCANNER'] = Field(default='MR_SCANNER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    imaging_frequency: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('imaging_frequency', 'imagingFrequency'), serialization_alias='imagingFrequency', default=None, description='(MR_SCANNER) The resonance frequency it was tuned to')
    nucleus: 'AxisValueInput | None' = Field(default=None, description='(MR_SCANNER) The nucleus it was tuned to: H1, H2, HE3, LI7, C13, O17, F19, NA23, P31, XE129')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MR_SCANNER']"='MR_SCANNER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, imaging_frequency: 'AxisValueInput | PlainValue | None'=None, nucleus: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrShimSettingsInput(BaseModel):
    """The fields MR_SHIM reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MR_SHIM'] = Field(default='MR_SHIM')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MR_SHIM']"='MR_SHIM', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrTableSettingsInput(BaseModel):
    """The fields MR_TABLE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MR_TABLE'] = Field(default='MR_TABLE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    x: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along x, as the stage reads')
    y: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along y, as the stage reads')
    z: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along z, as the stage reads')
    patient_position: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('patient_position', 'patientPosition'), serialization_alias='patientPosition', default=None, description="(MR_TABLE, CT_TABLE) How the subject lay on it, as DICOM (0018,5100) names it, e.g. 'HFS' for head first, on the back")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MR_TABLE']"='MR_TABLE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, x: 'AxisValueInput | PlainValue | None'=None, y: 'AxisValueInput | PlainValue | None'=None, z: 'AxisValueInput | PlainValue | None'=None, patient_position: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ObjectiveSettingsInput(BaseModel):
    """The fields OBJECTIVE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['OBJECTIVE'] = Field(default='OBJECTIVE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    focus: 'AxisValueInput | None' = Field(default=None, description='(OBJECTIVE) The focus drive, when the objective moves and not the stage')
    correction_collar: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('correction_collar', 'correctionCollar'), serialization_alias='correctionCollar', default=None, description="(OBJECTIVE) The correction collar, as the coverslip's thickness")
    iris: 'AxisValueInput | None' = Field(default=None, description='(OBJECTIVE) The diameter of its iris')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['OBJECTIVE']"='OBJECTIVE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, focus: 'AxisValueInput | PlainValue | None'=None, correction_collar: 'AxisValueInput | PlainValue | None'=None, iris: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasePlateSettingsInput(BaseModel):
    """The fields PHASE_PLATE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['PHASE_PLATE'] = Field(default='PHASE_PLATE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PHASE_PLATE']"='PHASE_PLATE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PinholeSettingsInput(BaseModel):
    """The fields PINHOLE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['PINHOLE'] = Field(default='PINHOLE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    diameter: 'AxisValueInput | None' = Field(default=None, description='(PINHOLE, APERTURE) Its diameter')
    inner_diameter: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('inner_diameter', 'innerDiameter'), serialization_alias='innerDiameter', default=None, description='(PINHOLE, APERTURE) Up to where a ring blocks the light')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PINHOLE']"='PINHOLE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, diameter: 'AxisValueInput | PlainValue | None'=None, inner_diameter: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PolarizerSettingsInput(BaseModel):
    """The fields POLARIZER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['POLARIZER'] = Field(default='POLARIZER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    angle: 'AxisValueInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, MR_GRADIENT, CT_GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['POLARIZER']"='POLARIZER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, angle: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReadInput(BaseModel):
    """The fields READ reads. Published for codegen; the wire type is the flat RecordingBlockInput"""
    kind: Literal['READ'] = Field(default='READ')
    where: tuple['SliceInput', ...] | None = Field(default=None, description='Only at these positions, e.g. every fifth frame. `stop` is excluded. Left out: at all')
    at: 'AxisValueInput | None' = Field(default=None, description="When it began, counted from the start of what is around it: a loop's turn, a hold, or at the outside the recording's `startedAt`. Can be negative. On an MR scanner, the middle of a pulse or a readout, counted from the middle of the first excitation: TE, and -TI")
    part: ID | None = Field(default=None, description='(READ) The id in `recordedWith` of what made the data: a detector, a receiving coil, or an electrode or the headstage or amplifier behind it. Left out: not known which')
    gives: tuple[str, ...] | None = Field(default=None, description="(READ) The axes one readout makes at once: a camera's y and x, or the raw ones of a RECONSTRUCTION around it")
    into: tuple['SliceInput', ...] | None = Field(default=None, description='(READ) Which positions it made, along axes no loop around it runs over: its channel')
    settings: tuple['SettingsInput', ...] | None = Field(default=None, description='(HOLD, READ) What was held, one entry per part. A READ has those of its own part. A setting a block further in holds differently is overruled there')
    duration: 'AxisValueInput | None' = Field(default=None, description='(HOLD, READ, ROUTINE) How long it took: an exposure, a pulse, a pixel, a search. A HOLD without one lasted as long as what is in it; with nothing in it, nobody said how long')
    measured_at: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('measured_at', 'measuredAt'), serialization_alias='measuredAt', default=None, description="(READ) When each readout really began, counted from the recording's `startedAt`, whatever is around it. It wins over what the blocks add up to")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['READ']"='READ', where: 'Iterable[SliceInput] | None'=None, at: 'AxisValueInput | PlainValue | None'=None, part: 'IDCoercible | None'=None, gives: 'Iterable[str] | None'=None, into: 'Iterable[SliceInput] | None'=None, settings: 'Iterable[SettingsInput] | None'=None, duration: 'AxisValueInput | PlainValue | None'=None, measured_at: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReconstructionInput(BaseModel):
    """The fields RECONSTRUCTION reads. Published for codegen; the wire type is the flat RecordingBlockInput"""
    kind: Literal['RECONSTRUCTION'] = Field(default='RECONSTRUCTION')
    where: tuple['SliceInput', ...] | None = Field(default=None, description='Only at these positions, e.g. every fifth frame. `stop` is excluded. Left out: at all')
    at: 'AxisValueInput | None' = Field(default=None, description="When it began, counted from the start of what is around it: a loop's turn, a hold, or at the outside the recording's `startedAt`. Can be negative. On an MR scanner, the middle of a pulse or a readout, counted from the middle of the first excitation: TE, and -TI")
    how: BlockOrder | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) How the blocks in `do` ran. Left out: UNKNOWN')
    do: tuple['RecordingBlockInput', ...] | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) The blocks in it. Those in a HOLD or a ROUTINE ran while it lasted. A ROUTINE without any ran once')
    axes: tuple['RawAxisInput', ...] = Field(description="(RECONSTRUCTION) The axes that were read, at least one. They are known in the blocks in it only: loops run over them, reads make them, and values follow them. The dataset's axes they became are not")
    method: str | None = Field(default=None, description="(RECONSTRUCTION) What the calculation is called, e.g. 'GRAPPA' or 'iterative'")
    kernel: str | None = Field(default=None, description="(RECONSTRUCTION) Which filter it used, as the machine names it, e.g. 'B30f'")
    corrections: tuple[str, ...] | None = Field(default=None, description="(RECONSTRUCTION) What it corrected on the way, as the machine names it, e.g. 'DIS2D'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RECONSTRUCTION']"='RECONSTRUCTION', where: 'Iterable[SliceInput] | None'=None, at: 'AxisValueInput | PlainValue | None'=None, how: 'BlockOrder | None'=None, do: 'Iterable[RecordingBlockInput] | None'=None, axes: 'Iterable[RawAxisInput]', method: 'str | None'=None, kernel: 'str | None'=None, corrections: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigAmplifierSettingsInput(BaseModel):
    """The fields RIG_AMPLIFIER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['RIG_AMPLIFIER'] = Field(default='RIG_AMPLIFIER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    clamp: 'AxisValueInput | None' = Field(default=None, description='(RIG_HEADSTAGE, RIG_AMPLIFIER) What it held, and so what it left to the cell: VOLTAGE_CLAMP, CURRENT_CLAMP, ZERO_CURRENT')
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'AxisValueInput | None' = Field(default=None, description="(EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) The current of its beam, e.g. '50 pA', or of its tube, e.g. '250 mA', or what a cell was held at, e.g. '-50 pA'")
    gain: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD, RIG_HEADSTAGE, RIG_AMPLIFIER) Its gain')
    high_pass: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('high_pass', 'highPass'), serialization_alias='highPass', default=None, description="(RIG_HEADSTAGE, RIG_AMPLIFIER) What is slower than this it took out of the signal, e.g. '300 Hz'")
    low_pass: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('low_pass', 'lowPass'), serialization_alias='lowPass', default=None, description="(RIG_HEADSTAGE, RIG_AMPLIFIER) What is faster than this it took out of the signal, e.g. '10 kHz'")
    series_compensation: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('series_compensation', 'seriesCompensation'), serialization_alias='seriesCompensation', default=None, description='(RIG_HEADSTAGE, RIG_AMPLIFIER) The share of the series resistance it made up for, 0-1')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RIG_AMPLIFIER']"='RIG_AMPLIFIER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, clamp: 'AxisValueInput | PlainValue | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, current: 'AxisValueInput | PlainValue | None'=None, gain: 'AxisValueInput | PlainValue | None'=None, high_pass: 'AxisValueInput | PlainValue | None'=None, low_pass: 'AxisValueInput | PlainValue | None'=None, series_compensation: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigBathSettingsInput(NamedValueSettingsInputTrait, BaseModel):
    """The fields RIG_BATH reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['RIG_BATH'] = Field(default='RIG_BATH')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    temperature: 'AxisValueInput | None' = Field(default=None, description='(SAMPLE, EM_SPECIMEN, RIG_BATH) Its temperature, or that around it')
    solution: 'AxisValueInput | None' = Field(default=None, description='(RIG_BATH) The solution that ran through it, as the lab names it')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RIG_BATH']"='RIG_BATH', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, temperature: 'AxisValueInput | PlainValue | None'=None, solution: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigDigitizerSettingsInput(BaseModel):
    """The fields RIG_DIGITIZER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['RIG_DIGITIZER'] = Field(default='RIG_DIGITIZER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RIG_DIGITIZER']"='RIG_DIGITIZER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigElectrodeSettingsInput(BaseModel):
    """The fields RIG_ELECTRODE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['RIG_ELECTRODE'] = Field(default='RIG_ELECTRODE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    x: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along x, as the stage reads')
    y: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along y, as the stage reads')
    z: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along z, as the stage reads')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RIG_ELECTRODE']"='RIG_ELECTRODE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, x: 'AxisValueInput | PlainValue | None'=None, y: 'AxisValueInput | PlainValue | None'=None, z: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigHeadstageSettingsInput(BaseModel):
    """The fields RIG_HEADSTAGE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['RIG_HEADSTAGE'] = Field(default='RIG_HEADSTAGE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    clamp: 'AxisValueInput | None' = Field(default=None, description='(RIG_HEADSTAGE, RIG_AMPLIFIER) What it held, and so what it left to the cell: VOLTAGE_CLAMP, CURRENT_CLAMP, ZERO_CURRENT')
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'AxisValueInput | None' = Field(default=None, description="(EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) The current of its beam, e.g. '50 pA', or of its tube, e.g. '250 mA', or what a cell was held at, e.g. '-50 pA'")
    gain: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD, RIG_HEADSTAGE, RIG_AMPLIFIER) Its gain')
    high_pass: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('high_pass', 'highPass'), serialization_alias='highPass', default=None, description="(RIG_HEADSTAGE, RIG_AMPLIFIER) What is slower than this it took out of the signal, e.g. '300 Hz'")
    low_pass: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('low_pass', 'lowPass'), serialization_alias='lowPass', default=None, description="(RIG_HEADSTAGE, RIG_AMPLIFIER) What is faster than this it took out of the signal, e.g. '10 kHz'")
    series_compensation: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('series_compensation', 'seriesCompensation'), serialization_alias='seriesCompensation', default=None, description='(RIG_HEADSTAGE, RIG_AMPLIFIER) The share of the series resistance it made up for, 0-1')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RIG_HEADSTAGE']"='RIG_HEADSTAGE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, clamp: 'AxisValueInput | PlainValue | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, current: 'AxisValueInput | PlainValue | None'=None, gain: 'AxisValueInput | PlainValue | None'=None, high_pass: 'AxisValueInput | PlainValue | None'=None, low_pass: 'AxisValueInput | PlainValue | None'=None, series_compensation: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigStimulatorSettingsInput(BaseModel):
    """The fields RIG_STIMULATOR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['RIG_STIMULATOR'] = Field(default='RIG_STIMULATOR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'AxisValueInput | None' = Field(default=None, description="(EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) The current of its beam, e.g. '50 pA', or of its tube, e.g. '250 mA', or what a cell was held at, e.g. '-50 pA'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RIG_STIMULATOR']"='RIG_STIMULATOR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, current: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RoutineInput(BaseModel):
    """The fields ROUTINE reads. Published for codegen; the wire type is the flat RecordingBlockInput"""
    kind: Literal['ROUTINE'] = Field(default='ROUTINE')
    where: tuple['SliceInput', ...] | None = Field(default=None, description='Only at these positions, e.g. every fifth frame. `stop` is excluded. Left out: at all')
    at: 'AxisValueInput | None' = Field(default=None, description="When it began, counted from the start of what is around it: a loop's turn, a hold, or at the outside the recording's `startedAt`. Can be negative. On an MR scanner, the middle of a pulse or a readout, counted from the middle of the first excitation: TE, and -TI")
    how: BlockOrder | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) How the blocks in `do` ran. Left out: UNKNOWN')
    do: tuple['RecordingBlockInput', ...] | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) The blocks in it. Those in a HOLD or a ROUTINE ran while it lasted. A ROUTINE without any ran once')
    name: str = Field(description="(LOOP) What a loop the data does not show is called. With `times`, values in it can follow it as they follow an axis. (ROUTINE) What it is called, e.g. 'Autofocus'")
    parts: tuple[ID, ...] = Field(description='(ROUTINE) The ids in `recordedWith` of everything that took part, at least one. That is not what the blocks in it name. What no part of the instrument did is not part of a recording')
    description: str | None = Field(default=None, description='(ROUTINE) How it was gone about, in your own words. Only of one that ran: a file that merely plans it does not say that it did')
    found: tuple['SettingsInput', ...] | None = Field(default=None, description='(ROUTINE) What it came up with, one entry per part: a value that follows `t` for one that kept looking. That is not how the part was set afterwards, which only a HOLD says')
    duration: 'AxisValueInput | None' = Field(default=None, description='(HOLD, READ, ROUTINE) How long it took: an exposure, a pulse, a pixel, a search. A HOLD without one lasted as long as what is in it; with nothing in it, nobody said how long')
    steps: tuple['RecordingBlockInput', ...] | None = Field(default=None, description='(ROUTINE) How it worked, where that is known. What they held and read is not taken for how the data was made: that is in `do`. A BLOCK of them says their order')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ROUTINE']"='ROUTINE', where: 'Iterable[SliceInput] | None'=None, at: 'AxisValueInput | PlainValue | None'=None, how: 'BlockOrder | None'=None, do: 'Iterable[RecordingBlockInput] | None'=None, name: 'str', parts: 'Iterable[IDCoercible]', description: 'str | None'=None, found: 'Iterable[SettingsInput] | None'=None, duration: 'AxisValueInput | PlainValue | None'=None, steps: 'Iterable[RecordingBlockInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SampleSettingsInput(BaseModel):
    """The fields SAMPLE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['SAMPLE'] = Field(default='SAMPLE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    temperature: 'AxisValueInput | None' = Field(default=None, description='(SAMPLE, EM_SPECIMEN, RIG_BATH) Its temperature, or that around it')
    humidity: 'AxisValueInput | None' = Field(default=None, description='(SAMPLE) The relative humidity around it, 0-1')
    co2: 'AxisValueInput | None' = Field(default=None, description='(SAMPLE) The fraction of CO2 around it')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SAMPLE']"='SAMPLE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, temperature: 'AxisValueInput | PlainValue | None'=None, humidity: 'AxisValueInput | PlainValue | None'=None, co2: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScannerSettingsInput(BaseModel):
    """The fields SCANNER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['SCANNER'] = Field(default='SCANNER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    zoom: 'AxisValueInput | None' = Field(default=None, description='(SCANNER) The scan zoom')
    bidirectional: 'AxisValueInput | None' = Field(default=None, description='(SCANNER) Whether it scanned both ways')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SCANNER']"='SCANNER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, zoom: 'AxisValueInput | PlainValue | None'=None, bidirectional: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StageSettingsInput(BaseModel):
    """The fields STAGE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['STAGE'] = Field(default='STAGE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    x: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along x, as the stage reads')
    y: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along y, as the stage reads')
    z: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along z, as the stage reads')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['STAGE']"='STAGE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, x: 'AxisValueInput | PlainValue | None'=None, y: 'AxisValueInput | PlainValue | None'=None, z: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class WaveplateSettingsInput(BaseModel):
    """The fields WAVEPLATE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['WAVEPLATE'] = Field(default='WAVEPLATE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    angle: 'AxisValueInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, MR_GRADIENT, CT_GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['WAVEPLATE']"='WAVEPLATE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, angle: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class NamedSettingInput(BaseModel):
    """A setting only the vendor has a name for"""
    name: str = Field(description='What the vendor calls it')
    value: AxisValueInput = Field(description='What it was')

    @_signature_only
    def __init__(self, *, name: 'str', value: 'AxisValueInput | PlainValue') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RawAxisInput(BaseModel):
    """An axis of what was read, of which the dataset only has what was calculated from it: the lines of an MR scan, the stripes of a SIM, the detector elements of an Airyscan"""
    name: str = Field(description="What it is called, e.g. 'ky'. Not like an axis of the dataset: what was read is not what was calculated from it, and has another size")
    becomes: tuple[str, ...] = Field(description="The axes of the dataset that came of it: ['y'] for a line of an MR scan, ['y', 'x'] for a SIM's stripe angle")
    size: int | None = Field(default=None, description='How many were really read. Left out: nobody said; loops can run over it, but values cannot follow it')
    by: ReconstructedBy | None = Field(default=None, description='How they came of it. Left out: nobody said')
    center_index: int | None = Field(validation_alias=AliasChoices('center_index', 'centerIndex'), serialization_alias='centerIndex', default=None, description='Which turn read the middle of the frequencies, counted from 0. The middle decides the contrast: the time from the excitation to it is what a header calls TE')
    reversed: bool | None = Field(default=None, description='Whether it was read against the axis it became: the direction distortions go')
    oversampling: float | None = Field(default=None, description='How many times more was read than the dataset shows, e.g. 2')
    acceleration: float | None = Field(default=None, description='Every how many-th was read, the others filled in from several coils, e.g. 2')
    reference_lines: int | None = Field(validation_alias=AliasChoices('reference_lines', 'referenceLines'), serialization_alias='referenceLines', default=None, description='How many were read in full to know how to fill in the others')
    fraction: float | None = Field(default=None, description='Which part was read, the rest filled in by symmetry, e.g. 0.75 for 6/8')

    @_signature_only
    def __init__(self, *, name: 'str', becomes: 'Iterable[str]', size: 'int | None'=None, by: 'ReconstructedBy | None'=None, center_index: 'int | None'=None, reversed: 'bool | None'=None, oversampling: 'float | None'=None, acceleration: 'float | None'=None, reference_lines: 'int | None'=None, fraction: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
RecordingBlockInput = Annotated[BlockInput | HoldInput | LoopInput | ReadInput | ReconstructionInput | RoutineInput, Field(discriminator='kind')]
SettingsInput = Annotated[ApertureSettingsInput | BeamSplitterSettingsInput | CameraSettingsInput | ChangerSettingsInput | CtDetectorSettingsInput | CtFilterSettingsInput | CtGantrySettingsInput | CtScannerSettingsInput | CtTableSettingsInput | CtTubeSettingsInput | CustomSettingsInput | DetectorSettingsInput | DisperserSettingsInput | EmApertureSettingsInput | EmCorrectorSettingsInput | EmDetectorSettingsInput | EmEnergyFilterSettingsInput | EmIonColumnSettingsInput | EmLensSettingsInput | EmMicroscopeSettingsInput | EmMonochromatorSettingsInput | EmPhasePlateSettingsInput | EmSourceSettingsInput | EmSpecimenSettingsInput | EmStageSettingsInput | FilterSettingsInput | LampSettingsInput | LaserSettingsInput | LensSettingsInput | MirrorSettingsInput | ModulatorSettingsInput | MrCoilSettingsInput | MrGradientSettingsInput | MrMagnetSettingsInput | MrScannerSettingsInput | MrShimSettingsInput | MrTableSettingsInput | ObjectiveSettingsInput | PhasePlateSettingsInput | PinholeSettingsInput | PolarizerSettingsInput | RigAmplifierSettingsInput | RigBathSettingsInput | RigDigitizerSettingsInput | RigElectrodeSettingsInput | RigHeadstageSettingsInput | RigStimulatorSettingsInput | SampleSettingsInput | ScannerSettingsInput | StageSettingsInput | WaveplateSettingsInput, Field(discriminator='kind')]
ApertureSettingsInput.model_rebuild()
BeamSplitterSettingsInput.model_rebuild()
BlockInput.model_rebuild()
CameraSettingsInput.model_rebuild()
ChangerSettingsInput.model_rebuild()
CtDetectorSettingsInput.model_rebuild()
CtFilterSettingsInput.model_rebuild()
CtGantrySettingsInput.model_rebuild()
CtScannerSettingsInput.model_rebuild()
CtTableSettingsInput.model_rebuild()
CtTubeSettingsInput.model_rebuild()
CustomSettingsInput.model_rebuild()
DetectorSettingsInput.model_rebuild()
DisperserSettingsInput.model_rebuild()
EmApertureSettingsInput.model_rebuild()
EmCorrectorSettingsInput.model_rebuild()
EmDetectorSettingsInput.model_rebuild()
EmEnergyFilterSettingsInput.model_rebuild()
EmIonColumnSettingsInput.model_rebuild()
EmLensSettingsInput.model_rebuild()
EmMicroscopeSettingsInput.model_rebuild()
EmMonochromatorSettingsInput.model_rebuild()
EmPhasePlateSettingsInput.model_rebuild()
EmSourceSettingsInput.model_rebuild()
EmSpecimenSettingsInput.model_rebuild()
EmStageSettingsInput.model_rebuild()
FilterSettingsInput.model_rebuild()
HoldInput.model_rebuild()
LampSettingsInput.model_rebuild()
LaserSettingsInput.model_rebuild()
LensSettingsInput.model_rebuild()
LoopInput.model_rebuild()
MirrorSettingsInput.model_rebuild()
ModulatorSettingsInput.model_rebuild()
MrCoilSettingsInput.model_rebuild()
MrGradientSettingsInput.model_rebuild()
MrMagnetSettingsInput.model_rebuild()
MrScannerSettingsInput.model_rebuild()
MrShimSettingsInput.model_rebuild()
MrTableSettingsInput.model_rebuild()
ObjectiveSettingsInput.model_rebuild()
PhasePlateSettingsInput.model_rebuild()
PinholeSettingsInput.model_rebuild()
PolarizerSettingsInput.model_rebuild()
ReadInput.model_rebuild()
ReconstructionInput.model_rebuild()
RigAmplifierSettingsInput.model_rebuild()
RigBathSettingsInput.model_rebuild()
RigDigitizerSettingsInput.model_rebuild()
RigElectrodeSettingsInput.model_rebuild()
RigHeadstageSettingsInput.model_rebuild()
RigStimulatorSettingsInput.model_rebuild()
RoutineInput.model_rebuild()
SampleSettingsInput.model_rebuild()
ScannerSettingsInput.model_rebuild()
StageSettingsInput.model_rebuild()
WaveplateSettingsInput.model_rebuild()
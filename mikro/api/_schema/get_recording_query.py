from datetime import datetime
from kanne.scalars import Angle, ElectricalResistance, GenericQuantity, Length, MagneticFluxDensity
from mikro.traits import DatasetTrait, MikroFetchable
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .documents import _fragment_AddedAxisValue, _fragment_AxisValue, _fragment_ElementConfig, _fragment_KeptPositions, _fragment_LightPath, _fragment_Nominal, _fragment_Part, _fragment_PathPiece, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_RawAxis, _fragment_RecordedBlock, _fragment_RecordedCt, _fragment_RecordedEm, _fragment_RecordedMr, _fragment_RecordedRig, _fragment_RecordedWith, _fragment_Recording, _fragment_StatedSettings
from .enums import BlockKind, BlockOrder, ClaimKind, Combination, CtAcquisitionKind, CtComponentKind, CtDetectorType, DetectorMode, EmAberration, EmComponentKind, EmDetectorType, EmEmitterType, EmLensRole, EmMode, EmRemovalMethod, HoldRole, InstrumentKind, KnownBy, MrCoilType, MrComponentKind, ReconstructedBy, RigComponentKind, RigElectrodeType, SettingsKind
from .light_path import LightPath
from .part import Part

class PlainAxisValueConstantValue(BaseModel):
    typename: Literal['ConstantValue'] = Field(alias='__typename', default='ConstantValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    quantity: GenericQuantity | None = Field(default=None)
    'With its unit'
    number: float | None = Field(default=None)
    'A number without a unit'
    text: str | None = Field(default=None)
    'A name'
    flag: bool | None = Field(default=None)
    'Yes or no'

class PlainAxisValueLinearValue(BaseModel):
    typename: Literal['LinearValue'] = Field(alias='__typename', default='LinearValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    axis: str
    'The axis it runs along'
    start: GenericQuantity
    'At the first position'
    stop: GenericQuantity | None = Field(default=None)
    'At the last position; null when a `step` was stated'
    step: GenericQuantity | None = Field(default=None)
    'From one position to the next; null when a `stop` was stated'

class PlainAxisValueListValue(BaseModel):
    typename: Literal['ListValue'] = Field(alias='__typename', default='ListValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    axes: tuple[str, ...]
    'The axes it lists, the last one running fastest'
    numbers: tuple[float | None, ...] | None = Field(default=None)
    'The numbers'
    unit: str | None = Field(default=None)
    'Their unit'
    texts: tuple[str | None, ...] | None = Field(default=None)
    'Or the names'
    flags: tuple[bool | None, ...] | None = Field(default=None)
    'Or the yeses and noes'

class PlainAxisValuePiecesValue(BaseModel):
    typename: Literal['PiecesValue'] = Field(alias='__typename', default='PiecesValue', exclude=True)

class PlainAxisValueLookupValue(BaseModel):
    typename: Literal['LookupValue'] = Field(alias='__typename', default='LookupValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    dataset: ID
    "The array dataset's id"
    axes: tuple[str, ...]
    "That dataset's axes"
    unit: str | None = Field(default=None)
    'The unit of its numbers'
    low: float
    'The lowest number in it'
    high: float
    'The highest number in it'

class PlainAxisValueSumValue(BaseModel):
    typename: Literal['SumValue'] = Field(alias='__typename', default='SumValue', exclude=True)
PlainAxisValue = PlainAxisValueConstantValue | PlainAxisValueLinearValue | PlainAxisValueListValue | PlainAxisValuePiecesValue | PlainAxisValueLookupValue | PlainAxisValueSumValue
'What a setting was, over the axes'

class KeptPositions(MikroFetchable, BaseModel):
    """A slice along a named axis, with optional start, stop and step"""
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    step: int | None = Field(default=None)
    'The step size of the slice, or None to use the default step'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_KeptPositions
        name = 'KeptPositions'
        type = 'Slice'

class RawAxis(MikroFetchable, BaseModel):
    """An axis of what was read, of which the dataset only has what was calculated from it"""
    typename: Literal['RawAxis'] = Field(alias='__typename', default='RawAxis', exclude=True)
    name: str
    'What it is called, e.g. `ky`'
    size: int | None = Field(default=None)
    'How many were really read. Null: nobody said'
    becomes: tuple[str, ...]
    'The axes of the dataset that came of it'
    by: ReconstructedBy | None = Field(default=None)
    'How they came of it. Null: nobody said'
    center_index: int | None = Field(default=None, alias='centerIndex')
    'Which turn read the middle of the frequencies'
    reversed: bool | None = Field(default=None)
    'Whether it was read against the axis it became'
    oversampling: float | None = Field(default=None)
    'How many times more was read than the dataset shows'
    acceleration: float | None = Field(default=None)
    'Every how many-th was read, the others filled in from several coils'
    reference_lines: int | None = Field(default=None, alias='referenceLines')
    'How many were read in full to know how to fill in the others'
    fraction: float | None = Field(default=None)
    'Which part was read, the rest filled in by symmetry'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_RawAxis
        name = 'RawAxis'
        type = 'RawAxis'

class RecordedMrHardwareComponentsBase(BaseModel):
    id: ID
    'Its id in the instrument'
    kind: MrComponentKind
    'What it is'
    label: str | None = Field(default=None)
    'A display label'
    manufacturer: str | None = Field(default=None)
    'Its maker'
    model: str | None = Field(default=None)
    "The maker's model name"
    serial_number: str | None = Field(default=None, alias='serialNumber')
    'Its serial number'
    model_config = ConfigDict(frozen=True)

class RecordedMrHardwareComponentsBaseMrCoil(RecordedMrHardwareComponentsBase, BaseModel):
    typename: Literal['MrCoil'] = Field(alias='__typename', default='MrCoil', exclude=True)
    coil_type: MrCoilType | None = Field(default=None, alias='coilType')
    transmits: bool | None = Field(default=None)
    receives: bool | None = Field(default=None)
    channels: int | None = Field(default=None)

class RecordedMrHardwareComponentsBaseMrCustomComponent(RecordedMrHardwareComponentsBase, BaseModel):
    typename: Literal['MrCustomComponent'] = Field(alias='__typename', default='MrCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')

class RecordedMrHardwareComponentsBaseMrGradient(RecordedMrHardwareComponentsBase, BaseModel):
    typename: Literal['MrGradient'] = Field(alias='__typename', default='MrGradient', exclude=True)
    max_amplitude: GenericQuantity | None = Field(default=None, alias='maxAmplitude')
    max_slew_rate: GenericQuantity | None = Field(default=None, alias='maxSlewRate')

class RecordedMrHardwareComponentsBaseMrMagnet(RecordedMrHardwareComponentsBase, BaseModel):
    typename: Literal['MrMagnet'] = Field(alias='__typename', default='MrMagnet', exclude=True)
    field_strength: MagneticFluxDensity | None = Field(default=None, alias='fieldStrength')
    bore: Length | None = Field(default=None)

class RecordedMrHardwareComponentsBaseMrScanner(RecordedMrHardwareComponentsBase, BaseModel):
    typename: Literal['MrScanner'] = Field(alias='__typename', default='MrScanner', exclude=True)

class RecordedMrHardwareComponentsBaseMrShim(RecordedMrHardwareComponentsBase, BaseModel):
    typename: Literal['MrShim'] = Field(alias='__typename', default='MrShim', exclude=True)

class RecordedMrHardwareComponentsBaseMrTable(RecordedMrHardwareComponentsBase, BaseModel):
    typename: Literal['MrTable'] = Field(alias='__typename', default='MrTable', exclude=True)

class RecordedMrHardwareComponentsBaseCatchAll(RecordedMrHardwareComponentsBase, BaseModel):
    """Catch all class for RecordedMrHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class RecordedMrHardware(BaseModel):
    typename: Literal['MrHardware'] = Field(alias='__typename', default='MrHardware', exclude=True)
    components: tuple[Annotated[RecordedMrHardwareComponentsBaseMrCoil | RecordedMrHardwareComponentsBaseMrCustomComponent | RecordedMrHardwareComponentsBaseMrGradient | RecordedMrHardwareComponentsBaseMrMagnet | RecordedMrHardwareComponentsBaseMrScanner | RecordedMrHardwareComponentsBaseMrShim | RecordedMrHardwareComponentsBaseMrTable, Field(discriminator='typename')] | RecordedMrHardwareComponentsBaseCatchAll, ...]
    model_config = ConfigDict(frozen=True)

class RecordedMr(MikroFetchable, BaseModel):
    """The MR scanner"""
    typename: Literal['MrRecording'] = Field(alias='__typename', default='MrRecording', exclude=True)
    contrast_agent: str | None = Field(default=None, alias='contrastAgent')
    'What the subject was given'
    hardware: RecordedMrHardware
    "The scanner's parts"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_RecordedMr
        name = 'RecordedMr'
        type = 'MrRecording'

class RecordedEmSpecimen(BaseModel):
    """What was imaged. Its dose, temperature and section thickness are in the recording"""
    typename: Literal['EmSpecimen'] = Field(alias='__typename', default='EmSpecimen', exclude=True)
    id: ID
    'Its id in the recording'
    label: str | None = Field(default=None)
    'A display label'
    sectioning: EmRemovalMethod | None = Field(default=None)
    "How a volume's sections were taken"
    model_config = ConfigDict(frozen=True)

class RecordedEmHardwareComponentsBase(BaseModel):
    id: ID
    'Its id in the instrument'
    kind: EmComponentKind
    'What it is'
    label: str | None = Field(default=None)
    'A display label'
    manufacturer: str | None = Field(default=None)
    'Its maker'
    model: str | None = Field(default=None)
    "The maker's model name"
    serial_number: str | None = Field(default=None, alias='serialNumber')
    'Its serial number'
    model_config = ConfigDict(frozen=True)

class RecordedEmHardwareComponentsBaseEmAperture(RecordedEmHardwareComponentsBase, BaseModel):
    typename: Literal['EmAperture'] = Field(alias='__typename', default='EmAperture', exclude=True)
    role: EmLensRole | None = Field(default=None)
    diameter: Length | None = Field(default=None)

class RecordedEmHardwareComponentsBaseEmCorrector(RecordedEmHardwareComponentsBase, BaseModel):
    typename: Literal['EmCorrector'] = Field(alias='__typename', default='EmCorrector', exclude=True)
    role: EmLensRole | None = Field(default=None)
    corrects: tuple[EmAberration, ...]

class RecordedEmHardwareComponentsBaseEmCustomComponent(RecordedEmHardwareComponentsBase, BaseModel):
    typename: Literal['EmCustomComponent'] = Field(alias='__typename', default='EmCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')

class RecordedEmHardwareComponentsBaseEmDetector(RecordedEmHardwareComponentsBase, BaseModel):
    typename: Literal['EmDetector'] = Field(alias='__typename', default='EmDetector', exclude=True)
    detector_type: EmDetectorType | None = Field(default=None, alias='detectorType')
    pixel_size: Length | None = Field(default=None, alias='pixelSize')
    modes: tuple[DetectorMode, ...]

class RecordedEmHardwareComponentsBaseEmEnergyFilter(RecordedEmHardwareComponentsBase, BaseModel):
    typename: Literal['EmEnergyFilter'] = Field(alias='__typename', default='EmEnergyFilter', exclude=True)
    in_column: bool | None = Field(default=None, alias='inColumn')

class RecordedEmHardwareComponentsBaseEmIonColumn(RecordedEmHardwareComponentsBase, BaseModel):
    typename: Literal['EmIonColumn'] = Field(alias='__typename', default='EmIonColumn', exclude=True)
    species: str | None = Field(default=None)

class RecordedEmHardwareComponentsBaseEmLens(RecordedEmHardwareComponentsBase, BaseModel):
    typename: Literal['EmLens'] = Field(alias='__typename', default='EmLens', exclude=True)
    role: EmLensRole | None = Field(default=None)
    spherical_aberration: Length | None = Field(default=None, alias='sphericalAberration')
    chromatic_aberration: Length | None = Field(default=None, alias='chromaticAberration')
    focal_length: Length | None = Field(default=None, alias='focalLength')

class RecordedEmHardwareComponentsBaseEmMicroscope(RecordedEmHardwareComponentsBase, BaseModel):
    typename: Literal['EmMicroscope'] = Field(alias='__typename', default='EmMicroscope', exclude=True)

class RecordedEmHardwareComponentsBaseEmMonochromator(RecordedEmHardwareComponentsBase, BaseModel):
    typename: Literal['EmMonochromator'] = Field(alias='__typename', default='EmMonochromator', exclude=True)
    energy_spread: GenericQuantity | None = Field(default=None, alias='energySpread')

class RecordedEmHardwareComponentsBaseEmPhasePlate(RecordedEmHardwareComponentsBase, BaseModel):
    typename: Literal['EmPhasePlate'] = Field(alias='__typename', default='EmPhasePlate', exclude=True)

class RecordedEmHardwareComponentsBaseEmSource(RecordedEmHardwareComponentsBase, BaseModel):
    typename: Literal['EmSource'] = Field(alias='__typename', default='EmSource', exclude=True)
    emitter: EmEmitterType | None = Field(default=None)
    material: str | None = Field(default=None)
    energy_spread: GenericQuantity | None = Field(default=None, alias='energySpread')

class RecordedEmHardwareComponentsBaseEmStage(RecordedEmHardwareComponentsBase, BaseModel):
    typename: Literal['EmStage'] = Field(alias='__typename', default='EmStage', exclude=True)
    max_tilt: Angle | None = Field(default=None, alias='maxTilt')
    cryo: bool | None = Field(default=None)

class RecordedEmHardwareComponentsBaseCatchAll(RecordedEmHardwareComponentsBase, BaseModel):
    """Catch all class for RecordedEmHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class RecordedEmHardware(BaseModel):
    typename: Literal['EmHardware'] = Field(alias='__typename', default='EmHardware', exclude=True)
    components: tuple[Annotated[RecordedEmHardwareComponentsBaseEmAperture | RecordedEmHardwareComponentsBaseEmCorrector | RecordedEmHardwareComponentsBaseEmCustomComponent | RecordedEmHardwareComponentsBaseEmDetector | RecordedEmHardwareComponentsBaseEmEnergyFilter | RecordedEmHardwareComponentsBaseEmIonColumn | RecordedEmHardwareComponentsBaseEmLens | RecordedEmHardwareComponentsBaseEmMicroscope | RecordedEmHardwareComponentsBaseEmMonochromator | RecordedEmHardwareComponentsBaseEmPhasePlate | RecordedEmHardwareComponentsBaseEmSource | RecordedEmHardwareComponentsBaseEmStage, Field(discriminator='typename')] | RecordedEmHardwareComponentsBaseCatchAll, ...]
    model_config = ConfigDict(frozen=True)

class RecordedEm(MikroFetchable, BaseModel):
    """The electron microscope, how its beam met the specimen, and the specimen"""
    typename: Literal['EmRecording'] = Field(alias='__typename', default='EmRecording', exclude=True)
    mode: EmMode | None = Field(default=None)
    'How the beam met the specimen'
    specimen: RecordedEmSpecimen | None = Field(default=None)
    'What was imaged'
    hardware: RecordedEmHardware
    'Its parts, in the order the beam meets them'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_RecordedEm
        name = 'RecordedEm'
        type = 'EmRecording'

class RecordedCtHardwareComponentsBase(BaseModel):
    """One part of a CT scanner"""
    id: ID
    'Its id in the recording'
    kind: CtComponentKind
    'What it is'
    label: str | None = Field(default=None)
    'A display label'
    manufacturer: str | None = Field(default=None)
    'Its maker'
    model: str | None = Field(default=None)
    "The maker's model name"
    serial_number: str | None = Field(default=None, alias='serialNumber')
    'Its serial number'
    model_config = ConfigDict(frozen=True)

class RecordedCtHardwareComponentsBaseCtCustomComponent(RecordedCtHardwareComponentsBase, BaseModel):
    """A part no other kind fits"""
    typename: Literal['CtCustomComponent'] = Field(alias='__typename', default='CtCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')

class RecordedCtHardwareComponentsBaseCtDetector(RecordedCtHardwareComponentsBase, BaseModel):
    """A detector"""
    typename: Literal['CtDetector'] = Field(alias='__typename', default='CtDetector', exclude=True)
    detector_type: CtDetectorType | None = Field(default=None, alias='detectorType')
    rows: int | None = Field(default=None)
    pixel_size: Length | None = Field(default=None, alias='pixelSize')

class RecordedCtHardwareComponentsBaseCtFilter(RecordedCtHardwareComponentsBase, BaseModel):
    """What takes away the soft X-rays"""
    typename: Literal['CtFilter'] = Field(alias='__typename', default='CtFilter', exclude=True)
    material: str | None = Field(default=None)
    thickness: Length | None = Field(default=None)

class RecordedCtHardwareComponentsBaseCtGantry(RecordedCtHardwareComponentsBase, BaseModel):
    """What tube and detector turn on; on a micro-CT, what turns the subject"""
    typename: Literal['CtGantry'] = Field(alias='__typename', default='CtGantry', exclude=True)
    bore: Length | None = Field(default=None)

class RecordedCtHardwareComponentsBaseCtScanner(RecordedCtHardwareComponentsBase, BaseModel):
    """The system as its maker sells it: where the maker, model and serial number of a header belong"""
    typename: Literal['CtScanner'] = Field(alias='__typename', default='CtScanner', exclude=True)

class RecordedCtHardwareComponentsBaseCtTable(RecordedCtHardwareComponentsBase, BaseModel):
    """What moves the subject through"""
    typename: Literal['CtTable'] = Field(alias='__typename', default='CtTable', exclude=True)

class RecordedCtHardwareComponentsBaseCtTube(RecordedCtHardwareComponentsBase, BaseModel):
    """What makes the X-rays"""
    typename: Literal['CtTube'] = Field(alias='__typename', default='CtTube', exclude=True)
    anode: str | None = Field(default=None)

class RecordedCtHardwareComponentsBaseCatchAll(RecordedCtHardwareComponentsBase, BaseModel):
    """Catch all class for RecordedCtHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class RecordedCtHardware(BaseModel):
    """A CT scanner in typed parts and their wiring"""
    typename: Literal['CtHardware'] = Field(alias='__typename', default='CtHardware', exclude=True)
    components: tuple[Annotated[RecordedCtHardwareComponentsBaseCtCustomComponent | RecordedCtHardwareComponentsBaseCtDetector | RecordedCtHardwareComponentsBaseCtFilter | RecordedCtHardwareComponentsBaseCtGantry | RecordedCtHardwareComponentsBaseCtScanner | RecordedCtHardwareComponentsBaseCtTable | RecordedCtHardwareComponentsBaseCtTube, Field(discriminator='typename')] | RecordedCtHardwareComponentsBaseCatchAll, ...]
    model_config = ConfigDict(frozen=True)

class RecordedCt(MikroFetchable, BaseModel):
    """The CT scanner, and how it moved"""
    typename: Literal['CtRecording'] = Field(alias='__typename', default='CtRecording', exclude=True)
    acquisition: CtAcquisitionKind | None = Field(default=None)
    'How the gantry and table moved'
    contrast_agent: str | None = Field(default=None, alias='contrastAgent')
    'What the subject was given'
    hardware: RecordedCtHardware
    "The scanner's parts"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_RecordedCt
        name = 'RecordedCt'
        type = 'CtRecording'

class RecordedRigHardwareComponentsBase(BaseModel):
    """One part of an electrophysiology rig"""
    id: ID
    'Its id in the recording'
    kind: RigComponentKind
    'What it is'
    label: str | None = Field(default=None)
    'A display label'
    manufacturer: str | None = Field(default=None)
    'Its maker'
    model: str | None = Field(default=None)
    "The maker's model name"
    serial_number: str | None = Field(default=None, alias='serialNumber')
    'Its serial number'
    model_config = ConfigDict(frozen=True)

class RecordedRigHardwareComponentsBaseRigAmplifier(RecordedRigHardwareComponentsBase, BaseModel):
    """An amplifier"""
    typename: Literal['RigAmplifier'] = Field(alias='__typename', default='RigAmplifier', exclude=True)

class RecordedRigHardwareComponentsBaseRigBath(RecordedRigHardwareComponentsBase, BaseModel):
    """What the cells lie in"""
    typename: Literal['RigBath'] = Field(alias='__typename', default='RigBath', exclude=True)

class RecordedRigHardwareComponentsBaseRigCustomComponent(RecordedRigHardwareComponentsBase, BaseModel):
    """A part no other kind fits"""
    typename: Literal['RigCustomComponent'] = Field(alias='__typename', default='RigCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')

class RecordedRigHardwareComponentsBaseRigDigitizer(RecordedRigHardwareComponentsBase, BaseModel):
    """What turns the signal into numbers"""
    typename: Literal['RigDigitizer'] = Field(alias='__typename', default='RigDigitizer', exclude=True)
    bits: int | None = Field(default=None)

class RecordedRigHardwareComponentsBaseRigElectrode(RecordedRigHardwareComponentsBase, BaseModel):
    """What touches the cell, or lies beside it"""
    typename: Literal['RigElectrode'] = Field(alias='__typename', default='RigElectrode', exclude=True)
    electrode_type: RigElectrodeType | None = Field(default=None, alias='electrodeType')
    resistance: ElectricalResistance | None = Field(default=None)
    contacts: int | None = Field(default=None)
    filling: str | None = Field(default=None)

class RecordedRigHardwareComponentsBaseRigHeadstage(RecordedRigHardwareComponentsBase, BaseModel):
    """The first amplification, right at the electrode"""
    typename: Literal['RigHeadstage'] = Field(alias='__typename', default='RigHeadstage', exclude=True)

class RecordedRigHardwareComponentsBaseRigStimulator(RecordedRigHardwareComponentsBase, BaseModel):
    """What sends current through an electrode that does not record"""
    typename: Literal['RigStimulator'] = Field(alias='__typename', default='RigStimulator', exclude=True)

class RecordedRigHardwareComponentsBaseCatchAll(RecordedRigHardwareComponentsBase, BaseModel):
    """Catch all class for RecordedRigHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class RecordedRigHardwareConnections(BaseModel):
    """A wire between two components"""
    typename: Literal['DeviceConnection'] = Field(alias='__typename', default='DeviceConnection', exclude=True)
    source: ID
    target: ID
    model_config = ConfigDict(frozen=True)

class RecordedRigHardware(BaseModel):
    """An electrophysiology rig in typed parts and their wiring"""
    typename: Literal['RigHardware'] = Field(alias='__typename', default='RigHardware', exclude=True)
    components: tuple[Annotated[RecordedRigHardwareComponentsBaseRigAmplifier | RecordedRigHardwareComponentsBaseRigBath | RecordedRigHardwareComponentsBaseRigCustomComponent | RecordedRigHardwareComponentsBaseRigDigitizer | RecordedRigHardwareComponentsBaseRigElectrode | RecordedRigHardwareComponentsBaseRigHeadstage | RecordedRigHardwareComponentsBaseRigStimulator, Field(discriminator='typename')] | RecordedRigHardwareComponentsBaseCatchAll, ...]
    connections: tuple[RecordedRigHardwareConnections, ...]
    model_config = ConfigDict(frozen=True)

class RecordedRig(MikroFetchable, BaseModel):
    """The electrophysiology rig"""
    typename: Literal['RigRecording'] = Field(alias='__typename', default='RigRecording', exclude=True)
    hardware: RecordedRigHardware
    "The rig's parts"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_RecordedRig
        name = 'RecordedRig'
        type = 'RigRecording'

class AddedAxisValuePiecesWhere(BaseModel):
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    model_config = ConfigDict(frozen=True)

class AddedAxisValuePieces(BaseModel):
    """One part of the dataset, and what a setting was there"""
    typename: Literal['Piece'] = Field(alias='__typename', default='Piece', exclude=True)
    where: tuple[AddedAxisValuePiecesWhere, ...]
    'Which part'
    value: PlainAxisValue
    'What it was there, counted through the part'
    model_config = ConfigDict(frozen=True)

class AddedAxisValueConstantValue(PlainAxisValueConstantValue, BaseModel):
    typename: Literal['ConstantValue'] = Field(alias='__typename', default='ConstantValue', exclude=True)

class AddedAxisValueLinearValue(PlainAxisValueLinearValue, BaseModel):
    typename: Literal['LinearValue'] = Field(alias='__typename', default='LinearValue', exclude=True)

class AddedAxisValueListValue(PlainAxisValueListValue, BaseModel):
    typename: Literal['ListValue'] = Field(alias='__typename', default='ListValue', exclude=True)

class AddedAxisValuePiecesValue(PlainAxisValuePiecesValue, BaseModel):
    typename: Literal['PiecesValue'] = Field(alias='__typename', default='PiecesValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    pieces: tuple[AddedAxisValuePieces, ...]
    'The parts'

class AddedAxisValueLookupValue(PlainAxisValueLookupValue, BaseModel):
    typename: Literal['LookupValue'] = Field(alias='__typename', default='LookupValue', exclude=True)

class AddedAxisValueSumValue(PlainAxisValueSumValue, BaseModel):
    typename: Literal['SumValue'] = Field(alias='__typename', default='SumValue', exclude=True)
AddedAxisValue = AddedAxisValueConstantValue | AddedAxisValueLinearValue | AddedAxisValueListValue | AddedAxisValuePiecesValue | AddedAxisValueLookupValue | AddedAxisValueSumValue
'What a setting was, over the axes'

class PieceAxisValueConstantValue(PlainAxisValueConstantValue, BaseModel):
    typename: Literal['ConstantValue'] = Field(alias='__typename', default='ConstantValue', exclude=True)

class PieceAxisValueLinearValue(PlainAxisValueLinearValue, BaseModel):
    typename: Literal['LinearValue'] = Field(alias='__typename', default='LinearValue', exclude=True)

class PieceAxisValueListValue(PlainAxisValueListValue, BaseModel):
    typename: Literal['ListValue'] = Field(alias='__typename', default='ListValue', exclude=True)

class PieceAxisValuePiecesValue(PlainAxisValuePiecesValue, BaseModel):
    typename: Literal['PiecesValue'] = Field(alias='__typename', default='PiecesValue', exclude=True)

class PieceAxisValueLookupValue(PlainAxisValueLookupValue, BaseModel):
    typename: Literal['LookupValue'] = Field(alias='__typename', default='LookupValue', exclude=True)

class PieceAxisValueSumValue(PlainAxisValueSumValue, BaseModel):
    typename: Literal['SumValue'] = Field(alias='__typename', default='SumValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    values: tuple[AddedAxisValue, ...]
    'What is added'
PieceAxisValue = PieceAxisValueConstantValue | PieceAxisValueLinearValue | PieceAxisValueListValue | PieceAxisValuePiecesValue | PieceAxisValueLookupValue | PieceAxisValueSumValue
'What a setting was, over the axes'

class AxisValuePiecesWhere(BaseModel):
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    model_config = ConfigDict(frozen=True)

class AxisValuePieces(BaseModel):
    typename: Literal['Piece'] = Field(alias='__typename', default='Piece', exclude=True)
    where: tuple[AxisValuePiecesWhere, ...]
    'Which part'
    value: PieceAxisValue
    'What it was there, counted through the part'
    model_config = ConfigDict(frozen=True)

class AxisValueConstantValue(PlainAxisValueConstantValue, BaseModel):
    typename: Literal['ConstantValue'] = Field(alias='__typename', default='ConstantValue', exclude=True)

class AxisValueLinearValue(PlainAxisValueLinearValue, BaseModel):
    typename: Literal['LinearValue'] = Field(alias='__typename', default='LinearValue', exclude=True)

class AxisValueListValue(PlainAxisValueListValue, BaseModel):
    typename: Literal['ListValue'] = Field(alias='__typename', default='ListValue', exclude=True)

class AxisValuePiecesValue(PlainAxisValuePiecesValue, BaseModel):
    typename: Literal['PiecesValue'] = Field(alias='__typename', default='PiecesValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    pieces: tuple[AxisValuePieces, ...]
    'The parts'

class AxisValueLookupValue(PlainAxisValueLookupValue, BaseModel):
    typename: Literal['LookupValue'] = Field(alias='__typename', default='LookupValue', exclude=True)

class AxisValueSumValue(PlainAxisValueSumValue, BaseModel):
    typename: Literal['SumValue'] = Field(alias='__typename', default='SumValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    values: tuple[AddedAxisValue, ...]
    'What is added'
AxisValue = AxisValueConstantValue | AxisValueLinearValue | AxisValueListValue | AxisValuePiecesValue | AxisValueLookupValue | AxisValueSumValue
'What a setting was, over the axes'

class StatedSettingsSettings(BaseModel):
    """One setting of a part, as a block held it"""
    typename: Literal['StatedSetting'] = Field(alias='__typename', default='StatedSetting', exclude=True)
    name: str
    'The setting, e.g. `power`'
    value: AxisValue
    'What it was'
    model_config = ConfigDict(frozen=True)

class StatedSettings(MikroFetchable, BaseModel):
    """One part's settings, as a block held them"""
    typename: Literal['HeldSettings'] = Field(alias='__typename', default='HeldSettings', exclude=True)
    part: ID
    "The part's id in `recordedWith`"
    kind: SettingsKind
    'What kind of part it is'
    settings: tuple[StatedSettingsSettings, ...]
    'How it was set. Empty: only that it was used, a laser that was on'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_AddedAxisValue, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_AxisValue, _fragment_StatedSettings))
        name = 'StatedSettings'
        type = 'HeldSettings'

class RecordedBlockBase(BaseModel):
    """One block of a recording. They are listed as they were said, each before what is in it. A client that does not know a block's type says that there is something it cannot show"""
    index: int
    'Its place in the list'
    parent: int | None = Field(default=None)
    'The place of the block it is in. Null for the outermost'
    kind: BlockKind
    'What sort of block'
    where: tuple[KeptPositions, ...]
    'Only at these positions; empty: at all'
    at: AxisValue | None = Field(default=None)
    "When it began, counted from the start of what is around it. Of an MR sequence's pulses and readouts, the middle. Null: nobody said"

class RecordedBlockCatch(RecordedBlockBase):
    """Catch all class for RecordedBlockBase"""
    typename: str = Field(alias='__typename', exclude=True)
    "One block of a recording. They are listed as they were said, each before what is in it. A client that does not know a block's type says that there is something it cannot show"
    index: int
    'Its place in the list'
    parent: int | None = Field(default=None)
    'The place of the block it is in. Null for the outermost'
    kind: BlockKind
    'What sort of block'
    where: tuple[KeptPositions, ...]
    'Only at these positions; empty: at all'
    at: AxisValue | None = Field(default=None)
    "When it began, counted from the start of what is around it. Of an MR sequence's pulses and readouts, the middle. Null: nobody said"

class RecordedBlockRecordedGroup(RecordedBlockBase, BaseModel):
    """Several blocks as one"""
    typename: Literal['RecordedGroup'] = Field(alias='__typename', default='RecordedGroup', exclude=True)
    how: BlockOrder
    'How the blocks in it ran'
    combined: Combination | None = Field(default=None)
    'How the reads in it that made the same data became one value. Null: nobody said, or none did'

class RecordedBlockRecordedHold(RecordedBlockBase, BaseModel):
    """Settings that were kept, for a `duration` or while everything in it ran"""
    typename: Literal['RecordedHold'] = Field(alias='__typename', default='RecordedHold', exclude=True)
    how: BlockOrder
    'How the blocks in it ran'
    combined: Combination | None = Field(default=None)
    'How the reads in it that made the same data became one value. Null: nobody said, or none did'
    role: HoldRole | None = Field(default=None)
    'What it was for'
    settings: tuple[StatedSettings, ...]
    'What was held'
    duration: AxisValue | None = Field(default=None)
    'For how long. Null: as long as what is in it'

class RecordedBlockRecordedLoop(RecordedBlockBase, BaseModel):
    """Repeats what is in it"""
    typename: Literal['RecordedLoop'] = Field(alias='__typename', default='RecordedLoop', exclude=True)
    how: BlockOrder
    'How the blocks in it ran'
    combined: Combination | None = Field(default=None)
    'How the reads in it that made the same data became one value. Null: nobody said, or none did'
    over: tuple[KeptPositions, ...]
    'The axes it runs over, the slowest first. Empty for a loop the data does not show'
    name: str | None = Field(default=None)
    'What a loop the data does not show is called; values in it can follow it'
    times: int | None = Field(default=None)
    'How often a loop the data does not show ran'
    ordered: bool
    'Whether it went from the first position to the last. False: nobody said'
    triggered_by: ID | None = Field(default=None, alias='triggeredBy')
    'The id in `recordedWith` of what each turn waited for. Null: nothing, or nobody said'
    every: AxisValue | None = Field(default=None)
    'From the start of one turn to the start of the next'
    starts: AxisValue | None = Field(default=None)
    "When each turn began, counted from the loop's start"

class RecordedBlockRecordedRead(RecordedBlockBase, BaseModel):
    """A detector making data"""
    typename: Literal['RecordedRead'] = Field(alias='__typename', default='RecordedRead', exclude=True)
    part: ID | None = Field(default=None)
    'The id in `recordedWith` of what made the data. Null: nobody said'
    gives: tuple[str, ...]
    'The axes one readout makes at once'
    into: tuple[KeptPositions, ...]
    'Which positions it made'
    settings: tuple[StatedSettings, ...]
    'How it was set itself'
    duration: AxisValue | None = Field(default=None)
    'How long it took'
    measured_at: AxisValue | None = Field(default=None, alias='measuredAt')
    "When each readout really began, counted from the recording's `startedAt`"

class RecordedBlockRecordedReconstruction(RecordedBlockBase, BaseModel):
    """Around the reads that axes of the dataset were calculated from: the lines of an MR scan, the angles of a CT, the stripes of a SIM. The blocks in it name its raw `axes`, and not the ones that were calculated"""
    typename: Literal['RecordedReconstruction'] = Field(alias='__typename', default='RecordedReconstruction', exclude=True)
    how: BlockOrder
    'How the blocks in it ran'
    axes: tuple[RawAxis, ...]
    'What was read, and what became of it'
    method: str | None = Field(default=None)
    'What the calculation is called'
    kernel: str | None = Field(default=None)
    'Which filter it used, as the machine names it'
    corrections: tuple[str, ...]
    'What it corrected on the way, as the machine names it'

class RecordedBlockRecordedRoutine(RecordedBlockBase, BaseModel):
    """Something that worked by itself: once, as an autofocus, or while everything in it ran, as a focus lock. What it did is only a description: nothing the server says of a position is worked out from it, or from its `steps`"""
    typename: Literal['RecordedRoutine'] = Field(alias='__typename', default='RecordedRoutine', exclude=True)
    how: BlockOrder
    'How the blocks in it ran'
    name: str | None = Field(default=None)
    'What it is called'
    parts: tuple[ID, ...]
    'The ids in `recordedWith` of everything that took part'
    steps: tuple[int, ...]
    'Which of the blocks with it as their `parent` are how it worked, by `index`. The others ran while it did'
    description: str | None = Field(default=None)
    "How it was gone about, in somebody's own words"
    found: tuple[StatedSettings, ...]
    'What it came up with. Empty: nobody said, or nothing'
    duration: AxisValue | None = Field(default=None)
    'How long it took'

class RecordedWith(MikroFetchable, BaseModel):
    """What a dataset was recorded with: every part, and how they were connected"""
    typename: Literal['RecordedWith'] = Field(alias='__typename', default='RecordedWith', exclude=True)
    id: ID
    'Its id'
    kind: InstrumentKind
    'What sort of instrument it was'
    parts: tuple[Part, ...]
    'The hardware its elements are, by their names'
    light_path: LightPath | None = Field(default=None, alias='lightPath')
    'Every element the light could meet and every way it could go. No element says how it was set: the `recording` does. Null when no light path recorded it'
    mr: RecordedMr | None = Field(default=None)
    'The MR scanner. Null for any other instrument'
    em: RecordedEm | None = Field(default=None)
    'The electron microscope. Null for any other instrument'
    ct: RecordedCt | None = Field(default=None)
    'The CT scanner. Null for any other instrument'
    rig: RecordedRig | None = Field(default=None)
    'The electrophysiology rig. Null for any other instrument'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_ElementConfig, _fragment_Nominal, _fragment_PathPiece, _fragment_LightPath, _fragment_Part, _fragment_RecordedCt, _fragment_RecordedEm, _fragment_RecordedMr, _fragment_RecordedRig, _fragment_RecordedWith))
        name = 'RecordedWith'
        type = 'RecordedWith'

class RecordingStated(BaseModel):
    """What the machine states about its own doing that is no part's setting"""
    typename: Literal['Claim'] = Field(alias='__typename', default='Claim', exclude=True)
    kind: ClaimKind
    'What it claims'
    name: str | None = Field(default=None)
    'What the maker calls it, when it is an OTHER'
    of: str | None = Field(default=None)
    "What it is of, where the machine states several, e.g. 'whole body'"
    part: ID | None = Field(default=None)
    'The id in `recordedWith` of the part it is about, if it is about one'
    value: AxisValue
    'What it says it was'
    model_config = ConfigDict(frozen=True)

class RecordingBlocksBase(BaseModel):
    pass
    model_config = ConfigDict(frozen=True)

class RecordingBlocksBaseRecordedGroup(RecordedBlockRecordedGroup, RecordingBlocksBase, BaseModel):
    typename: Literal['RecordedGroup'] = Field(alias='__typename', default='RecordedGroup', exclude=True)

class RecordingBlocksBaseRecordedHold(RecordedBlockRecordedHold, RecordingBlocksBase, BaseModel):
    typename: Literal['RecordedHold'] = Field(alias='__typename', default='RecordedHold', exclude=True)

class RecordingBlocksBaseRecordedLoop(RecordedBlockRecordedLoop, RecordingBlocksBase, BaseModel):
    typename: Literal['RecordedLoop'] = Field(alias='__typename', default='RecordedLoop', exclude=True)

class RecordingBlocksBaseRecordedRead(RecordedBlockRecordedRead, RecordingBlocksBase, BaseModel):
    typename: Literal['RecordedRead'] = Field(alias='__typename', default='RecordedRead', exclude=True)

class RecordingBlocksBaseRecordedReconstruction(RecordedBlockRecordedReconstruction, RecordingBlocksBase, BaseModel):
    typename: Literal['RecordedReconstruction'] = Field(alias='__typename', default='RecordedReconstruction', exclude=True)

class RecordingBlocksBaseRecordedRoutine(RecordedBlockRecordedRoutine, RecordingBlocksBase, BaseModel):
    typename: Literal['RecordedRoutine'] = Field(alias='__typename', default='RecordedRoutine', exclude=True)

class RecordingBlocksBaseCatchAll(RecordedBlockCatch, RecordingBlocksBase, BaseModel):
    """Catch all class for RecordingBlocksBase"""
    typename: str = Field(alias='__typename', exclude=True)

class Recording(MikroFetchable, BaseModel):
    """How a dataset was recorded: what was held, repeated and read, and when. What nobody mentioned is not known; it was not necessarily off"""
    typename: Literal['Recording'] = Field(alias='__typename', default='Recording', exclude=True)
    id: ID
    'Its id'
    started_at: datetime | None = Field(default=None, alias='startedAt')
    'When it began; every time in it counts from here. Null: nobody said'
    ended_at: datetime | None = Field(default=None, alias='endedAt')
    'When it was over, as somebody said it. Null: nobody said'
    stated: tuple[RecordingStated, ...]
    'What the machine states about its own doing: a dose, the angle its light met the sample at'
    blocks: tuple[Annotated[RecordingBlocksBaseRecordedGroup | RecordingBlocksBaseRecordedHold | RecordingBlocksBaseRecordedLoop | RecordingBlocksBaseRecordedRead | RecordingBlocksBaseRecordedReconstruction | RecordingBlocksBaseRecordedRoutine, Field(discriminator='typename')] | RecordingBlocksBaseCatchAll, ...]
    'Its blocks, each before what is in it: a tree, by their `parent`'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_AddedAxisValue, _fragment_KeptPositions, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_RawAxis, _fragment_StatedSettings, _fragment_AxisValue, _fragment_RecordedBlock, _fragment_Recording))
        name = 'Recording'
        type = 'Recording'

class GetRecordingQueryArrayDataset(DatasetTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    recorded_with: RecordedWith | None = Field(default=None, alias='recordedWith')
    'What it was recorded with: every part, and how they were connected. Null when nobody said, and on data computed from other data: ask what it was computed from'
    recording: Recording | None = Field(default=None)
    'How it was recorded: what was held, repeated and read, and when. Null when nobody said'
    model_config = ConfigDict(frozen=True)

class GetRecordingQuery(BaseModel):
    """ What a dataset was recorded with, and how."""
    array_dataset: GetRecordingQueryArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_ElementConfig, _fragment_Nominal, _fragment_AddedAxisValue, _fragment_KeptPositions, _fragment_PathPiece, _fragment_PieceAxisValue, _fragment_PlainAxisValue, _fragment_RawAxis, _fragment_StatedSettings, _fragment_AxisValue, _fragment_LightPath, _fragment_Part, _fragment_RecordedBlock, _fragment_RecordedCt, _fragment_RecordedEm, _fragment_RecordedMr, _fragment_RecordedRig, _fragment_RecordedWith, _fragment_Recording, 'query GetRecording($id: ID!) {\n  arrayDataset(id: $id) {\n    id\n    recordedWith {\n      ...RecordedWith\n      __typename\n    }\n    recording {\n      ...Recording\n      __typename\n    }\n    __typename\n  }\n}'))
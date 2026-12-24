from kanne.scalars import Angle, ElectricalResistance, GenericQuantity, Length, MagneticFluxDensity
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Literal
from .base import _DeferredModel
from .documents import _fragment_ElementConfig, _fragment_LightPath, _fragment_Nominal, _fragment_NominalBasis, _fragment_Part, _fragment_PathPiece, _fragment_RecordedCt, _fragment_RecordedEm, _fragment_RecordedMr, _fragment_RecordedRig, _fragment_RecordedWith
from .enums import CtAcquisitionKind, CtComponentKind, CtDetectorType, DetectorMode, EmAberration, EmComponentKind, EmDetectorType, EmEmitterType, EmLensRole, EmMode, InstrumentKind, MrCoilType, MrComponentKind, RigComponentKind, RigElectrodeType
from .light_path import LightPath
from .nominal_basis import NominalBasis
from .part import Part

class RecordedMrHardwareComponentsBase(_DeferredModel):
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
    basis: tuple[NominalBasis, ...] | None = Field(default=None)
    'How some of what it is, is known. What it does not name, the part or its maker says'
    model_config = ConfigDict(frozen=True)

class RecordedMrHardwareComponentsBaseMrCoil(RecordedMrHardwareComponentsBase, _DeferredModel):
    typename: Literal['MrCoil'] = Field(alias='__typename', default='MrCoil', exclude=True)
    coil_type: MrCoilType | None = Field(default=None, alias='coilType')
    transmits: bool | None = Field(default=None)
    receives: bool | None = Field(default=None)
    channels: int | None = Field(default=None)

class RecordedMrHardwareComponentsBaseMrCustomComponent(RecordedMrHardwareComponentsBase, _DeferredModel):
    typename: Literal['MrCustomComponent'] = Field(alias='__typename', default='MrCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')

class RecordedMrHardwareComponentsBaseMrGradient(RecordedMrHardwareComponentsBase, _DeferredModel):
    typename: Literal['MrGradient'] = Field(alias='__typename', default='MrGradient', exclude=True)
    max_amplitude: GenericQuantity | None = Field(default=None, alias='maxAmplitude')
    max_slew_rate: GenericQuantity | None = Field(default=None, alias='maxSlewRate')

class RecordedMrHardwareComponentsBaseMrMagnet(RecordedMrHardwareComponentsBase, _DeferredModel):
    typename: Literal['MrMagnet'] = Field(alias='__typename', default='MrMagnet', exclude=True)
    field_strength: MagneticFluxDensity | None = Field(default=None, alias='fieldStrength')
    bore: Length | None = Field(default=None)

class RecordedMrHardwareComponentsBaseMrScanner(RecordedMrHardwareComponentsBase, _DeferredModel):
    typename: Literal['MrScanner'] = Field(alias='__typename', default='MrScanner', exclude=True)

class RecordedMrHardwareComponentsBaseMrShim(RecordedMrHardwareComponentsBase, _DeferredModel):
    typename: Literal['MrShim'] = Field(alias='__typename', default='MrShim', exclude=True)

class RecordedMrHardwareComponentsBaseMrTable(RecordedMrHardwareComponentsBase, _DeferredModel):
    typename: Literal['MrTable'] = Field(alias='__typename', default='MrTable', exclude=True)

class RecordedMrHardwareComponentsBaseCatchAll(RecordedMrHardwareComponentsBase, _DeferredModel):
    """Catch all class for RecordedMrHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class RecordedMrHardware(_DeferredModel):
    typename: Literal['MrHardware'] = Field(alias='__typename', default='MrHardware', exclude=True)
    components: tuple[Annotated[RecordedMrHardwareComponentsBaseMrCoil | RecordedMrHardwareComponentsBaseMrCustomComponent | RecordedMrHardwareComponentsBaseMrGradient | RecordedMrHardwareComponentsBaseMrMagnet | RecordedMrHardwareComponentsBaseMrScanner | RecordedMrHardwareComponentsBaseMrShim | RecordedMrHardwareComponentsBaseMrTable, Field(discriminator='typename')] | RecordedMrHardwareComponentsBaseCatchAll, ...]
    model_config = ConfigDict(frozen=True)

class RecordedMr(MikroFetchable, _DeferredModel):
    """The MR scanner"""
    typename: Literal['MrRecording'] = Field(alias='__typename', default='MrRecording', exclude=True)
    hardware: RecordedMrHardware
    "The scanner's parts"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_RecordedMr))
        name = 'RecordedMr'
        type = 'MrRecording'

class RecordedEmHardwareComponentsBase(_DeferredModel):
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
    basis: tuple[NominalBasis, ...] | None = Field(default=None)
    'How some of what it is, is known. What it does not name, the part or its maker says'
    model_config = ConfigDict(frozen=True)

class RecordedEmHardwareComponentsBaseEmAperture(RecordedEmHardwareComponentsBase, _DeferredModel):
    typename: Literal['EmAperture'] = Field(alias='__typename', default='EmAperture', exclude=True)
    role: EmLensRole | None = Field(default=None)
    diameter: Length | None = Field(default=None)

class RecordedEmHardwareComponentsBaseEmCorrector(RecordedEmHardwareComponentsBase, _DeferredModel):
    typename: Literal['EmCorrector'] = Field(alias='__typename', default='EmCorrector', exclude=True)
    role: EmLensRole | None = Field(default=None)
    corrects: tuple[EmAberration, ...]

class RecordedEmHardwareComponentsBaseEmCustomComponent(RecordedEmHardwareComponentsBase, _DeferredModel):
    typename: Literal['EmCustomComponent'] = Field(alias='__typename', default='EmCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')

class RecordedEmHardwareComponentsBaseEmDetector(RecordedEmHardwareComponentsBase, _DeferredModel):
    typename: Literal['EmDetector'] = Field(alias='__typename', default='EmDetector', exclude=True)
    detector_type: EmDetectorType | None = Field(default=None, alias='detectorType')
    pixel_size: Length | None = Field(default=None, alias='pixelSize')
    modes: tuple[DetectorMode, ...]

class RecordedEmHardwareComponentsBaseEmEnergyFilter(RecordedEmHardwareComponentsBase, _DeferredModel):
    typename: Literal['EmEnergyFilter'] = Field(alias='__typename', default='EmEnergyFilter', exclude=True)
    in_column: bool | None = Field(default=None, alias='inColumn')

class RecordedEmHardwareComponentsBaseEmIonColumn(RecordedEmHardwareComponentsBase, _DeferredModel):
    typename: Literal['EmIonColumn'] = Field(alias='__typename', default='EmIonColumn', exclude=True)
    species: str | None = Field(default=None)

class RecordedEmHardwareComponentsBaseEmLens(RecordedEmHardwareComponentsBase, _DeferredModel):
    typename: Literal['EmLens'] = Field(alias='__typename', default='EmLens', exclude=True)
    role: EmLensRole | None = Field(default=None)
    spherical_aberration: Length | None = Field(default=None, alias='sphericalAberration')
    chromatic_aberration: Length | None = Field(default=None, alias='chromaticAberration')
    focal_length: Length | None = Field(default=None, alias='focalLength')

class RecordedEmHardwareComponentsBaseEmMicroscope(RecordedEmHardwareComponentsBase, _DeferredModel):
    typename: Literal['EmMicroscope'] = Field(alias='__typename', default='EmMicroscope', exclude=True)

class RecordedEmHardwareComponentsBaseEmMonochromator(RecordedEmHardwareComponentsBase, _DeferredModel):
    typename: Literal['EmMonochromator'] = Field(alias='__typename', default='EmMonochromator', exclude=True)
    energy_spread: GenericQuantity | None = Field(default=None, alias='energySpread')

class RecordedEmHardwareComponentsBaseEmPhasePlate(RecordedEmHardwareComponentsBase, _DeferredModel):
    typename: Literal['EmPhasePlate'] = Field(alias='__typename', default='EmPhasePlate', exclude=True)

class RecordedEmHardwareComponentsBaseEmSource(RecordedEmHardwareComponentsBase, _DeferredModel):
    typename: Literal['EmSource'] = Field(alias='__typename', default='EmSource', exclude=True)
    emitter: EmEmitterType | None = Field(default=None)
    material: str | None = Field(default=None)
    energy_spread: GenericQuantity | None = Field(default=None, alias='energySpread')

class RecordedEmHardwareComponentsBaseEmStage(RecordedEmHardwareComponentsBase, _DeferredModel):
    typename: Literal['EmStage'] = Field(alias='__typename', default='EmStage', exclude=True)
    max_tilt: Angle | None = Field(default=None, alias='maxTilt')
    cryo: bool | None = Field(default=None)

class RecordedEmHardwareComponentsBaseCatchAll(RecordedEmHardwareComponentsBase, _DeferredModel):
    """Catch all class for RecordedEmHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class RecordedEmHardware(_DeferredModel):
    typename: Literal['EmHardware'] = Field(alias='__typename', default='EmHardware', exclude=True)
    components: tuple[Annotated[RecordedEmHardwareComponentsBaseEmAperture | RecordedEmHardwareComponentsBaseEmCorrector | RecordedEmHardwareComponentsBaseEmCustomComponent | RecordedEmHardwareComponentsBaseEmDetector | RecordedEmHardwareComponentsBaseEmEnergyFilter | RecordedEmHardwareComponentsBaseEmIonColumn | RecordedEmHardwareComponentsBaseEmLens | RecordedEmHardwareComponentsBaseEmMicroscope | RecordedEmHardwareComponentsBaseEmMonochromator | RecordedEmHardwareComponentsBaseEmPhasePlate | RecordedEmHardwareComponentsBaseEmSource | RecordedEmHardwareComponentsBaseEmStage, Field(discriminator='typename')] | RecordedEmHardwareComponentsBaseCatchAll, ...]
    model_config = ConfigDict(frozen=True)

class RecordedEm(MikroFetchable, _DeferredModel):
    """The electron microscope, and how its beam met the specimen"""
    typename: Literal['EmRecording'] = Field(alias='__typename', default='EmRecording', exclude=True)
    mode: EmMode | None = Field(default=None)
    'How the beam met the specimen'
    hardware: RecordedEmHardware
    'Its parts, in the order the beam meets them'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_RecordedEm))
        name = 'RecordedEm'
        type = 'EmRecording'

class RecordedCtHardwareComponentsBase(_DeferredModel):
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
    basis: tuple[NominalBasis, ...] | None = Field(default=None)
    'How some of what it is, is known. What it does not name, the part or its maker says'
    model_config = ConfigDict(frozen=True)

class RecordedCtHardwareComponentsBaseCtCustomComponent(RecordedCtHardwareComponentsBase, _DeferredModel):
    """A part no other kind fits"""
    typename: Literal['CtCustomComponent'] = Field(alias='__typename', default='CtCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')

class RecordedCtHardwareComponentsBaseCtDetector(RecordedCtHardwareComponentsBase, _DeferredModel):
    """A detector"""
    typename: Literal['CtDetector'] = Field(alias='__typename', default='CtDetector', exclude=True)
    detector_type: CtDetectorType | None = Field(default=None, alias='detectorType')
    rows: int | None = Field(default=None)
    pixel_size: Length | None = Field(default=None, alias='pixelSize')

class RecordedCtHardwareComponentsBaseCtFilter(RecordedCtHardwareComponentsBase, _DeferredModel):
    """What takes away the soft X-rays"""
    typename: Literal['CtFilter'] = Field(alias='__typename', default='CtFilter', exclude=True)
    material: str | None = Field(default=None)
    thickness: Length | None = Field(default=None)

class RecordedCtHardwareComponentsBaseCtGantry(RecordedCtHardwareComponentsBase, _DeferredModel):
    """What tube and detector turn on; on a micro-CT, what turns the subject"""
    typename: Literal['CtGantry'] = Field(alias='__typename', default='CtGantry', exclude=True)
    bore: Length | None = Field(default=None)

class RecordedCtHardwareComponentsBaseCtScanner(RecordedCtHardwareComponentsBase, _DeferredModel):
    """The system as its maker sells it: where the maker, model and serial number of a header belong"""
    typename: Literal['CtScanner'] = Field(alias='__typename', default='CtScanner', exclude=True)

class RecordedCtHardwareComponentsBaseCtTable(RecordedCtHardwareComponentsBase, _DeferredModel):
    """What moves the subject through"""
    typename: Literal['CtTable'] = Field(alias='__typename', default='CtTable', exclude=True)

class RecordedCtHardwareComponentsBaseCtTube(RecordedCtHardwareComponentsBase, _DeferredModel):
    """What makes the X-rays"""
    typename: Literal['CtTube'] = Field(alias='__typename', default='CtTube', exclude=True)
    anode: str | None = Field(default=None)

class RecordedCtHardwareComponentsBaseCatchAll(RecordedCtHardwareComponentsBase, _DeferredModel):
    """Catch all class for RecordedCtHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class RecordedCtHardware(_DeferredModel):
    """A CT scanner in typed parts and their wiring"""
    typename: Literal['CtHardware'] = Field(alias='__typename', default='CtHardware', exclude=True)
    components: tuple[Annotated[RecordedCtHardwareComponentsBaseCtCustomComponent | RecordedCtHardwareComponentsBaseCtDetector | RecordedCtHardwareComponentsBaseCtFilter | RecordedCtHardwareComponentsBaseCtGantry | RecordedCtHardwareComponentsBaseCtScanner | RecordedCtHardwareComponentsBaseCtTable | RecordedCtHardwareComponentsBaseCtTube, Field(discriminator='typename')] | RecordedCtHardwareComponentsBaseCatchAll, ...]
    model_config = ConfigDict(frozen=True)

class RecordedCt(MikroFetchable, _DeferredModel):
    """The CT scanner, and how it moved"""
    typename: Literal['CtRecording'] = Field(alias='__typename', default='CtRecording', exclude=True)
    acquisition: CtAcquisitionKind | None = Field(default=None)
    'How the gantry and table moved'
    hardware: RecordedCtHardware
    "The scanner's parts"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_RecordedCt))
        name = 'RecordedCt'
        type = 'CtRecording'

class RecordedRigHardwareComponentsBase(_DeferredModel):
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
    basis: tuple[NominalBasis, ...] | None = Field(default=None)
    'How some of what it is, is known. What it does not name, the part or its maker says'
    model_config = ConfigDict(frozen=True)

class RecordedRigHardwareComponentsBaseRigAmplifier(RecordedRigHardwareComponentsBase, _DeferredModel):
    """An amplifier"""
    typename: Literal['RigAmplifier'] = Field(alias='__typename', default='RigAmplifier', exclude=True)

class RecordedRigHardwareComponentsBaseRigBath(RecordedRigHardwareComponentsBase, _DeferredModel):
    """What the cells lie in"""
    typename: Literal['RigBath'] = Field(alias='__typename', default='RigBath', exclude=True)

class RecordedRigHardwareComponentsBaseRigCustomComponent(RecordedRigHardwareComponentsBase, _DeferredModel):
    """A part no other kind fits"""
    typename: Literal['RigCustomComponent'] = Field(alias='__typename', default='RigCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')

class RecordedRigHardwareComponentsBaseRigDigitizer(RecordedRigHardwareComponentsBase, _DeferredModel):
    """What turns the signal into numbers"""
    typename: Literal['RigDigitizer'] = Field(alias='__typename', default='RigDigitizer', exclude=True)
    bits: int | None = Field(default=None)

class RecordedRigHardwareComponentsBaseRigElectrode(RecordedRigHardwareComponentsBase, _DeferredModel):
    """What touches the cell, or lies beside it"""
    typename: Literal['RigElectrode'] = Field(alias='__typename', default='RigElectrode', exclude=True)
    electrode_type: RigElectrodeType | None = Field(default=None, alias='electrodeType')
    resistance: ElectricalResistance | None = Field(default=None)
    contacts: int | None = Field(default=None)
    filling: str | None = Field(default=None)

class RecordedRigHardwareComponentsBaseRigHeadstage(RecordedRigHardwareComponentsBase, _DeferredModel):
    """The first amplification, right at the electrode"""
    typename: Literal['RigHeadstage'] = Field(alias='__typename', default='RigHeadstage', exclude=True)

class RecordedRigHardwareComponentsBaseRigStimulator(RecordedRigHardwareComponentsBase, _DeferredModel):
    """What sends current through an electrode that does not record"""
    typename: Literal['RigStimulator'] = Field(alias='__typename', default='RigStimulator', exclude=True)

class RecordedRigHardwareComponentsBaseCatchAll(RecordedRigHardwareComponentsBase, _DeferredModel):
    """Catch all class for RecordedRigHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class RecordedRigHardwareConnections(_DeferredModel):
    """A wire between two components"""
    typename: Literal['DeviceConnection'] = Field(alias='__typename', default='DeviceConnection', exclude=True)
    source: ID
    target: ID
    model_config = ConfigDict(frozen=True)

class RecordedRigHardware(_DeferredModel):
    """An electrophysiology rig in typed parts and their wiring"""
    typename: Literal['RigHardware'] = Field(alias='__typename', default='RigHardware', exclude=True)
    components: tuple[Annotated[RecordedRigHardwareComponentsBaseRigAmplifier | RecordedRigHardwareComponentsBaseRigBath | RecordedRigHardwareComponentsBaseRigCustomComponent | RecordedRigHardwareComponentsBaseRigDigitizer | RecordedRigHardwareComponentsBaseRigElectrode | RecordedRigHardwareComponentsBaseRigHeadstage | RecordedRigHardwareComponentsBaseRigStimulator, Field(discriminator='typename')] | RecordedRigHardwareComponentsBaseCatchAll, ...]
    connections: tuple[RecordedRigHardwareConnections, ...]
    model_config = ConfigDict(frozen=True)

class RecordedRig(MikroFetchable, _DeferredModel):
    """The electrophysiology rig"""
    typename: Literal['RigRecording'] = Field(alias='__typename', default='RigRecording', exclude=True)
    hardware: RecordedRigHardware
    "The rig's parts"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_RecordedRig))
        name = 'RecordedRig'
        type = 'RigRecording'

class RecordedWith(MikroFetchable, _DeferredModel):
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
        document = '\n\n'.join((_fragment_ElementConfig, _fragment_Nominal, _fragment_NominalBasis, _fragment_PathPiece, _fragment_LightPath, _fragment_Part, _fragment_RecordedCt, _fragment_RecordedEm, _fragment_RecordedMr, _fragment_RecordedRig, _fragment_RecordedWith))
        name = 'RecordedWith'
        type = 'RecordedWith'
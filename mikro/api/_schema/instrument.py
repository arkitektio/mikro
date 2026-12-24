from datetime import datetime
from kanne.scalars import Angle, GenericQuantity, Length, MagneticFluxDensity
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Literal
from .base import _DeferredModel
from .documents import _fragment_EmHardware, _fragment_Instrument, _fragment_MrHardware, _fragment_NominalBasis
from .enums import ElementKind, EmAberration, EmComponentKind, EmDetectorType, EmEmitterType, EmLensRole, InstrumentModality, MrCoilType, MrComponentKind, MrNucleus
from .nominal_basis import NominalBasis

class MrHardwareComponentsBase(_DeferredModel):
    """One part of an MR scanner"""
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

class MrHardwareComponentsBaseMrCoil(MrHardwareComponentsBase, _DeferredModel):
    """A coil that transmits, receives or both"""
    typename: Literal['MrCoil'] = Field(alias='__typename', default='MrCoil', exclude=True)
    coil_type: MrCoilType | None = Field(default=None, alias='coilType')
    transmits: bool | None = Field(default=None)
    receives: bool | None = Field(default=None)
    channels: int | None = Field(default=None)
    nuclei: tuple[MrNucleus, ...]

class MrHardwareComponentsSettings(_DeferredModel):
    typename: Literal['Setting'] = Field(alias='__typename', default='Setting', exclude=True)
    name: str
    quantity: GenericQuantity | None = Field(default=None)
    number: float | None = Field(default=None)
    text: str | None = Field(default=None)
    flag: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class MrHardwareComponentsBaseMrCustomComponent(MrHardwareComponentsBase, _DeferredModel):
    """A part no other kind fits. It may have done any step"""
    typename: Literal['MrCustomComponent'] = Field(alias='__typename', default='MrCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')
    description: str | None = Field(default=None)
    settings: tuple[MrHardwareComponentsSettings, ...]

class MrHardwareComponentsBaseMrGradient(MrHardwareComponentsBase, _DeferredModel):
    """The gradient system"""
    typename: Literal['MrGradient'] = Field(alias='__typename', default='MrGradient', exclude=True)
    max_amplitude: GenericQuantity | None = Field(default=None, alias='maxAmplitude')
    max_slew_rate: GenericQuantity | None = Field(default=None, alias='maxSlewRate')

class MrHardwareComponentsBaseMrMagnet(MrHardwareComponentsBase, _DeferredModel):
    """The static field"""
    typename: Literal['MrMagnet'] = Field(alias='__typename', default='MrMagnet', exclude=True)
    field_strength: MagneticFluxDensity | None = Field(default=None, alias='fieldStrength')
    bore: Length | None = Field(default=None)

class MrHardwareComponentsBaseMrScanner(MrHardwareComponentsBase, _DeferredModel):
    """The system as its maker sells it: where the maker, model and serial number of a header belong"""
    typename: Literal['MrScanner'] = Field(alias='__typename', default='MrScanner', exclude=True)

class MrHardwareComponentsBaseMrShim(MrHardwareComponentsBase, _DeferredModel):
    """The coils that even out the static field"""
    typename: Literal['MrShim'] = Field(alias='__typename', default='MrShim', exclude=True)

class MrHardwareComponentsBaseMrTable(MrHardwareComponentsBase, _DeferredModel):
    """What moves the subject through"""
    typename: Literal['MrTable'] = Field(alias='__typename', default='MrTable', exclude=True)

class MrHardwareComponentsBaseCatchAll(MrHardwareComponentsBase, _DeferredModel):
    """Catch all class for MrHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class MrHardwareGroups(_DeferredModel):
    """Components of which at most one is engaged at a time"""
    typename: Literal['DeviceComponentGroup'] = Field(alias='__typename', default='DeviceComponentGroup', exclude=True)
    name: str
    components: tuple[ID, ...]
    model_config = ConfigDict(frozen=True)

class MrHardware(MikroFetchable, _DeferredModel):
    """An MR scanner in typed parts, their wiring and groups"""
    typename: Literal['MrHardware'] = Field(alias='__typename', default='MrHardware', exclude=True)
    components: tuple[Annotated[MrHardwareComponentsBaseMrCoil | MrHardwareComponentsBaseMrCustomComponent | MrHardwareComponentsBaseMrGradient | MrHardwareComponentsBaseMrMagnet | MrHardwareComponentsBaseMrScanner | MrHardwareComponentsBaseMrShim | MrHardwareComponentsBaseMrTable, Field(discriminator='typename')] | MrHardwareComponentsBaseCatchAll, ...]
    groups: tuple[MrHardwareGroups, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_MrHardware))
        name = 'MrHardware'
        type = 'MrHardware'

class EmHardwareComponentsBase(_DeferredModel):
    """One part of an electron microscope"""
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

class EmHardwareComponentsBaseEmAperture(EmHardwareComponentsBase, _DeferredModel):
    """One hole. The holes of a strip are a group, of which one is engaged"""
    typename: Literal['EmAperture'] = Field(alias='__typename', default='EmAperture', exclude=True)
    role: EmLensRole | None = Field(default=None)
    diameter: Length | None = Field(default=None)

class EmHardwareComponentsBaseEmCorrector(EmHardwareComponentsBase, _DeferredModel):
    """What takes a lens's aberrations away"""
    typename: Literal['EmCorrector'] = Field(alias='__typename', default='EmCorrector', exclude=True)
    role: EmLensRole | None = Field(default=None)
    corrects: tuple[EmAberration, ...]

class EmHardwareComponentsSettings(_DeferredModel):
    typename: Literal['Setting'] = Field(alias='__typename', default='Setting', exclude=True)
    name: str
    quantity: GenericQuantity | None = Field(default=None)
    number: float | None = Field(default=None)
    text: str | None = Field(default=None)
    flag: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class EmHardwareComponentsBaseEmCustomComponent(EmHardwareComponentsBase, _DeferredModel):
    """A part no other kind fits"""
    typename: Literal['EmCustomComponent'] = Field(alias='__typename', default='EmCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')
    description: str | None = Field(default=None)
    settings: tuple[EmHardwareComponentsSettings, ...]

class EmHardwareComponentsBaseEmDetector(EmHardwareComponentsBase, _DeferredModel):
    """A detector"""
    typename: Literal['EmDetector'] = Field(alias='__typename', default='EmDetector', exclude=True)
    detector_type: EmDetectorType | None = Field(default=None, alias='detectorType')
    pixel_size: Length | None = Field(default=None, alias='pixelSize')

class EmHardwareComponentsBaseEmEnergyFilter(EmHardwareComponentsBase, _DeferredModel):
    """What sorts the electrons by the energy they lost"""
    typename: Literal['EmEnergyFilter'] = Field(alias='__typename', default='EmEnergyFilter', exclude=True)
    in_column: bool | None = Field(default=None, alias='inColumn')

class EmHardwareComponentsBaseEmIonColumn(EmHardwareComponentsBase, _DeferredModel):
    """The focused ion beam of a FIB-SEM"""
    typename: Literal['EmIonColumn'] = Field(alias='__typename', default='EmIonColumn', exclude=True)
    species: str | None = Field(default=None)

class EmHardwareComponentsBaseEmLens(EmHardwareComponentsBase, _DeferredModel):
    """A magnetic lens"""
    typename: Literal['EmLens'] = Field(alias='__typename', default='EmLens', exclude=True)
    role: EmLensRole | None = Field(default=None)
    spherical_aberration: Length | None = Field(default=None, alias='sphericalAberration')
    chromatic_aberration: Length | None = Field(default=None, alias='chromaticAberration')
    focal_length: Length | None = Field(default=None, alias='focalLength')

class EmHardwareComponentsBaseEmMicroscope(EmHardwareComponentsBase, _DeferredModel):
    """The system as its maker sells it: where the maker, model and serial number of a header belong"""
    typename: Literal['EmMicroscope'] = Field(alias='__typename', default='EmMicroscope', exclude=True)

class EmHardwareComponentsBaseEmMonochromator(EmHardwareComponentsBase, _DeferredModel):
    """What narrows the beam's energies"""
    typename: Literal['EmMonochromator'] = Field(alias='__typename', default='EmMonochromator', exclude=True)
    energy_spread: GenericQuantity | None = Field(default=None, alias='energySpread')

class EmHardwareComponentsBaseEmPhasePlate(EmHardwareComponentsBase, _DeferredModel):
    """What shifts the phase of the electrons that did not scatter"""
    typename: Literal['EmPhasePlate'] = Field(alias='__typename', default='EmPhasePlate', exclude=True)

class EmHardwareComponentsBaseEmSource(EmHardwareComponentsBase, _DeferredModel):
    """What frees the electrons"""
    typename: Literal['EmSource'] = Field(alias='__typename', default='EmSource', exclude=True)
    emitter: EmEmitterType | None = Field(default=None)
    material: str | None = Field(default=None)
    energy_spread: GenericQuantity | None = Field(default=None, alias='energySpread')

class EmHardwareComponentsBaseEmStage(EmHardwareComponentsBase, _DeferredModel):
    """What holds the specimen"""
    typename: Literal['EmStage'] = Field(alias='__typename', default='EmStage', exclude=True)
    max_tilt: Angle | None = Field(default=None, alias='maxTilt')
    cryo: bool | None = Field(default=None)

class EmHardwareComponentsBaseCatchAll(EmHardwareComponentsBase, _DeferredModel):
    """Catch all class for EmHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class EmHardwareGroups(_DeferredModel):
    typename: Literal['DeviceComponentGroup'] = Field(alias='__typename', default='DeviceComponentGroup', exclude=True)
    name: str
    components: tuple[ID, ...]
    model_config = ConfigDict(frozen=True)

class EmHardware(MikroFetchable, _DeferredModel):
    """An electron microscope in typed parts, their order in the beam and groups"""
    typename: Literal['EmHardware'] = Field(alias='__typename', default='EmHardware', exclude=True)
    components: tuple[Annotated[EmHardwareComponentsBaseEmAperture | EmHardwareComponentsBaseEmCorrector | EmHardwareComponentsBaseEmCustomComponent | EmHardwareComponentsBaseEmDetector | EmHardwareComponentsBaseEmEnergyFilter | EmHardwareComponentsBaseEmIonColumn | EmHardwareComponentsBaseEmLens | EmHardwareComponentsBaseEmMicroscope | EmHardwareComponentsBaseEmMonochromator | EmHardwareComponentsBaseEmPhasePlate | EmHardwareComponentsBaseEmSource | EmHardwareComponentsBaseEmStage, Field(discriminator='typename')] | EmHardwareComponentsBaseCatchAll, ...]
    groups: tuple[EmHardwareGroups, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_EmHardware))
        name = 'EmHardware'
        type = 'EmHardware'

class InstrumentGraphElementsBase(_DeferredModel):
    """Common interface for all optical elements"""
    id: ID
    "The element's id, authored and unique within its instrument"
    label: str
    'Element label'
    kind: ElementKind
    'Element kind'
    manufacturer: str | None = Field(default=None)
    model: str | None = Field(default=None)
    serial_number: str | None = Field(default=None, alias='serialNumber')
    part_key: str | None = Field(default=None, alias='partKey')
    'The part it is, as its converter keyed it; `Instrument.parts` holds the parts'
    asset: str | None = Field(default=None)
    'What the element looks like: a kulisse model by content (`sha256:<hex>`), matched against `KulisseStore.ref`. It may name a model not uploaded yet; `Instrument.assets` holds those that are'
    model_config = ConfigDict(frozen=True)

class InstrumentGraphElementsBaseApertureElement(InstrumentGraphElementsBase, _DeferredModel):
    """A stop: a hole of some diameter. A pinhole with no confocal claim attached"""
    typename: Literal['ApertureElement'] = Field(alias='__typename', default='ApertureElement', exclude=True)

class InstrumentGraphElementsBaseBeamSplitterElement(InstrumentGraphElementsBase, _DeferredModel):
    """Beam splitter"""
    typename: Literal['BeamSplitterElement'] = Field(alias='__typename', default='BeamSplitterElement', exclude=True)

class InstrumentGraphElementsBaseCCDElement(InstrumentGraphElementsBase, _DeferredModel):
    """Detector"""
    typename: Literal['CCDElement'] = Field(alias='__typename', default='CCDElement', exclude=True)

class InstrumentGraphElementsBaseCustomElement(InstrumentGraphElementsBase, _DeferredModel):
    """An element no other kind fits, named by what it is"""
    typename: Literal['CustomElement'] = Field(alias='__typename', default='CustomElement', exclude=True)

class InstrumentGraphElementsBaseDetectorElement(InstrumentGraphElementsBase, _DeferredModel):
    """Detector"""
    typename: Literal['DetectorElement'] = Field(alias='__typename', default='DetectorElement', exclude=True)

class InstrumentGraphElementsBaseFilterElement(InstrumentGraphElementsBase, _DeferredModel):
    """A filter"""
    typename: Literal['FilterElement'] = Field(alias='__typename', default='FilterElement', exclude=True)

class InstrumentGraphElementsBaseLampElement(InstrumentGraphElementsBase, _DeferredModel):
    """Light source"""
    typename: Literal['LampElement'] = Field(alias='__typename', default='LampElement', exclude=True)

class InstrumentGraphElementsBaseLaserElement(InstrumentGraphElementsBase, _DeferredModel):
    """Light source"""
    typename: Literal['LaserElement'] = Field(alias='__typename', default='LaserElement', exclude=True)

class InstrumentGraphElementsBaseLensElement(InstrumentGraphElementsBase, _DeferredModel):
    """A lens"""
    typename: Literal['LensElement'] = Field(alias='__typename', default='LensElement', exclude=True)

class InstrumentGraphElementsBaseMirrorElement(InstrumentGraphElementsBase, _DeferredModel):
    """Mirror"""
    typename: Literal['MirrorElement'] = Field(alias='__typename', default='MirrorElement', exclude=True)

class InstrumentGraphElementsBaseObjectiveElement(InstrumentGraphElementsBase, _DeferredModel):
    """Microscope objective"""
    typename: Literal['ObjectiveElement'] = Field(alias='__typename', default='ObjectiveElement', exclude=True)

class InstrumentGraphElementsBaseOtherElement(InstrumentGraphElementsBase, _DeferredModel):
    """An element no kind names"""
    typename: Literal['OtherElement'] = Field(alias='__typename', default='OtherElement', exclude=True)

class InstrumentGraphElementsBaseOtherSourceElement(InstrumentGraphElementsBase, _DeferredModel):
    """Light source"""
    typename: Literal['OtherSourceElement'] = Field(alias='__typename', default='OtherSourceElement', exclude=True)

class InstrumentGraphElementsBasePinholeElement(InstrumentGraphElementsBase, _DeferredModel):
    """Pinhole"""
    typename: Literal['PinholeElement'] = Field(alias='__typename', default='PinholeElement', exclude=True)

class InstrumentGraphElementsBasePolarizerElement(InstrumentGraphElementsBase, _DeferredModel):
    """A polarization filter, at an angle"""
    typename: Literal['PolarizerElement'] = Field(alias='__typename', default='PolarizerElement', exclude=True)

class InstrumentGraphElementsBaseSampleElement(InstrumentGraphElementsBase, _DeferredModel):
    """The sample"""
    typename: Literal['SampleElement'] = Field(alias='__typename', default='SampleElement', exclude=True)

class InstrumentGraphElementsBaseShutterElement(InstrumentGraphElementsBase, _DeferredModel):
    """A blocker: open or closed. An AOTF or EOM used purely as a gate is one of these"""
    typename: Literal['ShutterElement'] = Field(alias='__typename', default='ShutterElement', exclude=True)

class InstrumentGraphElementsBaseWaveplateElement(InstrumentGraphElementsBase, _DeferredModel):
    """A retarder: a fraction of a wave, at an angle"""
    typename: Literal['WaveplateElement'] = Field(alias='__typename', default='WaveplateElement', exclude=True)

class InstrumentGraphElementsBaseCatchAll(InstrumentGraphElementsBase, _DeferredModel):
    """Catch all class for InstrumentGraphElementsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class InstrumentGraphEdges(_DeferredModel):
    """Directed edge connecting two ports"""
    typename: Literal['LightEdge'] = Field(alias='__typename', default='LightEdge', exclude=True)
    id: ID
    source_element_id: ID = Field(alias='sourceElementId')
    source_port_id: ID = Field(alias='sourcePortId')
    target_element_id: ID = Field(alias='targetElementId')
    target_port_id: ID = Field(alias='targetPortId')
    model_config = ConfigDict(frozen=True)

class InstrumentGraphGroups(_DeferredModel):
    """Elements of which at most one is engaged at a time: a turret, a filter wheel, a slider"""
    typename: Literal['ElementGroup'] = Field(alias='__typename', default='ElementGroup', exclude=True)
    name: str
    elements: tuple[ID, ...]
    model_config = ConfigDict(frozen=True)

class InstrumentGraph(_DeferredModel):
    """Optical elements and the edges between their ports: a whole instrument, or the part of it a state engaged"""
    typename: Literal['LightpathGraph'] = Field(alias='__typename', default='LightpathGraph', exclude=True)
    elements: tuple[Annotated[InstrumentGraphElementsBaseApertureElement | InstrumentGraphElementsBaseBeamSplitterElement | InstrumentGraphElementsBaseCCDElement | InstrumentGraphElementsBaseCustomElement | InstrumentGraphElementsBaseDetectorElement | InstrumentGraphElementsBaseFilterElement | InstrumentGraphElementsBaseLampElement | InstrumentGraphElementsBaseLaserElement | InstrumentGraphElementsBaseLensElement | InstrumentGraphElementsBaseMirrorElement | InstrumentGraphElementsBaseObjectiveElement | InstrumentGraphElementsBaseOtherElement | InstrumentGraphElementsBaseOtherSourceElement | InstrumentGraphElementsBasePinholeElement | InstrumentGraphElementsBasePolarizerElement | InstrumentGraphElementsBaseSampleElement | InstrumentGraphElementsBaseShutterElement | InstrumentGraphElementsBaseWaveplateElement, Field(discriminator='typename')] | InstrumentGraphElementsBaseCatchAll, ...]
    edges: tuple[InstrumentGraphEdges, ...]
    groups: tuple[InstrumentGraphGroups, ...]
    model_config = ConfigDict(frozen=True)

class Instrument(MikroFetchable, _DeferredModel):
    """An instrument, stored once by content. OPTICAL: a microscope's light path, every element (alternatives included), the edges light can take and the groups of which one is engaged (`graph`). MR, CT, EM, RIG: a scanner's, electron microscope's or rig's components, their wiring and groups (`deviceGraph`). The content is immutable, the name is a label; a state of its modality names it by `ref` and says how it was set"""
    typename: Literal['Instrument'] = Field(alias='__typename', default='Instrument', exclude=True)
    id: ID
    ref: str
    '`sha256:` of its canonical JSON: the same hardware always gets the same ref'
    name: str | None = Field(default=None)
    'What the facility calls it (`updateInstrument`). Not part of its content'
    modality: InstrumentModality
    'OPTICAL (a light path, `graph`), or MR, CT, EM, RIG (components, `deviceGraph`)'
    created_at: datetime = Field(alias='createdAt')
    'When it was first stored'
    mr_hardware: MrHardware | None = Field(default=None, alias='mrHardware')
    '(MR) Its typed parts: scanner, magnet, gradients, coils. Null when it was stored in free-form parts, which `deviceGraph` holds'
    em_hardware: EmHardware | None = Field(default=None, alias='emHardware')
    '(EM) Its typed parts: source, lenses, apertures, energy filter, detectors, stage. Null when it was stored in free-form parts, which `deviceGraph` holds'
    graph: InstrumentGraph
    'Its light path: elements, edges and groups. Empty unless OPTICAL'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_EmHardware, _fragment_MrHardware, _fragment_Instrument))
        name = 'Instrument'
        type = 'Instrument'
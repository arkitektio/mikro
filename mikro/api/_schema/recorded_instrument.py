from kanne.scalars import Angle, Duration, ElectricalResistance, Frequency, GenericQuantity, Length, MagneticFluxDensity
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_InstrumentPart, _fragment_NominalBasis, _fragment_PartNominal, _fragment_RecordedInstrument
from .enums import Aberration, CoilType, ColumnPosition, DetectorMode, DetectorType, ElectrodeType, EmitterType, InstrumentEdgeKind, InstrumentElementKind, LightRole, MrNucleus, PartScope, PathElementSubkind, PathVia
from .nominal_basis import NominalBasis

class PartNominalTunable(_DeferredModel):
    typename: Literal['Spectrum'] = Field(alias='__typename', default='Spectrum', exclude=True)
    min: Length
    max: Length
    model_config = ConfigDict(frozen=True)

class PartNominalBands(_DeferredModel):
    typename: Literal['Spectrum'] = Field(alias='__typename', default='Spectrum', exclude=True)
    min: Length
    max: Length
    model_config = ConfigDict(frozen=True)

class PartNominalSpecs(_DeferredModel):
    typename: Literal['Setting'] = Field(alias='__typename', default='Setting', exclude=True)
    name: str
    quantity: GenericQuantity | None = Field(default=None)
    number: float | None = Field(default=None)
    text: str | None = Field(default=None)
    flag: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class PartNominal(MikroFetchable, _DeferredModel):
    """What a piece is sold as; only the fields its kind has are ever filled"""
    typename: Literal['Nominal'] = Field(alias='__typename', default='Nominal', exclude=True)
    wavelength: Length | None = Field(default=None)
    "A source's line, e.g. '488 nm'"
    bandwidth: Length | None = Field(default=None)
    'How broad a source is: the full width at half maximum'
    pulse_width: Duration | None = Field(default=None, alias='pulseWidth')
    "How long a pulse is, of a laser that knows only one length, e.g. '650 ps'"
    repetition_rate: Frequency | None = Field(default=None, alias='repetitionRate')
    "How often a laser pulses that knows only one rate, e.g. '80 MHz'"
    tunable: PartNominalTunable | None = Field(default=None)
    'The range a source can be tuned over'
    lamp_type: str | None = Field(default=None, alias='lampType')
    "e.g. 'halogen', 'led'"
    focal_length: Length | None = Field(default=None, alias='focalLength')
    "A lens' focal length"
    numerical_aperture: float | None = Field(default=None, alias='numericalAperture')
    'Numerical aperture'
    magnification: float | None = Field(default=None)
    "An objective's engraved magnification, or a camera adapter's"
    design_tube_length: Length | None = Field(default=None, alias='designTubeLength')
    "The tube lens an objective's magnification is engraved for, e.g. '200 mm'"
    immersion: str | None = Field(default=None)
    'The medium an objective is made for'
    working_distance: Length | None = Field(default=None, alias='workingDistance')
    'Working distance'
    bands: tuple[PartNominalBands, ...] | None = Field(default=None)
    'What a filter lets through'
    reflects: float | None = Field(default=None)
    'The fraction a splitter reflects, 0-1'
    pixel_size: Length | None = Field(default=None, alias='pixelSize')
    "A camera's or detector's physical pixel, unbinned"
    width: int | None = Field(default=None)
    'Pixels across'
    height: int | None = Field(default=None)
    'Pixels down'
    retardance: float | None = Field(default=None)
    "Retardance in waves: a waveplate's, or a phase ring's"
    vortex_charge: int | None = Field(default=None, alias='vortexCharge')
    'Turns of phase a vortex plate adds around the axis: 1 makes a doughnut beam'
    line_spacing: Length | None = Field(default=None, alias='lineSpacing')
    'From one line of a grating to the next'
    free_spectral_range: Frequency | None = Field(default=None, alias='freeSpectralRange')
    "After how much an etalon's spectrum repeats"
    elements: int | None = Field(default=None)
    'How many detectors are read as this one: 32 for an Airyscan'
    modes: tuple[DetectorMode, ...] | None = Field(default=None)
    'The modes a detector or camera can work in. One: it can only ever work in that'
    detector_type: DetectorType | None = Field(default=None, alias='detectorType')
    'How a detector or camera turns what hits it into a signal'
    rows: int | None = Field(default=None)
    "How many rows of pixels a CT scanner's detector has"
    material: str | None = Field(default=None)
    "What an electron source's tip, an X-ray tube's anode or a filter's sheet is of, e.g. 'W'"
    thickness: Length | None = Field(default=None)
    "How thick a filter's sheet is"
    diameter: Length | None = Field(default=None)
    "The diameter of an aperture's hole"
    column: ColumnPosition | None = Field(default=None)
    'Where in an electron column it acts, or for an aperture: which lens it belongs to'
    emitter: EmitterType | None = Field(default=None)
    'How an electron source frees its electrons'
    energy_spread: GenericQuantity | None = Field(default=None, alias='energySpread')
    "The width of the beam's energies, e.g. '0.7 eV'"
    spherical_aberration: Length | None = Field(default=None, alias='sphericalAberration')
    "An electron lens's Cs, e.g. '2.7 mm'"
    chromatic_aberration: Length | None = Field(default=None, alias='chromaticAberration')
    "An electron lens's Cc"
    corrects: tuple[Aberration, ...] | None = Field(default=None)
    'What a corrector takes away'
    in_column: bool | None = Field(default=None, alias='inColumn')
    'Whether an energy filter is in the column, and not behind it'
    species: str | None = Field(default=None)
    "The ions a column sends, e.g. 'Ga'"
    field_strength: MagneticFluxDensity | None = Field(default=None, alias='fieldStrength')
    "A magnet's field, e.g. '3 T'"
    bore: Length | None = Field(default=None)
    "How wide a magnet's or a gantry's opening is"
    max_amplitude: GenericQuantity | None = Field(default=None, alias='maxAmplitude')
    "The strongest gradient per axis, e.g. '45 mT/m'"
    max_slew_rate: GenericQuantity | None = Field(default=None, alias='maxSlewRate')
    "How fast a gradient rises, e.g. '200 T/m/s'"
    coil_type: CoilType | None = Field(default=None, alias='coilType')
    'How a coil is built'
    transmits: bool | None = Field(default=None)
    'Whether a coil sends pulses. Null: not stated'
    receives: bool | None = Field(default=None)
    'Whether a coil hears echoes. Null: not stated'
    channels: int | None = Field(default=None)
    'How many channels a coil receives with'
    nuclei: tuple[MrNucleus, ...] | None = Field(default=None)
    'The nuclei a coil is tuned to'
    electrode_type: ElectrodeType | None = Field(default=None, alias='electrodeType')
    'What sort of electrode it is'
    resistance: ElectricalResistance | None = Field(default=None)
    "An electrode's resistance in the bath, before it was sealed, e.g. '5 Mohm'"
    contacts: int | None = Field(default=None)
    'How many contacts an electrode has'
    filling: str | None = Field(default=None)
    'What a pipette is filled with, as the lab names it'
    bits: int | None = Field(default=None)
    'How finely a digitizer reads, e.g. 16'
    max_tilt: Angle | None = Field(default=None, alias='maxTilt')
    "How far a stage tilts, e.g. '70 deg'"
    cryo: bool | None = Field(default=None)
    'Whether a stage is cooled for frozen specimens. Null: not stated'
    specs: tuple[PartNominalSpecs, ...] | None = Field(default=None)
    "What a CUSTOM part is sold as, under the maker's own names"
    basis: tuple[NominalBasis, ...] | None = Field(default=None)
    'How some of these are known. Those it does not name, the part or its maker says'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_PartNominal))
        name = 'PartNominal'
        type = 'Nominal'

class InstrumentPartIdentifiers(_DeferredModel):
    typename: Literal['PartIdentifier'] = Field(alias='__typename', default='PartIdentifier', exclude=True)
    app: str
    'The app whose name it is'
    value: str
    'The serial number, article number or design name'
    scope: PartScope
    'How much `value` names'
    model_config = ConfigDict(frozen=True)

class InstrumentPartPosePosition(_DeferredModel):
    """3D vector or point in space"""
    typename: Literal['Vec3'] = Field(alias='__typename', default='Vec3', exclude=True)
    x: float | None = Field(default=None)
    y: float | None = Field(default=None)
    z: float | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class InstrumentPartPose(_DeferredModel):
    """A frame placed in its parent's: position in mm, then XYZ Euler angles in degrees. An element's frame has its origin at its first surface's vertex (its centre without one) and light leaving along +z"""
    typename: Literal['Pose3D'] = Field(alias='__typename', default='Pose3D', exclude=True)
    position: InstrumentPartPosePosition | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class InstrumentPartSlots(_DeferredModel):
    """One slot of a turret, wheel or slider"""
    typename: Literal['InstrumentSlot'] = Field(alias='__typename', default='InstrumentSlot', exclude=True)
    name: str
    'What the machine calls it'
    holds: ID | None = Field(default=None)
    'The id of the part in it; null for an empty slot'
    model_config = ConfigDict(frozen=True)

class InstrumentPart(MikroFetchable, _DeferredModel):
    """One part of an instrument: which one it is, and what it is. How it was set is in the `recording`"""
    typename: Literal['InstrumentElement'] = Field(alias='__typename', default='InstrumentElement', exclude=True)
    id: ID
    'Its id in the instrument'
    kind: InstrumentElementKind
    'What it is'
    label: str | None = Field(default=None)
    'Its display name'
    subkind: PathElementSubkind | None = Field(default=None)
    '(MODULATOR) What sort of it; null when not stated'
    custom_kind: str | None = Field(default=None, alias='customKind')
    '(CUSTOM) What it is'
    description: str | None = Field(default=None)
    '(CUSTOM) What it does'
    behaviour: str | None = Field(default=None)
    "The vendor's own kind"
    manufacturer: str | None = Field(default=None)
    'Its maker'
    model: str | None = Field(default=None)
    "The maker's model name"
    serial_number: str | None = Field(default=None, alias='serialNumber')
    'Its serial number'
    identifiers: tuple[InstrumentPartIdentifiers, ...]
    'Which part it is'
    pose: InstrumentPartPose | None = Field(default=None)
    'Where it sat'
    holds: tuple[ID, ...]
    '(STAGE, BATH, GANTRY, CUSTOM) The ids of what is on or in it'
    slots: tuple[InstrumentPartSlots, ...] | None = Field(default=None)
    '(CHANGER) Every slot that was used'
    nominal: PartNominal | None = Field(default=None)
    'What it is sold as: from its part, else as the file said'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_PartNominal, _fragment_InstrumentPart))
        name = 'InstrumentPart'
        type = 'InstrumentElement'

class RecordedInstrumentEdges(_DeferredModel):
    """What goes from one part of an instrument to another"""
    typename: Literal['InstrumentEdge'] = Field(alias='__typename', default='InstrumentEdge', exclude=True)
    source: ID
    'Where it comes from'
    target: ID
    'Where it goes'
    kind: InstrumentEdgeKind
    'What goes along it'
    roles: tuple[LightRole, ...]
    '(LIGHT) What this light is for'
    photons: int | None = Field(default=None)
    '(LIGHT) How many photons the sample absorbs at once: 2 for two-photon'
    via: PathVia | None = Field(default=None)
    '(LIGHT) How it left the source'
    distance: Length | None = Field(default=None)
    '(LIGHT) How far'
    focused: bool
    '(LIGHT) As far as focusing put it'
    medium: str | None = Field(default=None)
    '(LIGHT) What it went through'
    source_port: str | None = Field(default=None, alias='sourcePort')
    '(WIRE) The output it leaves'
    target_port: str | None = Field(default=None, alias='targetPort')
    '(WIRE) The input it enters'
    model_config = ConfigDict(frozen=True)

class RecordedInstrument(MikroFetchable, _DeferredModel):
    """An instrument, stored once by content. One that datasets are `recordedWith` is its `elements` and the `edges` between them, whatever sort of machine it is. One that a state names by `ref` is older. OPTICAL: a microscope's light path, every element (alternatives included), the edges light can take and the groups of which one is engaged (`graph`). MR, CT, EM, RIG: a scanner's, electron microscope's or rig's components, their wiring and groups (`deviceGraph`). The content is immutable, the name is a label; a state of its modality names it by `ref` and says how it was set"""
    typename: Literal['Instrument'] = Field(alias='__typename', default='Instrument', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    'What the facility calls it (`updateInstrument`). Not part of its content'
    elements: tuple[InstrumentPart, ...]
    'Its parts: what a `recording` sets and reads. Empty for one that states name'
    edges: tuple[RecordedInstrumentEdges, ...]
    'What goes between its parts: light, electrons, X-rays, radio waves, fields and wires. Empty for one that states name'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_PartNominal, _fragment_InstrumentPart, _fragment_RecordedInstrument))
        name = 'RecordedInstrument'
        type = 'Instrument'
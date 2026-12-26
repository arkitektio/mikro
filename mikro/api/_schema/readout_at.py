from datetime import datetime
from kanne.scalars import Angle, Duration, ElectricPotential, Frequency, GenericQuantity, Length, Power, Temperature
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_ElementConfig, _fragment_Imaging, _fragment_LightPath, _fragment_Nominal, _fragment_NominalBasis, _fragment_PathPiece, _fragment_ReadoutAt, _fragment_SettingAt
from .enums import ClaimKind, DerivedSource, DetectorMode, HeldRelation, HoldRole, InstrumentElementKind, KnownBy, LightRole, PartScope, PathElementKind, PathElementSubkind, PathVia, StatedBasis, StatedKind, StatedTrust
from .nominal_basis import NominalBasis

class ElementConfigBand(_DeferredModel):
    """Spectral window"""
    typename: Literal['Spectrum'] = Field(alias='__typename', default='Spectrum', exclude=True)
    min: Length
    max: Length
    model_config = ConfigDict(frozen=True)

class ElementConfigGate(_DeferredModel):
    """When a detector counted, within each laser period"""
    typename: Literal['DetectorGate'] = Field(alias='__typename', default='DetectorGate', exclude=True)
    delay: Duration | None = Field(default=None)
    'When it opens'
    width: Duration | None = Field(default=None)
    'How long it stays open'
    model_config = ConfigDict(frozen=True)

class ElementConfigPosition(_DeferredModel):
    """Where the stage was, per axis, as physical lengths"""
    typename: Literal['StageState'] = Field(alias='__typename', default='StageState', exclude=True)
    x: Length | None = Field(default=None)
    y: Length | None = Field(default=None)
    z: Length | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class ElementConfigSettings(_DeferredModel):
    typename: Literal['Setting'] = Field(alias='__typename', default='Setting', exclude=True)
    name: str
    quantity: GenericQuantity | None = Field(default=None)
    number: float | None = Field(default=None)
    text: str | None = Field(default=None)
    flag: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class ElementConfig(MikroFetchable, _DeferredModel):
    """How an element was set; only the fields its kind has are ever filled"""
    typename: Literal['ElementConfig'] = Field(alias='__typename', default='ElementConfig', exclude=True)
    wavelength: Length | None = Field(default=None)
    'The wavelength emitted'
    power: Power | None = Field(default=None)
    "Output power, e.g. '20 mW'"
    intensity: float | None = Field(default=None)
    'Relative intensity, 0-1'
    repetition_rate: Frequency | None = Field(default=None, alias='repetitionRate')
    'Pulse repetition rate'
    pulse_width: Duration | None = Field(default=None, alias='pulseWidth')
    "How long each pulse is, e.g. '100 ps'"
    pulse_delay: Duration | None = Field(default=None, alias='pulseDelay')
    "When it fires, on the clock a detector's gate counts from"
    band: ElementConfigBand | None = Field(default=None)
    'What a tunable filter let through'
    transmission: float | None = Field(default=None)
    'Fraction let through, 0-1'
    mode: DetectorMode | None = Field(default=None)
    'The mode a detector worked in, of those it has'
    exposure: Duration | None = Field(default=None)
    'Exposure'
    gain: float | None = Field(default=None)
    'Gain'
    offset: float | None = Field(default=None)
    'Offset'
    voltage: ElectricPotential | None = Field(default=None)
    'Detector voltage'
    binning: int | None = Field(default=None)
    'Binning'
    gate: ElementConfigGate | None = Field(default=None)
    'When it counted, within each laser period'
    dead_time: Duration | None = Field(default=None, alias='deadTime')
    'How long it is blind after a photon'
    time_resolution: Duration | None = Field(default=None, alias='timeResolution')
    "How finely a photon's arrival was timed (FLIM)"
    zoom: float | None = Field(default=None)
    'Scan zoom'
    dwell_time: Duration | None = Field(default=None, alias='dwellTime')
    'Pixel dwell time'
    averaging: int | None = Field(default=None)
    'Averages per line or frame'
    bidirectional: bool | None = Field(default=None)
    'Scanned both ways'
    focus: Length | None = Field(default=None)
    'The focus drive, when the objective moves. When the stage does, its `position.z`'
    correction_collar: Length | None = Field(default=None, alias='correctionCollar')
    'Correction collar, as the coverslip thickness'
    iris: Length | None = Field(default=None)
    'Objective iris diameter'
    diameter: Length | None = Field(default=None)
    'Pinhole or aperture diameter'
    inner_diameter: Length | None = Field(default=None, alias='innerDiameter')
    'Up to where a ring stop blocks the light: dark field, phase contrast'
    angle: Angle | None = Field(default=None)
    "Rotation of a polarizer or waveplate, or of a modulator's stripes"
    period: Length | None = Field(default=None)
    'From one stripe of a modulator to the next, at the sample'
    phase: Angle | None = Field(default=None)
    "How far a modulator's stripes are shifted; 360 deg is one period"
    frequency: Frequency | None = Field(default=None)
    'How fast a modulator switches the beam'
    position: ElementConfigPosition | None = Field(default=None)
    'Where the stage was, as it reads'
    temperature: Temperature | None = Field(default=None)
    "Around the sample, e.g. '37 degC'"
    humidity: float | None = Field(default=None)
    'Relative humidity, 0-1'
    co2: float | None = Field(default=None)
    'CO2 fraction, 0-1'
    settings: tuple[ElementConfigSettings, ...] | None = Field(default=None)
    'Named settings of a CUSTOM element'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ElementConfig
        name = 'ElementConfig'
        type = 'ElementConfig'

class ImagingMagnification(_DeferredModel):
    """One answer, and where it came from"""
    typename: Literal['DerivedNumber'] = Field(alias='__typename', default='DerivedNumber', exclude=True)
    value: float
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated, or only assumed, and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class ImagingPixelAtSample(_DeferredModel):
    """One answer, and where it came from"""
    typename: Literal['DerivedLength'] = Field(alias='__typename', default='DerivedLength', exclude=True)
    value: Length
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated, or only assumed, and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class ImagingNumericalAperture(_DeferredModel):
    typename: Literal['DerivedNumber'] = Field(alias='__typename', default='DerivedNumber', exclude=True)
    value: float
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated, or only assumed, and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class ImagingResolution(_DeferredModel):
    typename: Literal['DerivedLength'] = Field(alias='__typename', default='DerivedLength', exclude=True)
    value: Length
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated, or only assumed, and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class ImagingScanMagnification(_DeferredModel):
    typename: Literal['DerivedNumber'] = Field(alias='__typename', default='DerivedNumber', exclude=True)
    value: float
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated, or only assumed, and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class Imaging(MikroFetchable, _DeferredModel):
    """What one detector saw, calculated on reading. Every answer there is, the one to trust first; none when nothing says"""
    typename: Literal['Imaging'] = Field(alias='__typename', default='Imaging', exclude=True)
    detector: ID
    "The detector's element id"
    magnification: tuple[ImagingMagnification, ...]
    'From the sample to a camera, adapters and extra zoom included'
    pixel_at_sample: tuple[ImagingPixelAtSample, ...] = Field(alias='pixelAtSample')
    'One pixel, at the sample'
    numerical_aperture: tuple[ImagingNumericalAperture, ...] = Field(alias='numericalAperture')
    "The objective's, or that of the lens used as one"
    resolution: tuple[ImagingResolution, ...]
    'The Rayleigh limit at the middle of the detected band'
    scan_magnification: tuple[ImagingScanMagnification, ...] = Field(alias='scanMagnification')
    "From the intermediate image to a confocal's pinhole"
    contradicts: bool
    'Whether two answers are more than 5 % apart: something stated is wrong or missing'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_Imaging
        name = 'Imaging'
        type = 'Imaging'

class SettingAtLookup(_DeferredModel):
    """A position in an array dataset"""
    typename: Literal['LookupPosition'] = Field(alias='__typename', default='LookupPosition', exclude=True)
    dataset: ID
    "The array dataset's id"
    axes: tuple[str, ...]
    'Its axes'
    indices: tuple[int, ...]
    'The position along each of them'
    model_config = ConfigDict(frozen=True)

class SettingAt(MikroFetchable, _DeferredModel):
    """What something was at one position. One of its values is filled, unless it `needs` another axis, is held in a `lookup`, or nobody knows"""
    typename: Literal['SettingAt'] = Field(alias='__typename', default='SettingAt', exclude=True)
    name: str
    'The setting, e.g. `power`'
    quantity: GenericQuantity | None = Field(default=None)
    'With its unit'
    number: float | None = Field(default=None)
    'A number without a unit'
    text: str | None = Field(default=None)
    'A name'
    flag: bool | None = Field(default=None)
    'Yes or no'
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known: a SUM no better than the least sure of its parts. Null when nobody said, or its parts are SET and MEASURED'
    reason: str | None = Field(default=None)
    'Why it is known like that'
    needs: tuple[str, ...]
    'The axes the position left out and it changes along'
    lookup: SettingAtLookup | None = Field(default=None)
    'Where to read it, when an array dataset holds it'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_SettingAt
        name = 'SettingAt'
        type = 'SettingAt'

class NominalTunable(_DeferredModel):
    typename: Literal['Spectrum'] = Field(alias='__typename', default='Spectrum', exclude=True)
    min: Length
    max: Length
    model_config = ConfigDict(frozen=True)

class NominalBands(_DeferredModel):
    typename: Literal['Spectrum'] = Field(alias='__typename', default='Spectrum', exclude=True)
    min: Length
    max: Length
    model_config = ConfigDict(frozen=True)

class Nominal(MikroFetchable, _DeferredModel):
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
    tunable: NominalTunable | None = Field(default=None)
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
    bands: tuple[NominalBands, ...] | None = Field(default=None)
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
    basis: tuple[NominalBasis, ...] | None = Field(default=None)
    'How some of these are known. Those it does not name, the part or its maker says'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_Nominal))
        name = 'Nominal'
        type = 'Nominal'

class PathPieceIdentifiers(_DeferredModel):
    """Names a part: `app` is held to `value` being unique within `scope`"""
    typename: Literal['PartIdentifier'] = Field(alias='__typename', default='PartIdentifier', exclude=True)
    app: str
    'The app whose name it is'
    scope: PartScope
    'How much `value` names'
    value: str
    'The serial number, article number or design name'
    model_config = ConfigDict(frozen=True)

class PathPiece(MikroFetchable, _DeferredModel):
    """One thing the light met"""
    typename: Literal['LightPathElement'] = Field(alias='__typename', default='LightPathElement', exclude=True)
    id: ID
    'Unique within the path'
    kind: PathElementKind
    'How it acts on the light'
    subkind: PathElementSubkind | None = Field(default=None)
    '(MODULATOR) What sort of it; null when not stated'
    label: str | None = Field(default=None)
    'Its display name'
    behaviour: str | None = Field(default=None)
    "The vendor's own kind"
    custom_kind: str | None = Field(default=None, alias='customKind')
    '(CUSTOM) What it is'
    identifiers: tuple[PathPieceIdentifiers, ...]
    'Which part it is, by `app`, `scope` and `key`'
    nominal: Nominal | None = Field(default=None)
    'What it is sold as: from its part, else as the file said'
    config: ElementConfig | None = Field(default=None)
    'How it was set'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_ElementConfig, _fragment_Nominal, _fragment_PathPiece))
        name = 'PathPiece'
        type = 'LightPathElement'

class LightPathIdentifiers(_DeferredModel):
    typename: Literal['PartIdentifier'] = Field(alias='__typename', default='PartIdentifier', exclude=True)
    app: str
    'The app whose name it is'
    scope: PartScope
    'How much `value` names'
    value: str
    'The serial number, article number or design name'
    model_config = ConfigDict(frozen=True)

class LightPathElementsSlots(_DeferredModel):
    """One slot of a turret, wheel or slider"""
    typename: Literal['ChangerSlot'] = Field(alias='__typename', default='ChangerSlot', exclude=True)
    name: str
    'What the machine calls it'
    holds: PathPiece | None = Field(default=None)
    'What is in it; null for an empty slot'
    model_config = ConfigDict(frozen=True)

class LightPathElements(PathPiece, _DeferredModel):
    typename: Literal['LightPathElement'] = Field(alias='__typename', default='LightPathElement', exclude=True)
    slot: str | None = Field(default=None)
    '(CHANGER) The slot it was at'
    slots: tuple[LightPathElementsSlots, ...] | None = Field(default=None)
    '(CHANGER) Every slot the dataset used, in `Recording.lightPath`. Null at a position: `slot` and `active` say which'
    empty: bool
    '(CHANGER) The slot was empty'
    active: PathPiece | None = Field(default=None)
    '(CHANGER) What that slot had in the beam'
    holds: PathPiece | None = Field(default=None)
    '(STAGE) The sample on it'
    model_config = ConfigDict(frozen=True)

class LightPathEdges(_DeferredModel):
    """Light going from one element of the path to the next"""
    typename: Literal['LightPathEdge'] = Field(alias='__typename', default='LightPathEdge', exclude=True)
    source: ID
    'Where it came from'
    target: ID
    'Where it went'
    roles: tuple[LightRole, ...]
    'What this light is for'
    photons: int | None = Field(default=None)
    'How many photons the sample absorbs at once: 2 for two-photon'
    via: PathVia | None = Field(default=None)
    'How it left the source'
    distance: Length | None = Field(default=None)
    'How far'
    focused: bool
    'As far as focusing put it'
    medium: str | None = Field(default=None)
    'What it went through'
    field: Length | None = Field(default=None)
    'How wide it lights the sample'
    thickness: Length | None = Field(default=None)
    'How thick a sheet it lights the sample with'
    incidence: Angle | None = Field(default=None)
    'At what angle to the optical axis it arrived, in `medium`'
    model_config = ConfigDict(frozen=True)

class LightPathStated(_DeferredModel):
    """A value the machine stated and the path can be calculated to"""
    typename: Literal['StatedValue'] = Field(alias='__typename', default='StatedValue', exclude=True)
    kind: StatedKind
    'What is stated, and which fields are read: PIXEL_SIZE detector/x/y; PINHOLE_AIRY pinhole/airy/wavelength'
    trust: StatedTrust
    'Whether it wins over the calculated value'
    basis: StatedBasis | None = Field(default=None)
    'How the machine came by it; null when unknown'
    detector: ID | None = Field(default=None)
    'The detector whose pixel it is'
    x: Length | None = Field(default=None)
    'The pixel along x, at the sample'
    y: Length | None = Field(default=None)
    'The pixel along y; null when square'
    pinhole: ID | None = Field(default=None)
    'The pinhole'
    airy: float | None = Field(default=None)
    'Its diameter in Airy units'
    wavelength: Length | None = Field(default=None)
    'The wavelength those Airy units are for'
    model_config = ConfigDict(frozen=True)

class LightPath(MikroFetchable, _DeferredModel):
    """What the light of an image went through, and how each piece was set"""
    typename: Literal['LightPath'] = Field(alias='__typename', default='LightPath', exclude=True)
    identifiers: tuple[LightPathIdentifiers, ...]
    'Which microscope: its serial, its design'
    elements: tuple[LightPathElements, ...]
    'What the light met'
    edges: tuple[LightPathEdges, ...]
    'Which way it went'
    stated: tuple[LightPathStated, ...]
    'What the machine said it comes to'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_ElementConfig, _fragment_Nominal, _fragment_PathPiece, _fragment_LightPath))
        name = 'LightPath'
        type = 'LightPath'

class ReadoutAtHeld(_DeferredModel):
    """How one block held a part, seen from a read"""
    typename: Literal['HeldAt'] = Field(alias='__typename', default='HeldAt', exclude=True)
    block: int
    "The place of the block that held it in the recording's `blocks`"
    part: ID
    "The part's id in `recordedWith`"
    kind: InstrumentElementKind
    'What kind of part it is'
    relation: HeldRelation
    'How it stands to the read'
    role: HoldRole | None = Field(default=None)
    'What it was for'
    until_read: Duration | None = Field(default=None, alias='untilRead')
    "From when it began to when the read did, the first time. For pulses and echoes from middle to middle, and of the reads an image was calculated from, to the one of the middle of the frequencies: of an EXCITATION that is TE, and an INVERSION's less that is TI. Negative: it began after the read. Null: nobody said"
    duration: SettingAt | None = Field(default=None)
    'For how long. Null: as long as what is in the block'
    settings: tuple[SettingAt, ...]
    'How it was set, less what a block closer to the read holds differently. Empty: only that it was used'
    model_config = ConfigDict(frozen=True)

class ReadoutAtStated(_DeferredModel):
    """What the machine said its settings came to, for a read"""
    typename: Literal['StatedAt'] = Field(alias='__typename', default='StatedAt', exclude=True)
    kind: ClaimKind
    'What it claims'
    name: str | None = Field(default=None)
    'What the maker calls it, when it is an OTHER'
    of: str | None = Field(default=None)
    'What it is of, where the machine states several'
    part: ID | None = Field(default=None)
    'The id in `recordedWith` of the part it is about, if it is about one'
    block: int | None = Field(default=None)
    "The place in the recording's `blocks` of the hold or read it is of. Null: of the whole recording"
    relation: HeldRelation
    'How what it is of stands to the read'
    value: SettingAt
    'What it says it was, here'
    model_config = ConfigDict(frozen=True)

class ReadoutAt(MikroFetchable, _DeferredModel):
    """One read that made a position, and what was so meanwhile"""
    typename: Literal['ReadoutAt'] = Field(alias='__typename', default='ReadoutAt', exclude=True)
    block: int
    "The read's place in the recording's `blocks`"
    part: ID | None = Field(default=None)
    'The id in `recordedWith` of what made the data. Null: nobody said'
    start: datetime | None = Field(default=None)
    'When it began; the first time, if a loop the data does not show repeated it. Null when nobody said, or the position leaves out an axis it needs'
    end: datetime | None = Field(default=None)
    'When it was over, the last time. Null when nobody said'
    after: Duration | None = Field(default=None)
    "How long after the recording's start it began, whether or not anyone said when that was"
    duration: SettingAt | None = Field(default=None)
    'How long one readout took'
    needs: tuple[str, ...]
    'The axes the position left out along which this read made only some positions'
    unsaid: tuple[str, ...]
    'The axes nobody said how it went through'
    calculated: tuple[str, ...]
    'The axes whose values were calculated from this read together with others, by a RECONSTRUCTION around it. Along them no value is of this read alone'
    held: tuple[ReadoutAtHeld, ...]
    'What was held, the closest to the read first'
    stated: tuple[ReadoutAtStated, ...]
    'What the machine said that came to, the closest to the read first and what it said of the whole recording last, less what is stated differently closer to the read'
    light_path: LightPath | None = Field(default=None, alias='lightPath')
    'What the light met on its way to this read, each element as it was set: worked out from what was held around it and together with it. Null when no light path recorded it, or nothing was used'
    imaging: tuple[Imaging, ...]
    'What the detector saw -- magnification, pixel at the sample, resolution -- calculated from `lightPath`'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_ElementConfig, _fragment_Nominal, _fragment_PathPiece, _fragment_Imaging, _fragment_LightPath, _fragment_SettingAt, _fragment_ReadoutAt))
        name = 'ReadoutAt'
        type = 'ReadoutAt'
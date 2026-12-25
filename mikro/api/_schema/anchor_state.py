from datetime import datetime
from kanne.scalars import Angle, Capacitance, Duration, ElectricCharge, ElectricCurrent, ElectricPotential, ElectricalResistance, Frequency, GenericQuantity, Length, MagneticFluxDensity, Power, Temperature
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_AnchorState, _fragment_CtState, _fragment_DeviceState, _fragment_ElementConfig, _fragment_ElementState, _fragment_EmState, _fragment_Imaging, _fragment_LightPath, _fragment_MicroscopeState, _fragment_MrPulseTrain, _fragment_MrState, _fragment_Nominal, _fragment_NominalBasis, _fragment_PathPiece, _fragment_RigState
from .enums import ClampMode, CtAcquisitionKind, ElementKind, EmMode, EmRemovalMethod, EmSignal, MrAcquisitionKind, MrNucleus, MrPreparation, MrScanningSequence, MrSpoiling, MrSteadyState, MrStepKind, MrTrajectory, ValueQuantity
from .imaging import Imaging
from .light_path import LightPath

class DeviceStateSettings(_DeferredModel):
    """One named device setting, exactly one value slot filled"""
    typename: Literal['Setting'] = Field(alias='__typename', default='Setting', exclude=True)
    name: str
    quantity: GenericQuantity | None = Field(default=None)
    number: float | None = Field(default=None)
    text: str | None = Field(default=None)
    flag: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class DeviceState(MikroFetchable, _DeferredModel):
    """One hardware device's recorded state"""
    typename: Literal['DeviceState'] = Field(alias='__typename', default='DeviceState', exclude=True)
    label: str
    "The device's identity in the setup, e.g. 'filter-wheel-1'"
    kind: str | None = Field(default=None)
    "A free-form device kind, e.g. 'laser', 'amplifier', 'coil'"
    settings: tuple[DeviceStateSettings, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_DeviceState
        name = 'DeviceState'
        type = 'DeviceState'

class ElementStateSettings(_DeferredModel):
    typename: Literal['Setting'] = Field(alias='__typename', default='Setting', exclude=True)
    name: str
    quantity: GenericQuantity | None = Field(default=None)
    number: float | None = Field(default=None)
    text: str | None = Field(default=None)
    flag: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class ElementState(MikroFetchable, _DeferredModel):
    """How one element of the instrument was set; only the slots its kind reads are ever filled"""
    typename: Literal['ElementState'] = Field(alias='__typename', default='ElementState', exclude=True)
    element: ID
    kind: ElementKind | None = Field(default=None)
    engaged: bool | None = Field(default=None)
    settings: tuple[ElementStateSettings, ...]
    on: bool | None = Field(default=None)
    power: Power | None = Field(default=None)
    wavelength: Length | None = Field(default=None)
    repetition_rate: Frequency | None = Field(default=None, alias='repetitionRate')
    intensity: float | None = Field(default=None)
    open: bool | None = Field(default=None)
    transmission: float | None = Field(default=None)
    exposure: Duration | None = Field(default=None)
    gain: float | None = Field(default=None)
    offset: float | None = Field(default=None)
    voltage: ElectricPotential | None = Field(default=None)
    binning: int | None = Field(default=None)
    correction_collar: Length | None = Field(default=None, alias='correctionCollar')
    iris: Length | None = Field(default=None)
    focal_length: Length | None = Field(default=None, alias='focalLength')
    transmittance: float | None = Field(default=None)
    tilt_x: Angle | None = Field(default=None, alias='tiltX')
    tilt_y: Angle | None = Field(default=None, alias='tiltY')
    r_fraction: float | None = Field(default=None, alias='rFraction')
    diameter: Length | None = Field(default=None)
    angle: Angle | None = Field(default=None)
    retardance: float | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ElementState
        name = 'ElementState'
        type = 'ElementState'

class MrPulseTrainStepsBase(_DeferredModel):
    """One step of a pulse train: something done to the spins"""
    kind: MrStepKind
    'What it does'
    at: Duration | None = Field(default=None)
    "When its centre was, from the centre of the first excitation. A readout's is its echo"
    duration: Duration | None = Field(default=None)
    'How long it took'
    component: str | None = Field(default=None)
    'The part of the instrument that did it, by id'
    inferred: bool
    'True when no header states it and it follows from what one does'
    model_config = ConfigDict(frozen=True)

class MrPulseTrainStepsBaseMrDiffuseStep(MrPulseTrainStepsBase, _DeferredModel):
    """The diffusion gradients' timing. How strong and which way is the state's `diffusion`, per volume"""
    typename: Literal['MrDiffuseStep'] = Field(alias='__typename', default='MrDiffuseStep', exclude=True)
    gradient_duration: Duration | None = Field(default=None, alias='gradientDuration')
    gradient_separation: Duration | None = Field(default=None, alias='gradientSeparation')

class MrPulseTrainStepsBaseMrExciteStep(MrPulseTrainStepsBase, _DeferredModel):
    """Tips the magnetization: the start of the signal"""
    typename: Literal['MrExciteStep'] = Field(alias='__typename', default='MrExciteStep', exclude=True)
    flip_angle: Angle | None = Field(default=None, alias='flipAngle')
    variable_flip_angle: bool | None = Field(default=None, alias='variableFlipAngle')
    thickness: Length | None = Field(default=None)

class MrPulseTrainStepsBaseMrPrepareStep(MrPulseTrainStepsBase, _DeferredModel):
    """Prepares the magnetization before the excitation"""
    typename: Literal['MrPrepareStep'] = Field(alias='__typename', default='MrPrepareStep', exclude=True)
    preparation: MrPreparation
    flip_angle: Angle | None = Field(default=None, alias='flipAngle')

class MrPulseTrainStepsBaseMrReadStep(MrPulseTrainStepsBase, _DeferredModel):
    """Reads the signal: one echo"""
    typename: Literal['MrReadStep'] = Field(alias='__typename', default='MrReadStep', exclude=True)
    trajectory: MrTrajectory | None = Field(default=None)
    pixel_bandwidth: Frequency | None = Field(default=None, alias='pixelBandwidth')
    echo_train_length: int | None = Field(default=None, alias='echoTrainLength')
    partial_fourier: bool | None = Field(default=None, alias='partialFourier')
    partial_fourier_fraction: float | None = Field(default=None, alias='partialFourierFraction')

class MrPulseTrainStepsBaseMrRefocusStep(MrPulseTrainStepsBase, _DeferredModel):
    """Turns the spins back into phase: what makes a spin echo"""
    typename: Literal['MrRefocusStep'] = Field(alias='__typename', default='MrRefocusStep', exclude=True)
    flip_angle: Angle | None = Field(default=None, alias='flipAngle')

class MrPulseTrainStepsBaseMrSpoilStep(MrPulseTrainStepsBase, _DeferredModel):
    """Destroys what transverse magnetization is left"""
    typename: Literal['MrSpoilStep'] = Field(alias='__typename', default='MrSpoilStep', exclude=True)
    spoiling: MrSpoiling | None = Field(default=None)

class MrPulseTrainStepsBaseCatchAll(MrPulseTrainStepsBase, _DeferredModel):
    """Catch all class for MrPulseTrainStepsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class MrPulseTrain(MikroFetchable, _DeferredModel):
    """What was done to the spins, in order: one repetition, repeated every `repetitionTime`"""
    typename: Literal['MrPulseTrain'] = Field(alias='__typename', default='MrPulseTrain', exclude=True)
    averages: float | None = Field(default=None)
    steady_state: MrSteadyState | None = Field(default=None, alias='steadyState')
    without: tuple[MrPreparation, ...]
    steps: tuple[Annotated[MrPulseTrainStepsBaseMrDiffuseStep | MrPulseTrainStepsBaseMrExciteStep | MrPulseTrainStepsBaseMrPrepareStep | MrPulseTrainStepsBaseMrReadStep | MrPulseTrainStepsBaseMrRefocusStep | MrPulseTrainStepsBaseMrSpoilStep, Field(discriminator='typename')] | MrPulseTrainStepsBaseCatchAll, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_MrPulseTrain
        name = 'MrPulseTrain'
        type = 'MrPulseTrain'

class RigState(MikroFetchable, _DeferredModel):
    """The recorded electrophysiology rig state: the hardware truth at the moment of acquisition"""
    typename: Literal['RigStateGraph'] = Field(alias='__typename', default='RigStateGraph', exclude=True)
    mode: ClampMode | None = Field(default=None)
    holding_potential: ElectricPotential | None = Field(default=None, alias='holdingPotential')
    holding_current: ElectricCurrent | None = Field(default=None, alias='holdingCurrent')
    series_resistance: ElectricalResistance | None = Field(default=None, alias='seriesResistance')
    membrane_capacitance: Capacitance | None = Field(default=None, alias='membraneCapacitance')
    temperature: Temperature | None = Field(default=None)
    devices: tuple[DeviceState, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_DeviceState, _fragment_RigState))
        name = 'RigState'
        type = 'RigStateGraph'

class CtState(MikroFetchable, _DeferredModel):
    """The recorded CT scanner state: the hardware truth at the moment of acquisition"""
    typename: Literal['CtStateGraph'] = Field(alias='__typename', default='CtStateGraph', exclude=True)
    tube_voltage: ElectricPotential | None = Field(default=None, alias='tubeVoltage')
    tube_current: ElectricCurrent | None = Field(default=None, alias='tubeCurrent')
    exposure_time: Duration | None = Field(default=None, alias='exposureTime')
    exposure: ElectricCharge | None = Field(default=None)
    acquisition: CtAcquisitionKind | None = Field(default=None)
    pitch: float | None = Field(default=None)
    gantry_tilt: Angle | None = Field(default=None, alias='gantryTilt')
    slice_thickness: Length | None = Field(default=None, alias='sliceThickness')
    convolution_kernel: str | None = Field(default=None, alias='convolutionKernel')
    focal_spot: Length | None = Field(default=None, alias='focalSpot')
    source_to_detector: Length | None = Field(default=None, alias='sourceToDetector')
    source_to_isocenter: Length | None = Field(default=None, alias='sourceToIsocenter')
    projections: int | None = Field(default=None)
    dose_index: GenericQuantity | None = Field(default=None, alias='doseIndex')
    contrast_agent: str | None = Field(default=None, alias='contrastAgent')
    devices: tuple[DeviceState, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_DeviceState, _fragment_CtState))
        name = 'CtState'
        type = 'CtStateGraph'

class EmStateStage(_DeferredModel):
    """Where the stage held the specimen"""
    typename: Literal['EmStagePose'] = Field(alias='__typename', default='EmStagePose', exclude=True)
    x: Length | None = Field(default=None)
    y: Length | None = Field(default=None)
    z: Length | None = Field(default=None)
    tilt: Angle | None = Field(default=None)
    second_tilt: Angle | None = Field(default=None, alias='secondTilt')
    rotation: Angle | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class EmStateDetection(_DeferredModel):
    """What was detected, by which detector, between which angles"""
    typename: Literal['EmDetection'] = Field(alias='__typename', default='EmDetection', exclude=True)
    signal: EmSignal | None = Field(default=None)
    component: str | None = Field(default=None)
    inner_angle: Angle | None = Field(default=None, alias='innerAngle')
    outer_angle: Angle | None = Field(default=None, alias='outerAngle')
    counting: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class EmStateEnergyWindow(_DeferredModel):
    """The energy loss an energy filter let through"""
    typename: Literal['EmEnergyWindow'] = Field(alias='__typename', default='EmEnergyWindow', exclude=True)
    component: str | None = Field(default=None)
    loss: GenericQuantity | None = Field(default=None)
    width: GenericQuantity | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class EmStateRemoval(_DeferredModel):
    """What was taken off between one section of a volume and the next"""
    typename: Literal['EmRemoval'] = Field(alias='__typename', default='EmRemoval', exclude=True)
    method: EmRemovalMethod
    thickness: Length | None = Field(default=None)
    component: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class EmState(MikroFetchable, _DeferredModel):
    """The recorded electron microscope state: the hardware truth at the moment of acquisition"""
    typename: Literal['EmStateGraph'] = Field(alias='__typename', default='EmStateGraph', exclude=True)
    mode: EmMode | None = Field(default=None)
    acceleration_voltage: ElectricPotential | None = Field(default=None, alias='accelerationVoltage')
    stage_bias: ElectricPotential | None = Field(default=None, alias='stageBias')
    beam_current: ElectricCurrent | None = Field(default=None, alias='beamCurrent')
    convergence_angle: Angle | None = Field(default=None, alias='convergenceAngle')
    defocus: Length | None = Field(default=None)
    magnification: float | None = Field(default=None)
    camera_length: Length | None = Field(default=None, alias='cameraLength')
    working_distance: Length | None = Field(default=None, alias='workingDistance')
    dose: GenericQuantity | None = Field(default=None)
    dose_rate: GenericQuantity | None = Field(default=None, alias='doseRate')
    dwell_time: Duration | None = Field(default=None, alias='dwellTime')
    exposure_time: Duration | None = Field(default=None, alias='exposureTime')
    frames: int | None = Field(default=None)
    chamber_pressure: GenericQuantity | None = Field(default=None, alias='chamberPressure')
    temperature: Temperature | None = Field(default=None)
    stage: EmStateStage | None = Field(default=None)
    detection: EmStateDetection | None = Field(default=None)
    energy_window: EmStateEnergyWindow | None = Field(default=None, alias='energyWindow')
    removal: EmStateRemoval | None = Field(default=None)
    devices: tuple[DeviceState, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_DeviceState, _fragment_EmState))
        name = 'EmState'
        type = 'EmStateGraph'

class MicroscopeStateBeams(_DeferredModel):
    """The light on one edge of the instrument"""
    typename: Literal['EdgeBeam'] = Field(alias='__typename', default='EdgeBeam', exclude=True)
    edge: ID
    wavelength: Length | None = Field(default=None)
    power: Power | None = Field(default=None)
    polarization: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class MicroscopeStateStage(_DeferredModel):
    typename: Literal['StageState'] = Field(alias='__typename', default='StageState', exclude=True)
    x: Length | None = Field(default=None)
    y: Length | None = Field(default=None)
    z: Length | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class MicroscopeStateScan(_DeferredModel):
    """How a point scanner swept"""
    typename: Literal['ScanState'] = Field(alias='__typename', default='ScanState', exclude=True)
    dwell_time: Duration | None = Field(default=None, alias='dwellTime')
    zoom: float | None = Field(default=None)
    averaging: int | None = Field(default=None)
    bidirectional: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class MicroscopeStateChannelDetection(_DeferredModel):
    typename: Literal['Spectrum'] = Field(alias='__typename', default='Spectrum', exclude=True)
    min: Length
    max: Length
    model_config = ConfigDict(frozen=True)

class MicroscopeStateChannel(_DeferredModel):
    """What one channel excited and detected"""
    typename: Literal['ChannelSpectrum'] = Field(alias='__typename', default='ChannelSpectrum', exclude=True)
    excitation: Length | None = Field(default=None)
    emission: Length | None = Field(default=None)
    detection: MicroscopeStateChannelDetection | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class MicroscopeState(MikroFetchable, _DeferredModel):
    """The recorded microscope state: the instrument it names and how that was set at the moment of acquisition"""
    typename: Literal['OptikitStateGraph'] = Field(alias='__typename', default='OptikitStateGraph', exclude=True)
    instrument: str | None = Field(default=None)
    elements: tuple[ElementState, ...]
    beams: tuple[MicroscopeStateBeams, ...]
    stage: MicroscopeStateStage | None = Field(default=None)
    focus: Length | None = Field(default=None)
    temperature: Temperature | None = Field(default=None)
    humidity: float | None = Field(default=None)
    co2: float | None = Field(default=None)
    scan: MicroscopeStateScan | None = Field(default=None)
    channel: MicroscopeStateChannel | None = Field(default=None)
    devices: tuple[DeviceState, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_DeviceState, _fragment_ElementState, _fragment_MicroscopeState))
        name = 'MicroscopeState'
        type = 'OptikitStateGraph'

class MrStatePhaseEncoding(_DeferredModel):
    """A dataset axis an encoding ran along, and the sense it was traversed in"""
    typename: Literal['MrEncodingAxis'] = Field(alias='__typename', default='MrEncodingAxis', exclude=True)
    axis: str
    "A dataset axis name, e.g. 'y'"
    reversed: bool
    model_config = ConfigDict(frozen=True)

class MrStateSliceEncoding(_DeferredModel):
    typename: Literal['MrEncodingAxis'] = Field(alias='__typename', default='MrEncodingAxis', exclude=True)
    axis: str
    "A dataset axis name, e.g. 'y'"
    reversed: bool
    model_config = ConfigDict(frozen=True)

class MrStateDiffusion(_DeferredModel):
    """The diffusion weighting of one volume"""
    typename: Literal['MrDiffusion'] = Field(alias='__typename', default='MrDiffusion', exclude=True)
    b_value: GenericQuantity = Field(alias='bValue')
    direction: tuple[float, ...] | None = Field(default=None)
    'Unit gradient direction (x, y, z) in scanner space'
    model_config = ConfigDict(frozen=True)

class MrState(MikroFetchable, _DeferredModel):
    """The recorded MRI scanner state: the hardware truth at the moment of acquisition"""
    typename: Literal['MrStateGraph'] = Field(alias='__typename', default='MrStateGraph', exclude=True)
    field_strength: MagneticFluxDensity | None = Field(default=None, alias='fieldStrength')
    imaging_frequency: Frequency | None = Field(default=None, alias='imagingFrequency')
    nucleus: MrNucleus | None = Field(default=None)
    pulse_train: MrPulseTrain | None = Field(default=None, alias='pulseTrain')
    sequence: tuple[MrScanningSequence, ...]
    sequence_name: str | None = Field(default=None, alias='sequenceName')
    acquisition: MrAcquisitionKind | None = Field(default=None)
    repetition_time: Duration | None = Field(default=None, alias='repetitionTime')
    echo_time: Duration | None = Field(default=None, alias='echoTime')
    inversion_time: Duration | None = Field(default=None, alias='inversionTime')
    flip_angle: Angle | None = Field(default=None, alias='flipAngle')
    phase_encoding: MrStatePhaseEncoding | None = Field(default=None, alias='phaseEncoding')
    slice_encoding: MrStateSliceEncoding | None = Field(default=None, alias='sliceEncoding')
    total_readout_time: Duration | None = Field(default=None, alias='totalReadoutTime')
    in_plane_acceleration: float | None = Field(default=None, alias='inPlaneAcceleration')
    multiband_factor: int | None = Field(default=None, alias='multibandFactor')
    diffusion: MrStateDiffusion | None = Field(default=None)
    devices: tuple[DeviceState, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_DeviceState, _fragment_MrPulseTrain, _fragment_MrState))
        name = 'MrState'
        type = 'MrStateGraph'

class AnchorStateMicroscope(_DeferredModel):
    """The hardware truth: the recorded microscope (Optikit) state pinned to a coordinate anchor"""
    typename: Literal['OptikitState'] = Field(alias='__typename', default='OptikitState', exclude=True)
    state: MicroscopeState
    "The recorded microscope state: the instrument's ref, how its elements were set, stage, focus and environment"
    light_path: LightPath | None = Field(default=None, alias='lightPath')
    'What the light went through, and how each piece was set, complete with what its parts are sold as. Null for a state on an instrument graph: `path` and `state` hold that one'
    imaging: tuple[Imaging, ...]
    "What each detector saw -- magnification, pixel at the sample, resolution -- calculated from the light path, the machine's statements and the image's own scale. Empty without a `lightPath`"
    model_config = ConfigDict(frozen=True)

class AnchorStateRig(_DeferredModel):
    """The hardware truth: the recorded electrophysiology rig state pinned to a coordinate anchor"""
    typename: Literal['RigState'] = Field(alias='__typename', default='RigState', exclude=True)
    state: RigState
    "The recorded rig state: clamp mode, holding level and the amplifier's measurements as quantities, everything else as per-device named settings"
    model_config = ConfigDict(frozen=True)

class AnchorStateMr(_DeferredModel):
    """The hardware truth: the recorded MRI scanner state pinned to a coordinate anchor"""
    typename: Literal['MrState'] = Field(alias='__typename', default='MrState', exclude=True)
    state: MrState
    'The recorded scanner state: field, sequence timing and encoding as quantities, everything else as per-device named settings'
    model_config = ConfigDict(frozen=True)

class AnchorStateCt(_DeferredModel):
    """The hardware truth: the recorded CT scanner state pinned to a coordinate anchor"""
    typename: Literal['CtState'] = Field(alias='__typename', default='CtState', exclude=True)
    state: CtState
    'The recorded scanner state: tube, exposure and reconstruction as quantities, everything else as per-device named settings'
    model_config = ConfigDict(frozen=True)

class AnchorStateEm(_DeferredModel):
    """The hardware truth: the recorded electron microscope state pinned to a coordinate anchor"""
    typename: Literal['EmState'] = Field(alias='__typename', default='EmState', exclude=True)
    wavelength: GenericQuantity | None = Field(default=None)
    "The electrons' wavelength at the specimen, calculated from the voltages. Null when none is stated"
    state: EmState
    'The recorded microscope state: voltage, dose, lenses, detection and stage as quantities, everything else as per-device named settings'
    model_config = ConfigDict(frozen=True)

class AnchorStateAcquisitionMetadata(_DeferredModel):
    """The file truth: what the source format said, pinned to a coordinate anchor and kept as it said it"""
    typename: Literal['AcquisitionMetadata'] = Field(alias='__typename', default='AcquisitionMetadata', exclude=True)
    metadata: Any
    'The acquisition metadata, as a JSON object'
    model_config = ConfigDict(frozen=True)

class AnchorStateAcquisitionWindow(_DeferredModel):
    """The time truth: when the data at a coordinate anchor's coordinates was acquired, from the first of it to the last"""
    typename: Literal['AcquisitionWindow'] = Field(alias='__typename', default='AcquisitionWindow', exclude=True)
    start: datetime
    'When the first of the data at these coordinates was acquired'
    end: datetime
    'When the last of it was acquired. Equal to start for one instant'
    model_config = ConfigDict(frozen=True)

class AnchorStateChannelLabel(_DeferredModel):
    """The channel truth: a human-readable label for a channel, pinned to a coordinate anchor"""
    typename: Literal['ChannelLabel'] = Field(alias='__typename', default='ChannelLabel', exclude=True)
    label: str
    model_config = ConfigDict(frozen=True)

class AnchorStateMeaning(_DeferredModel):
    """What the values at an anchor's coordinates are of, and in which unit"""
    typename: Literal['ValueMeaning'] = Field(alias='__typename', default='ValueMeaning', exclude=True)
    quantity: ValueQuantity
    'What they are of'
    unit: str | None = Field(default=None)
    "Their unit, as the source spells it, e.g. 'cm/s' or 'HU'. Null: they have none, or nobody said"
    model_config = ConfigDict(frozen=True)

class AnchorStatePositionLabel(_DeferredModel):
    """What a person calls the data at a coordinate anchor's positions, e.g. 'GFP'. Beside the channel label ingest recorded, and read before it: it is how a lens pinning those positions is named"""
    typename: Literal['PositionLabel'] = Field(alias='__typename', default='PositionLabel', exclude=True)
    label: str
    'The name'
    model_config = ConfigDict(frozen=True)

class AnchorState(MikroFetchable, _DeferredModel):
    """Describes the values at specific coordinates of an array, table or sparse dataset: what they are called, what they are of, whether they are a segmentation, how they are distributed. How they came to be is said by the dataset's `recording`; the microscope and scanner states and the metadata of older data still hang here. Exactly one of `dataset`, `table` and `sparse` is set"""
    __identifier__: ClassVar[Literal['@mikro/coordinateanchor']] = '@mikro/coordinateanchor'
    typename: Literal['CoordinateAnchor'] = Field(alias='__typename', default='CoordinateAnchor', exclude=True)
    id: ID
    coordinates: Any
    "The coordinates this anchor is pinned to, e.g. {'c': 0, 't': 5}. For an array dataset these are level-0 pixel indices, i.e. coordinates of its INTRINSIC system; for a table dataset they are values of its coordinate columns, keyed by column name; for a sparse dataset they are positions along its enumerated axes. An anchor that omits an axis is global along it"
    microscope: AnchorStateMicroscope | None = Field(default=None)
    'The microscope state recorded at this coordinate'
    rig: AnchorStateRig | None = Field(default=None)
    'The electrophysiology rig state recorded at this coordinate'
    mr: AnchorStateMr | None = Field(default=None)
    'The MRI scanner state recorded at this coordinate'
    ct: AnchorStateCt | None = Field(default=None)
    'The CT scanner state recorded at this coordinate'
    em: AnchorStateEm | None = Field(default=None)
    'The electron microscope state recorded at this coordinate'
    acquisition_metadata: AnchorStateAcquisitionMetadata | None = Field(default=None, alias='acquisitionMetadata')
    'What the source format said at this coordinate (a DICOM header, a BIDS sidecar, an ABF header), as it said it'
    acquisition_window: AnchorStateAcquisitionWindow | None = Field(default=None, alias='acquisitionWindow')
    'When the data at these coordinates was acquired'
    channel_label: AnchorStateChannelLabel | None = Field(default=None, alias='channelLabel')
    'The channel label ingest recorded at this coordinate'
    meaning: AnchorStateMeaning | None = Field(default=None)
    'What the values at this coordinate are of. Null: nobody said, or simply how much signal there was'
    position_label: AnchorStatePositionLabel | None = Field(default=None, alias='positionLabel')
    'What a person calls the data at this coordinate (`setPositionLabel`): read before `channelLabel` when a lens is named'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_NominalBasis, _fragment_ElementConfig, _fragment_Nominal, _fragment_DeviceState, _fragment_ElementState, _fragment_MrPulseTrain, _fragment_PathPiece, _fragment_CtState, _fragment_EmState, _fragment_Imaging, _fragment_LightPath, _fragment_MicroscopeState, _fragment_MrState, _fragment_RigState, _fragment_AnchorState))
        name = 'AnchorState'
        type = 'CoordinateAnchor'
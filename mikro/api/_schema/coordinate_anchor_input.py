from collections.abc import Iterable
from datetime import datetime
from kanne.scalars import Angle, AngleCoercible, Capacitance, CapacitanceCoercible, Duration, DurationCoercible, ElectricCharge, ElectricChargeCoercible, ElectricCurrent, ElectricCurrentCoercible, ElectricPotential, ElectricPotentialCoercible, ElectricalResistance, ElectricalResistanceCoercible, Frequency, FrequencyCoercible, GenericQuantity, GenericQuantityCoercible, Length, LengthCoercible, MagneticFluxDensity, MagneticFluxDensityCoercible, Power, PowerCoercible, Temperature, TemperatureCoercible
from mikro.scalars import AxisPositions, Beam, LengthRange, LightPathCoercible, RoleCoercible
from mikro.traits import CoordinateAnchorInputTrait, LabelInputTrait, LightEdgeInputTrait, LightPathInputTrait, OptikitStateInputTrait, ValueHistogramInputTrait
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Any, Literal
from .axis_anchor_input import AxisAnchorInput
from .base import GraphQLDefault, _DeferredModel, _signature_only
from .camera_nominal_input import CameraNominalInput
from .detector_gate_input import DetectorGateInput
from .detector_nominal_input import DetectorNominalInput
from .device_component_group_input import DeviceComponentGroupInput
from .device_connection_input import DeviceConnectionInput
from .disperser_nominal_input import DisperserNominalInput
from .em_hardware_input import EmHardwareInput
from .enums import ClampMode, ColorMap, CtAcquisitionKind, DetectorMode, EmMode, EmRemovalMethod, EmSignal, LightRole, MrAcquisitionKind, MrNucleus, MrPreparation, MrScanningSequence, MrSpoiling, MrSteadyState, MrTrajectory, PathElementSubkind, PathVia, SegmentationKind, StatedBasis, StatedTrust, ValueQuantity
from .filter_nominal_input import FilterNominalInput
from .instrument_input import InstrumentInput
from .lens_nominal_input import LensNominalInput
from .mr_hardware_input import MrHardwareInput
from .objective_nominal_input import ObjectiveNominalInput
from .part_identifier_input import PartIdentifierInput
from .phase_plate_nominal_input import PhasePlateNominalInput
from .pose3_d_input import Pose3DInput
from .setting_input import SettingInput
from .source_nominal_input import SourceNominalInput
from .spectrum_input import SpectrumInput
from .splitter_nominal_input import SplitterNominalInput
from .stage_state_input import StageStateInput
from .waveplate_nominal_input import WaveplateNominalInput

class MrDiffuseStepInput(_DeferredModel):
    """The fields a DIFFUSE step reads. Published for codegen; the wire type is the flat MrStepInput"""
    kind: Literal['DIFFUSE'] = Field(default='DIFFUSE')
    at: Duration | None = None
    duration: Duration | None = None
    component: str | None = None
    inferred: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'
    gradient_duration: Duration | None = Field(validation_alias=AliasChoices('gradient_duration', 'gradientDuration'), serialization_alias='gradientDuration', default=None)
    gradient_separation: Duration | None = Field(validation_alias=AliasChoices('gradient_separation', 'gradientSeparation'), serialization_alias='gradientSeparation', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DIFFUSE']"='DIFFUSE', at: 'DurationCoercible | None'=None, duration: 'DurationCoercible | None'=None, component: 'str | None'=None, inferred: 'bool | None'=None, gradient_duration: 'DurationCoercible | None'=None, gradient_separation: 'DurationCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrExciteStepInput(_DeferredModel):
    """The fields a EXCITE step reads. Published for codegen; the wire type is the flat MrStepInput"""
    kind: Literal['EXCITE'] = Field(default='EXCITE')
    at: Duration | None = None
    duration: Duration | None = None
    component: str | None = None
    inferred: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'
    flip_angle: Angle | None = Field(validation_alias=AliasChoices('flip_angle', 'flipAngle'), serialization_alias='flipAngle', default=None)
    variable_flip_angle: bool | None = Field(validation_alias=AliasChoices('variable_flip_angle', 'variableFlipAngle'), serialization_alias='variableFlipAngle', default=None)
    thickness: Length | None = None

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EXCITE']"='EXCITE', at: 'DurationCoercible | None'=None, duration: 'DurationCoercible | None'=None, component: 'str | None'=None, inferred: 'bool | None'=None, flip_angle: 'AngleCoercible | None'=None, variable_flip_angle: 'bool | None'=None, thickness: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrPrepareStepInput(_DeferredModel):
    """The fields a PREPARE step reads. Published for codegen; the wire type is the flat MrStepInput"""
    kind: Literal['PREPARE'] = Field(default='PREPARE')
    at: Duration | None = None
    duration: Duration | None = None
    component: str | None = None
    inferred: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'
    preparation: MrPreparation
    flip_angle: Angle | None = Field(validation_alias=AliasChoices('flip_angle', 'flipAngle'), serialization_alias='flipAngle', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PREPARE']"='PREPARE', at: 'DurationCoercible | None'=None, duration: 'DurationCoercible | None'=None, component: 'str | None'=None, inferred: 'bool | None'=None, preparation: 'MrPreparation', flip_angle: 'AngleCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrReadStepInput(_DeferredModel):
    """The fields a READ step reads. Published for codegen; the wire type is the flat MrStepInput"""
    kind: Literal['READ'] = Field(default='READ')
    at: Duration | None = None
    duration: Duration | None = None
    component: str | None = None
    inferred: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'
    trajectory: MrTrajectory | None = None
    pixel_bandwidth: Frequency | None = Field(validation_alias=AliasChoices('pixel_bandwidth', 'pixelBandwidth'), serialization_alias='pixelBandwidth', default=None)
    echo_train_length: int | None = Field(validation_alias=AliasChoices('echo_train_length', 'echoTrainLength'), serialization_alias='echoTrainLength', default=None)
    partial_fourier: bool | None = Field(validation_alias=AliasChoices('partial_fourier', 'partialFourier'), serialization_alias='partialFourier', default=None)
    partial_fourier_fraction: float | None = Field(validation_alias=AliasChoices('partial_fourier_fraction', 'partialFourierFraction'), serialization_alias='partialFourierFraction', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['READ']"='READ', at: 'DurationCoercible | None'=None, duration: 'DurationCoercible | None'=None, component: 'str | None'=None, inferred: 'bool | None'=None, trajectory: 'MrTrajectory | None'=None, pixel_bandwidth: 'FrequencyCoercible | None'=None, echo_train_length: 'int | None'=None, partial_fourier: 'bool | None'=None, partial_fourier_fraction: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrRefocusStepInput(_DeferredModel):
    """The fields a REFOCUS step reads. Published for codegen; the wire type is the flat MrStepInput"""
    kind: Literal['REFOCUS'] = Field(default='REFOCUS')
    at: Duration | None = None
    duration: Duration | None = None
    component: str | None = None
    inferred: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'
    flip_angle: Angle | None = Field(validation_alias=AliasChoices('flip_angle', 'flipAngle'), serialization_alias='flipAngle', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['REFOCUS']"='REFOCUS', at: 'DurationCoercible | None'=None, duration: 'DurationCoercible | None'=None, component: 'str | None'=None, inferred: 'bool | None'=None, flip_angle: 'AngleCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrSpoilStepInput(_DeferredModel):
    """The fields a SPOIL step reads. Published for codegen; the wire type is the flat MrStepInput"""
    kind: Literal['SPOIL'] = Field(default='SPOIL')
    at: Duration | None = None
    duration: Duration | None = None
    component: str | None = None
    inferred: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'
    spoiling: MrSpoiling | None = None

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SPOIL']"='SPOIL', at: 'DurationCoercible | None'=None, duration: 'DurationCoercible | None'=None, component: 'str | None'=None, inferred: 'bool | None'=None, spoiling: 'MrSpoiling | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathApertureInput(_DeferredModel):
    """The fields APERTURE reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['APERTURE'] = Field(default='APERTURE')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    config: 'ApertureConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['APERTURE']"='APERTURE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, config: 'ApertureConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathBeamSplitterInput(_DeferredModel):
    """The fields BEAM_SPLITTER reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['BEAM_SPLITTER'] = Field(default='BEAM_SPLITTER')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    nominal: 'SplitterNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the path otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['BEAM_SPLITTER']"='BEAM_SPLITTER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'SplitterNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathCameraInput(_DeferredModel):
    """The fields CCD reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['CCD'] = Field(default='CCD')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    nominal: 'CameraNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the path otherwise')
    config: 'DetectorConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CCD']"='CCD', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'CameraNominalInput | None'=None, config: 'DetectorConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathChangerInput(_DeferredModel):
    """The fields CHANGER reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['CHANGER'] = Field(default='CHANGER')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    slot: str | None = Field(default=None, description='(CHANGER) The slot it was at')
    active: 'LightPathElementInput | None' = Field(default=None, description='(CHANGER) What that slot had in the beam')
    empty: bool | None = Field(default=None, description='(CHANGER) The slot was empty. Neither this nor `active`: not known')
    slots: tuple['ChangerSlotInput', ...] | None = Field(default=None, description='(CHANGER) Every slot the dataset used, instead of `slot`, `active` and `empty`. Only in `recordedWith`: which slot, when, is a fact')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CHANGER']"='CHANGER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, slot: 'str | None'=None, active: 'LightPathElementInput | None'=None, empty: 'bool | None'=None, slots: 'Iterable[ChangerSlotInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathCustomInput(_DeferredModel):
    """The fields CUSTOM reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    custom_kind: str = Field(validation_alias=AliasChoices('custom_kind', 'customKind'), serialization_alias='customKind', description='(CUSTOM) What it is')
    config: 'CustomConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, custom_kind: 'str', config: 'CustomConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathDetectorInput(_DeferredModel):
    """The fields DETECTOR reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['DETECTOR'] = Field(default='DETECTOR')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    nominal: 'DetectorNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the path otherwise')
    config: 'DetectorConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DETECTOR']"='DETECTOR', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'DetectorNominalInput | None'=None, config: 'DetectorConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathDisperserInput(_DeferredModel):
    """The fields DISPERSER reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['DISPERSER'] = Field(default='DISPERSER')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    nominal: 'DisperserNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the path otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DISPERSER']"='DISPERSER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'DisperserNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathFilterInput(_DeferredModel):
    """The fields FILTER reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['FILTER'] = Field(default='FILTER')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    nominal: 'FilterNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the path otherwise')
    config: 'FilterConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['FILTER']"='FILTER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'FilterNominalInput | None'=None, config: 'FilterConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathLampInput(_DeferredModel):
    """The fields LAMP reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['LAMP'] = Field(default='LAMP')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    nominal: 'SourceNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the path otherwise')
    config: 'SourceConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LAMP']"='LAMP', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'SourceNominalInput | None'=None, config: 'SourceConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathLaserInput(_DeferredModel):
    """The fields LASER reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['LASER'] = Field(default='LASER')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    nominal: 'SourceNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the path otherwise')
    config: 'SourceConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LASER']"='LASER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'SourceNominalInput | None'=None, config: 'SourceConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathLensInput(_DeferredModel):
    """The fields LENS reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['LENS'] = Field(default='LENS')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    nominal: 'LensNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the path otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LENS']"='LENS', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'LensNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathMirrorInput(_DeferredModel):
    """The fields MIRROR reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['MIRROR'] = Field(default='MIRROR')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MIRROR']"='MIRROR', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathModulatorInput(_DeferredModel):
    """The fields MODULATOR reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['MODULATOR'] = Field(default='MODULATOR')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    subkind: PathElementSubkind | None = Field(default=None, description='(MODULATOR) What sort of it; null when not stated')
    config: 'ModulatorConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MODULATOR']"='MODULATOR', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, subkind: 'PathElementSubkind | None'=None, config: 'ModulatorConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathObjectiveInput(_DeferredModel):
    """The fields OBJECTIVE reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['OBJECTIVE'] = Field(default='OBJECTIVE')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    nominal: 'ObjectiveNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the path otherwise')
    config: 'ObjectiveConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['OBJECTIVE']"='OBJECTIVE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'ObjectiveNominalInput | None'=None, config: 'ObjectiveConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathPhasePlateInput(_DeferredModel):
    """The fields PHASE_PLATE reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['PHASE_PLATE'] = Field(default='PHASE_PLATE')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    nominal: 'PhasePlateNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the path otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PHASE_PLATE']"='PHASE_PLATE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'PhasePlateNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathPinholeInput(_DeferredModel):
    """The fields PINHOLE reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['PINHOLE'] = Field(default='PINHOLE')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    config: 'ApertureConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PINHOLE']"='PINHOLE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, config: 'ApertureConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathPolarizerInput(_DeferredModel):
    """The fields POLARIZER reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['POLARIZER'] = Field(default='POLARIZER')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    config: 'RotationConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['POLARIZER']"='POLARIZER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, config: 'RotationConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathSampleInput(_DeferredModel):
    """The fields SAMPLE reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['SAMPLE'] = Field(default='SAMPLE')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    config: 'SampleConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SAMPLE']"='SAMPLE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, config: 'SampleConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathScannerInput(_DeferredModel):
    """The fields SCANNER reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['SCANNER'] = Field(default='SCANNER')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    config: 'ScannerConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SCANNER']"='SCANNER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, config: 'ScannerConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathStageInput(_DeferredModel):
    """The fields STAGE reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['STAGE'] = Field(default='STAGE')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    holds: PathSampleInput | None = Field(default=None, description='(STAGE) The SAMPLE on it')
    config: 'StageConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['STAGE']"='STAGE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, holds: 'PathSampleInput | None'=None, config: 'StageConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PathWaveplateInput(_DeferredModel):
    """The fields WAVEPLATE reads. Published for codegen; the wire type is the flat LightPathElementInput"""
    kind: Literal['WAVEPLATE'] = Field(default='WAVEPLATE')
    id: ID = Field(description='Unique within the path')
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which part it is, as far as the file says')
    'Which part it is, as far as the file says\nDefault: []'
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the microscope's frame")
    nominal: 'WaveplateNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the path otherwise')
    config: 'RotationConfigInput | None' = Field(default=None, description='How it was set')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['WAVEPLATE']"='WAVEPLATE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput] | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'WaveplateNominalInput | None'=None, config: 'RotationConfigInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StatedPinholeInput(_DeferredModel):
    """The fields PINHOLE_AIRY reads. Published for codegen; the wire type is the flat StatedValueInput"""
    kind: Literal['PINHOLE_AIRY'] = Field(default='PINHOLE_AIRY')
    trust: Annotated[StatedTrust | None, GraphQLDefault('SUGGESTION')] = Field(default=None, description='Whether it wins over the calculated value')
    'Whether it wins over the calculated value\nDefault: SUGGESTION'
    basis: StatedBasis | None = Field(default=None, description='How the machine came by it; null when unknown')
    pinhole: ID = Field(description='The pinhole')
    airy: float = Field(description='Its diameter in Airy units')
    wavelength: Length | None = Field(default=None, description='The wavelength those Airy units are for')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PINHOLE_AIRY']"='PINHOLE_AIRY', trust: 'StatedTrust | None'=None, basis: 'StatedBasis | None'=None, pinhole: 'IDCoercible', airy: 'float', wavelength: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StatedPixelSizeInput(_DeferredModel):
    """The fields PIXEL_SIZE reads. Published for codegen; the wire type is the flat StatedValueInput"""
    kind: Literal['PIXEL_SIZE'] = Field(default='PIXEL_SIZE')
    trust: Annotated[StatedTrust | None, GraphQLDefault('SUGGESTION')] = Field(default=None, description='Whether it wins over the calculated value')
    'Whether it wins over the calculated value\nDefault: SUGGESTION'
    basis: StatedBasis | None = Field(default=None, description='How the machine came by it; null when unknown')
    detector: ID = Field(description='The detector whose pixel it is')
    x: Length = Field(description='The pixel along x, at the sample')
    y: Length | None = Field(default=None, description='The pixel along y; null when square')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PIXEL_SIZE']"='PIXEL_SIZE', trust: 'StatedTrust | None'=None, basis: 'StatedBasis | None'=None, detector: 'IDCoercible', x: 'LengthCoercible', y: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AcquisitionMetadataInput(_DeferredModel):
    """Input type for acquisition metadata: what the source format said (a DICOM header, a BIDS sidecar, an ABF header), kept as a JSON object"""
    metadata_string: str = Field(validation_alias=AliasChoices('metadata_string', 'metadataString'), serialization_alias='metadataString', description='The acquisition metadata as a JSON string')
    format: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class AcquisitionWindowInput(_DeferredModel):
    """Input type for an acquisition window: when the data at an anchor's coordinates was acquired, from the first of it to the last"""
    start: datetime = Field(description='When the first of the data at these coordinates was acquired')
    end: datetime | None = Field(default=None, description='When the last of it was acquired. Defaults to start: one instant')
    model_config = ConfigDict(frozen=True, extra='forbid')

class ApertureConfigInput(_DeferredModel):
    """What PINHOLE was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    diameter: Length | None = Field(default=None, description='Pinhole or aperture diameter')
    inner_diameter: Length | None = Field(validation_alias=AliasChoices('inner_diameter', 'innerDiameter'), serialization_alias='innerDiameter', default=None, description='Up to where a ring stop blocks the light: dark field, phase contrast')

    @_signature_only
    def __init__(self, *, diameter: 'LengthCoercible | None'=None, inner_diameter: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChangerSlotInput(_DeferredModel):
    """One slot of a turret, wheel or slider"""
    name: str = Field(description='What the machine calls it')
    holds: 'LightPathElementInput | None' = Field(default=None, description='What is in it. Leave it out for an empty slot')
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChannelSpectrumInput(_DeferredModel):
    """What one channel excited and detected, written on its `{c: i}` anchor"""
    excitation: Length | None = None
    emission: Length | None = None
    detection: 'SpectrumInput | None' = None

    @_signature_only
    def __init__(self, *, excitation: 'LengthCoercible | None'=None, emission: 'LengthCoercible | None'=None, detection: 'SpectrumInput | LengthRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ColumnSummaryInput(_DeferredModel):
    """What a client computed over one column of a table, pinned to an anchor of it so every later reader finds it: a histogram, the distinct values. The server never scans a table's rows; whoever holds an access grant computes this once"""
    column: str = Field(description='The name of the column summarised')
    histogram: Annotated[tuple[float, ...] | None, GraphQLDefault('[]')] = Field(default=None, description='The counts per bin (y values)')
    'The counts per bin (y values)\nDefault: []'
    bins: Annotated[tuple[float, ...] | None, GraphQLDefault('[]')] = Field(default=None, description='The bins (x values): their edges, one more than the counts, or their centres, as many')
    'The bins (x values): their edges, one more than the counts, or their centres, as many\nDefault: []'
    distinct_values: Any | None = Field(validation_alias=AliasChoices('distinct_values', 'distinctValues'), serialization_alias='distinctValues', default=None, description='The distinct values, most frequent first')
    distinct_count: int | None = Field(validation_alias=AliasChoices('distinct_count', 'distinctCount'), serialization_alias='distinctCount', default=None, description='How many distinct values the column holds')

    @_signature_only
    def __init__(self, *, column: 'str', histogram: 'Iterable[float] | None'=None, bins: 'Iterable[float] | None'=None, distinct_values: 'Any | None'=None, distinct_count: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CoordinateAnchorInput(CoordinateAnchorInputTrait, _DeferredModel):
    """Describes the values at some coordinates: what they are called, what they are of, whether they are a segmentation, how they are distributed. How they came to be is no anchor's: what happened is the dataset's `recording`, what they were computed from its `derivedFrom`"""
    axis_anchors: tuple[AxisAnchorInput, ...] = Field(validation_alias=AliasChoices('axis_anchors', 'axisAnchors'), serialization_alias='axisAnchors')
    microscope: 'OptikitStateInput | None' = None
    rig: 'RigStateInput | None' = None
    mr: 'MrStateInput | None' = None
    ct: 'CtStateInput | None' = None
    em: 'EmStateInput | None' = None
    ome_metadata: 'OmeMetadataInput | None' = Field(validation_alias=AliasChoices('ome_metadata', 'omeMetadata'), serialization_alias='omeMetadata', default=None)
    acquisition_metadata: AcquisitionMetadataInput | None = Field(validation_alias=AliasChoices('acquisition_metadata', 'acquisitionMetadata'), serialization_alias='acquisitionMetadata', default=None)
    value_histogram: 'ValueHistogramInput | None' = Field(validation_alias=AliasChoices('value_histogram', 'valueHistogram'), serialization_alias='valueHistogram', default=None)
    label: 'LabelInput | None' = None
    meaning: 'ValueMeaningInput | None' = None
    segmentation: 'SegmentationInput | None' = None
    default_display: 'DefaultDisplayInput | None' = Field(validation_alias=AliasChoices('default_display', 'defaultDisplay'), serialization_alias='defaultDisplay', default=None)
    phasor_histogram: 'PhasorHistogramInput | None' = Field(validation_alias=AliasChoices('phasor_histogram', 'phasorHistogram'), serialization_alias='phasorHistogram', default=None)
    phasor_calibration: 'PhasorCalibrationInput | None' = Field(validation_alias=AliasChoices('phasor_calibration', 'phasorCalibration'), serialization_alias='phasorCalibration', default=None)
    acquisition_window: AcquisitionWindowInput | None = Field(validation_alias=AliasChoices('acquisition_window', 'acquisitionWindow'), serialization_alias='acquisitionWindow', default=None)
    column_summaries: tuple[ColumnSummaryInput, ...] | None = Field(validation_alias=AliasChoices('column_summaries', 'columnSummaries'), serialization_alias='columnSummaries', default=None)

    @_signature_only
    def __init__(self, *, axis_anchors: 'Iterable[AxisAnchorInput] | AxisPositions', microscope: 'OptikitStateInput | LightPathCoercible | None'=None, rig: 'RigStateInput | None'=None, mr: 'MrStateInput | None'=None, ct: 'CtStateInput | None'=None, em: 'EmStateInput | None'=None, ome_metadata: 'OmeMetadataInput | None'=None, acquisition_metadata: 'AcquisitionMetadataInput | None'=None, value_histogram: 'ValueHistogramInput | None'=None, label: 'LabelInput | str | None'=None, meaning: 'ValueMeaningInput | None'=None, segmentation: 'SegmentationInput | None'=None, default_display: 'DefaultDisplayInput | None'=None, phasor_histogram: 'PhasorHistogramInput | None'=None, phasor_calibration: 'PhasorCalibrationInput | None'=None, acquisition_window: 'AcquisitionWindowInput | None'=None, column_summaries: 'Iterable[ColumnSummaryInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtStateInput(_DeferredModel):
    """The recorded CT scanner state: the hardware truth at the moment of acquisition. The common facts are first-class and quantity-typed, named after the DICOM CT Image module; everything else (detector, filter, collimation) is per-device named settings. Voxel spacing is a transformation edge: it does not belong here"""
    instrument: str | None = None
    components: Annotated[tuple['DeviceComponentStateInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    tube_voltage: ElectricPotential | None = Field(validation_alias=AliasChoices('tube_voltage', 'tubeVoltage'), serialization_alias='tubeVoltage', default=None)
    tube_current: ElectricCurrent | None = Field(validation_alias=AliasChoices('tube_current', 'tubeCurrent'), serialization_alias='tubeCurrent', default=None)
    exposure_time: Duration | None = Field(validation_alias=AliasChoices('exposure_time', 'exposureTime'), serialization_alias='exposureTime', default=None)
    exposure: ElectricCharge | None = None
    acquisition: CtAcquisitionKind | None = None
    pitch: float | None = None
    gantry_tilt: Angle | None = Field(validation_alias=AliasChoices('gantry_tilt', 'gantryTilt'), serialization_alias='gantryTilt', default=None)
    slice_thickness: Length | None = Field(validation_alias=AliasChoices('slice_thickness', 'sliceThickness'), serialization_alias='sliceThickness', default=None)
    convolution_kernel: str | None = Field(validation_alias=AliasChoices('convolution_kernel', 'convolutionKernel'), serialization_alias='convolutionKernel', default=None)
    focal_spot: Length | None = Field(validation_alias=AliasChoices('focal_spot', 'focalSpot'), serialization_alias='focalSpot', default=None)
    source_to_detector: Length | None = Field(validation_alias=AliasChoices('source_to_detector', 'sourceToDetector'), serialization_alias='sourceToDetector', default=None)
    source_to_isocenter: Length | None = Field(validation_alias=AliasChoices('source_to_isocenter', 'sourceToIsocenter'), serialization_alias='sourceToIsocenter', default=None)
    projections: int | None = None
    dose_index: GenericQuantity | None = Field(validation_alias=AliasChoices('dose_index', 'doseIndex'), serialization_alias='doseIndex', default=None)
    contrast_agent: str | None = Field(validation_alias=AliasChoices('contrast_agent', 'contrastAgent'), serialization_alias='contrastAgent', default=None)
    devices: Annotated[tuple['DeviceStateInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    instrument_graph: 'DeviceGraphInput | None' = Field(validation_alias=AliasChoices('instrument_graph', 'instrumentGraph'), serialization_alias='instrumentGraph', default=None)

    @_signature_only
    def __init__(self, *, instrument: 'str | None'=None, components: 'Iterable[DeviceComponentStateInput] | None'=None, tube_voltage: 'ElectricPotentialCoercible | None'=None, tube_current: 'ElectricCurrentCoercible | None'=None, exposure_time: 'DurationCoercible | None'=None, exposure: 'ElectricChargeCoercible | None'=None, acquisition: 'CtAcquisitionKind | None'=None, pitch: 'float | None'=None, gantry_tilt: 'AngleCoercible | None'=None, slice_thickness: 'LengthCoercible | None'=None, convolution_kernel: 'str | None'=None, focal_spot: 'LengthCoercible | None'=None, source_to_detector: 'LengthCoercible | None'=None, source_to_isocenter: 'LengthCoercible | None'=None, projections: 'int | None'=None, dose_index: 'GenericQuantityCoercible | None'=None, contrast_agent: 'str | None'=None, devices: 'Iterable[DeviceStateInput] | None'=None, instrument_graph: 'DeviceGraphInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CustomConfigInput(_DeferredModel):
    """What CUSTOM was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    settings: tuple['SettingInput', ...] | None = Field(default=None, description='Named settings of a CUSTOM element')

    @_signature_only
    def __init__(self, *, settings: 'Iterable[SettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DefaultDisplayInput(_DeferredModel):
    """How the values at an anchor's coordinates are drawn unless a layer says otherwise. Every field is optional; what is left out falls through to the data it was derived from, then to the defaults"""
    colormap: ColorMap | None = None
    color: tuple[int, ...] | None = None
    clim_min: float | None = Field(validation_alias=AliasChoices('clim_min', 'climMin'), serialization_alias='climMin', default=None)
    clim_max: float | None = Field(validation_alias=AliasChoices('clim_max', 'climMax'), serialization_alias='climMax', default=None)
    gamma: float | None = None
    rgb: tuple[int, ...] | None = None
    white_balance: tuple[float, ...] | None = Field(validation_alias=AliasChoices('white_balance', 'whiteBalance'), serialization_alias='whiteBalance', default=None)

    @_signature_only
    def __init__(self, *, colormap: 'ColorMap | None'=None, color: 'Iterable[int] | None'=None, clim_min: 'float | None'=None, clim_max: 'float | None'=None, gamma: 'float | None'=None, rgb: 'Iterable[int] | None'=None, white_balance: 'Iterable[float] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DetectorConfigInput(_DeferredModel):
    """What DETECTOR was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    mode: DetectorMode | None = Field(default=None, description='The mode a detector worked in, of those it has')
    exposure: Duration | None = Field(default=None, description='Exposure')
    gain: float | None = Field(default=None, description='Gain')
    offset: float | None = Field(default=None, description='Offset')
    voltage: ElectricPotential | None = Field(default=None, description='Detector voltage')
    binning: int | None = Field(default=None, description='Binning')
    gate: 'DetectorGateInput | None' = Field(default=None, description='When it counted, within each laser period')
    dead_time: Duration | None = Field(validation_alias=AliasChoices('dead_time', 'deadTime'), serialization_alias='deadTime', default=None, description='How long it is blind after a photon')
    time_resolution: Duration | None = Field(validation_alias=AliasChoices('time_resolution', 'timeResolution'), serialization_alias='timeResolution', default=None, description="How finely a photon's arrival was timed (FLIM)")

    @_signature_only
    def __init__(self, *, mode: 'DetectorMode | None'=None, exposure: 'DurationCoercible | None'=None, gain: 'float | None'=None, offset: 'float | None'=None, voltage: 'ElectricPotentialCoercible | None'=None, binning: 'int | None'=None, gate: 'DetectorGateInput | None'=None, dead_time: 'DurationCoercible | None'=None, time_resolution: 'DurationCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeviceComponentInput(_DeferredModel):
    """One part of an instrument that is not a light path: a scanner, a coil, an amplifier, a headstage. Its identity and nominal specs, never how it was set"""
    id: ID
    kind: str
    label: str | None = None
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    settings: Annotated[tuple['SettingInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', kind: 'str', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, settings: 'Iterable[SettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeviceComponentStateInput(_DeferredModel):
    """How one component of the instrument was set"""
    component: ID
    engaged: bool | None = None
    settings: Annotated[tuple['SettingInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, component: 'IDCoercible', engaged: 'bool | None'=None, settings: 'Iterable[SettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeviceGraphInput(_DeferredModel):
    """An instrument that is not a light path: its components, their wiring and its groups. Stored once by its content"""
    components: Annotated[tuple[DeviceComponentInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    connections: Annotated[tuple[DeviceConnectionInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    groups: Annotated[tuple[DeviceComponentGroupInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, components: 'Iterable[DeviceComponentInput] | None'=None, connections: 'Iterable[DeviceConnectionInput] | None'=None, groups: 'Iterable[DeviceComponentGroupInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeviceStateInput(_DeferredModel):
    """One hardware device's recorded state: its identity in the setup plus its settings at this coordinate"""
    label: str = Field(description="The device's identity in the setup, e.g. 'filter-wheel-1'")
    kind: str | None = Field(default=None, description="A free-form device kind, e.g. 'laser', 'amplifier', 'coil'")
    settings: Annotated[tuple['SettingInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, label: 'str', kind: 'str | None'=None, settings: 'Iterable[SettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EdgeBeamInput(_DeferredModel):
    """The light on one edge of the instrument"""
    wavelength: Length | None = None
    power: Power | None = None
    polarization: str | None = None
    mode_hint: str | None = Field(validation_alias=AliasChoices('mode_hint', 'modeHint'), serialization_alias='modeHint', default=None)
    edge: ID

    @_signature_only
    def __init__(self, *, wavelength: 'LengthCoercible | None'=None, power: 'PowerCoercible | None'=None, polarization: 'str | None'=None, mode_hint: 'str | None'=None, edge: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ElementStateInput(_DeferredModel):
    """How one element of the instrument was set. Besides `engaged`, `pose` and `settings`, only the slots its kind reads: LASER on/power/wavelength/repetitionRate; LAMP on/intensity; OTHER_SOURCE on/intensity/power/wavelength; SHUTTER open/transmission; DETECTOR exposure/gain/offset/voltage; CCD exposure/gain/offset/binning; OBJECTIVE correctionCollar/iris; LENS focalLength; FILTER band/transmittance; MIRROR tiltX/tiltY; BEAM_SPLITTER rFraction; PINHOLE and APERTURE diameter; POLARIZER angle; WAVEPLATE angle/retardance"""
    element: ID
    engaged: bool | None = None
    pose: 'Pose3DInput | None' = None
    settings: Annotated[tuple['SettingInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    on: bool | None = None
    power: Power | None = None
    wavelength: Length | None = None
    repetition_rate: Frequency | None = Field(validation_alias=AliasChoices('repetition_rate', 'repetitionRate'), serialization_alias='repetitionRate', default=None)
    intensity: float | None = None
    open: bool | None = None
    transmission: float | None = None
    exposure: Duration | None = None
    gain: float | None = None
    offset: float | None = None
    voltage: ElectricPotential | None = None
    binning: int | None = None
    correction_collar: Length | None = Field(validation_alias=AliasChoices('correction_collar', 'correctionCollar'), serialization_alias='correctionCollar', default=None)
    iris: Length | None = None
    focal_length: Length | None = Field(validation_alias=AliasChoices('focal_length', 'focalLength'), serialization_alias='focalLength', default=None)
    band: 'SpectrumInput | None' = None
    transmittance: float | None = None
    tilt_x: Angle | None = Field(validation_alias=AliasChoices('tilt_x', 'tiltX'), serialization_alias='tiltX', default=None)
    tilt_y: Angle | None = Field(validation_alias=AliasChoices('tilt_y', 'tiltY'), serialization_alias='tiltY', default=None)
    r_fraction: float | None = Field(validation_alias=AliasChoices('r_fraction', 'rFraction'), serialization_alias='rFraction', default=None)
    diameter: Length | None = None
    angle: Angle | None = None
    retardance: float | None = None

    @_signature_only
    def __init__(self, *, element: 'IDCoercible', engaged: 'bool | None'=None, pose: 'Pose3DInput | None'=None, settings: 'Iterable[SettingInput] | None'=None, on: 'bool | None'=None, power: 'PowerCoercible | None'=None, wavelength: 'LengthCoercible | None'=None, repetition_rate: 'FrequencyCoercible | None'=None, intensity: 'float | None'=None, open: 'bool | None'=None, transmission: 'float | None'=None, exposure: 'DurationCoercible | None'=None, gain: 'float | None'=None, offset: 'float | None'=None, voltage: 'ElectricPotentialCoercible | None'=None, binning: 'int | None'=None, correction_collar: 'LengthCoercible | None'=None, iris: 'LengthCoercible | None'=None, focal_length: 'LengthCoercible | None'=None, band: 'SpectrumInput | LengthRange | None'=None, transmittance: 'float | None'=None, tilt_x: 'AngleCoercible | None'=None, tilt_y: 'AngleCoercible | None'=None, r_fraction: 'float | None'=None, diameter: 'LengthCoercible | None'=None, angle: 'AngleCoercible | None'=None, retardance: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmDetectionInput(_DeferredModel):
    """What was detected, by which detector, between which angles"""
    signal: EmSignal | None = None
    component: str | None = None
    inner_angle: Angle | None = Field(validation_alias=AliasChoices('inner_angle', 'innerAngle'), serialization_alias='innerAngle', default=None)
    outer_angle: Angle | None = Field(validation_alias=AliasChoices('outer_angle', 'outerAngle'), serialization_alias='outerAngle', default=None)
    counting: bool | None = None

    @_signature_only
    def __init__(self, *, signal: 'EmSignal | None'=None, component: 'str | None'=None, inner_angle: 'AngleCoercible | None'=None, outer_angle: 'AngleCoercible | None'=None, counting: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmEnergyWindowInput(_DeferredModel):
    """The energy loss an energy filter let through"""
    component: str | None = None
    loss: GenericQuantity | None = None
    width: GenericQuantity | None = None

    @_signature_only
    def __init__(self, *, component: 'str | None'=None, loss: 'GenericQuantityCoercible | None'=None, width: 'GenericQuantityCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmRemovalInput(_DeferredModel):
    """What was taken off between one section of a volume and the next"""
    method: EmRemovalMethod
    thickness: Length | None = None
    component: str | None = None

    @_signature_only
    def __init__(self, *, method: 'EmRemovalMethod', thickness: 'LengthCoercible | None'=None, component: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmStagePoseInput(_DeferredModel):
    """Where the stage held the specimen"""
    x: Length | None = None
    y: Length | None = None
    z: Length | None = None
    tilt: Angle | None = None
    second_tilt: Angle | None = Field(validation_alias=AliasChoices('second_tilt', 'secondTilt'), serialization_alias='secondTilt', default=None)
    rotation: Angle | None = None

    @_signature_only
    def __init__(self, *, x: 'LengthCoercible | None'=None, y: 'LengthCoercible | None'=None, z: 'LengthCoercible | None'=None, tilt: 'AngleCoercible | None'=None, second_tilt: 'AngleCoercible | None'=None, rotation: 'AngleCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmStateInput(_DeferredModel):
    """The recorded electron microscope state: the hardware truth at the moment of acquisition. The common facts are first-class and quantity-typed, named after OSC-EM and NeXus NXem; everything else is per-device named settings. Pixel size and slice spacing are transformation edges: they do not belong here"""
    instrument: str | None = None
    components: Annotated[tuple[DeviceComponentStateInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    mode: EmMode | None = None
    acceleration_voltage: ElectricPotential | None = Field(validation_alias=AliasChoices('acceleration_voltage', 'accelerationVoltage'), serialization_alias='accelerationVoltage', default=None)
    stage_bias: ElectricPotential | None = Field(validation_alias=AliasChoices('stage_bias', 'stageBias'), serialization_alias='stageBias', default=None)
    beam_current: ElectricCurrent | None = Field(validation_alias=AliasChoices('beam_current', 'beamCurrent'), serialization_alias='beamCurrent', default=None)
    convergence_angle: Angle | None = Field(validation_alias=AliasChoices('convergence_angle', 'convergenceAngle'), serialization_alias='convergenceAngle', default=None)
    defocus: Length | None = None
    magnification: float | None = None
    camera_length: Length | None = Field(validation_alias=AliasChoices('camera_length', 'cameraLength'), serialization_alias='cameraLength', default=None)
    working_distance: Length | None = Field(validation_alias=AliasChoices('working_distance', 'workingDistance'), serialization_alias='workingDistance', default=None)
    dose: GenericQuantity | None = None
    dose_rate: GenericQuantity | None = Field(validation_alias=AliasChoices('dose_rate', 'doseRate'), serialization_alias='doseRate', default=None)
    dwell_time: Duration | None = Field(validation_alias=AliasChoices('dwell_time', 'dwellTime'), serialization_alias='dwellTime', default=None)
    exposure_time: Duration | None = Field(validation_alias=AliasChoices('exposure_time', 'exposureTime'), serialization_alias='exposureTime', default=None)
    frames: int | None = None
    chamber_pressure: GenericQuantity | None = Field(validation_alias=AliasChoices('chamber_pressure', 'chamberPressure'), serialization_alias='chamberPressure', default=None)
    temperature: Temperature | None = None
    stage: EmStagePoseInput | None = None
    detection: EmDetectionInput | None = None
    energy_window: EmEnergyWindowInput | None = Field(validation_alias=AliasChoices('energy_window', 'energyWindow'), serialization_alias='energyWindow', default=None)
    removal: EmRemovalInput | None = None
    devices: Annotated[tuple[DeviceStateInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    instrument_graph: DeviceGraphInput | None = Field(validation_alias=AliasChoices('instrument_graph', 'instrumentGraph'), serialization_alias='instrumentGraph', default=None)
    hardware: EmHardwareInput | None = None

    @_signature_only
    def __init__(self, *, instrument: 'str | None'=None, components: 'Iterable[DeviceComponentStateInput] | None'=None, mode: 'EmMode | None'=None, acceleration_voltage: 'ElectricPotentialCoercible | None'=None, stage_bias: 'ElectricPotentialCoercible | None'=None, beam_current: 'ElectricCurrentCoercible | None'=None, convergence_angle: 'AngleCoercible | None'=None, defocus: 'LengthCoercible | None'=None, magnification: 'float | None'=None, camera_length: 'LengthCoercible | None'=None, working_distance: 'LengthCoercible | None'=None, dose: 'GenericQuantityCoercible | None'=None, dose_rate: 'GenericQuantityCoercible | None'=None, dwell_time: 'DurationCoercible | None'=None, exposure_time: 'DurationCoercible | None'=None, frames: 'int | None'=None, chamber_pressure: 'GenericQuantityCoercible | None'=None, temperature: 'TemperatureCoercible | None'=None, stage: 'EmStagePoseInput | None'=None, detection: 'EmDetectionInput | None'=None, energy_window: 'EmEnergyWindowInput | None'=None, removal: 'EmRemovalInput | None'=None, devices: 'Iterable[DeviceStateInput] | None'=None, instrument_graph: 'DeviceGraphInput | None'=None, hardware: 'EmHardwareInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FilterConfigInput(_DeferredModel):
    """What FILTER was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    band: 'SpectrumInput | None' = Field(default=None, description='What a tunable filter let through')
    transmission: float | None = Field(default=None, description='Fraction let through, 0-1')

    @_signature_only
    def __init__(self, *, band: 'SpectrumInput | LengthRange | None'=None, transmission: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LabelInput(LabelInputTrait, _DeferredModel):
    """Input type for a label, which specifies a label to associate with a coordinate anchor or an image"""
    label: str
    model_config = ConfigDict(frozen=True, extra='forbid')

class LightPathEdgeInput(LightEdgeInputTrait, _DeferredModel):
    """Light going from one element of the path to the next. A changer stands for what it had in the beam, a stage for its sample"""
    source: ID = Field(description='Where it came from')
    target: ID = Field(description='Where it went')
    roles: Annotated[tuple[LightRole, ...] | None, GraphQLDefault('[]')] = Field(default=None, description='What this light is for; several where beams share the way')
    'What this light is for; several where beams share the way\nDefault: []'
    photons: int | None = Field(default=None, description='How many photons the sample absorbs at once: 2 for two-photon')
    via: PathVia | None = Field(default=None, description='How it left the source')
    distance: Length | None = Field(default=None, description='How far')
    focused: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None, description='As far as focusing put it: an objective and its sample. Instead of a distance')
    'As far as focusing put it: an objective and its sample. Instead of a distance\nDefault: False'
    medium: str | None = Field(default=None, description="What it went through: 'air', 'oil'")
    field: Length | None = Field(default=None, description='How wide it lights the sample')
    thickness: Length | None = Field(default=None, description='How thick a sheet it lights the sample with')
    incidence: Angle | None = Field(default=None, description='At what angle to the optical axis it arrived, in `medium`: 90 deg for a light sheet, past the critical angle for TIRF')

    @_signature_only
    def __init__(self, *, source: 'IDCoercible', target: 'IDCoercible', roles: 'Iterable[LightRole] | RoleCoercible | None'=None, photons: 'int | None'=None, via: 'PathVia | None'=None, distance: 'LengthCoercible | None'=None, focused: 'bool | None'=None, medium: 'str | None'=None, field: 'LengthCoercible | None'=None, thickness: 'LengthCoercible | None'=None, incidence: 'AngleCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
LightPathElementInput = Annotated[PathApertureInput | PathBeamSplitterInput | PathCameraInput | PathChangerInput | PathCustomInput | PathDetectorInput | PathDisperserInput | PathFilterInput | PathLampInput | PathLaserInput | PathLensInput | PathMirrorInput | PathModulatorInput | PathObjectiveInput | PathPhasePlateInput | PathPinholeInput | PathPolarizerInput | PathSampleInput | PathScannerInput | PathStageInput | PathWaveplateInput, Field(discriminator='kind')]

class LightPathInput(LightPathInputTrait, _DeferredModel):
    """What the light of this image went through, and how each piece was set. Stored once by content: which elements, in which order, tuned to what. Powers, exposures and positions are this image's own"""
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which microscope: its serial, its design')
    'Which microscope: its serial, its design\nDefault: []'
    elements: tuple[LightPathElementInput, ...] = Field(description='What the light met')
    edges: Annotated[tuple[LightPathEdgeInput, ...] | None, GraphQLDefault('[]')] = Field(default=None, description='Which way it went')
    'Which way it went\nDefault: []'
    stated: Annotated[tuple['StatedValueInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='What the machine says it comes to')
    'What the machine says it comes to\nDefault: []'

    @_signature_only
    def __init__(self, *, identifiers: 'Iterable[PartIdentifierInput] | None'=None, elements: 'Iterable[LightPathElementInput]', edges: 'Iterable[LightPathEdgeInput | Beam] | None'=None, stated: 'Iterable[StatedValueInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ModulatorConfigInput(_DeferredModel):
    """What MODULATOR was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    period: Length | None = Field(default=None, description='From one stripe of a modulator to the next, at the sample')
    angle: Angle | None = Field(default=None, description="Rotation of a polarizer or waveplate, or of a modulator's stripes")
    phase: Angle | None = Field(default=None, description="How far a modulator's stripes are shifted; 360 deg is one period")
    frequency: Frequency | None = Field(default=None, description='How fast a modulator switches the beam')
    transmission: float | None = Field(default=None, description='Fraction let through, 0-1')

    @_signature_only
    def __init__(self, *, period: 'LengthCoercible | None'=None, angle: 'AngleCoercible | None'=None, phase: 'AngleCoercible | None'=None, frequency: 'FrequencyCoercible | None'=None, transmission: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrDiffusionInput(_DeferredModel):
    """The diffusion weighting of one volume"""
    b_value: GenericQuantity = Field(validation_alias=AliasChoices('b_value', 'bValue'), serialization_alias='bValue')
    direction: tuple[float, ...] | None = Field(default=None, description='Unit gradient direction (x, y, z) in scanner space')

    @_signature_only
    def __init__(self, *, b_value: 'GenericQuantityCoercible', direction: 'Iterable[float] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrEncodingAxisInput(_DeferredModel):
    """A dataset axis an encoding ran along, and the sense it was traversed in"""
    axis: str = Field(description="A dataset axis name, e.g. 'y'")
    reversed: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrPulseTrainInput(_DeferredModel):
    """What was done to the spins, in the order it was played: one repetition, repeated every `repetitionTime`. Its times count from the centre of the first excitation. It may not contradict the state's `echoTime`, `inversionTime` or `flipAngle`"""
    steps: tuple['MrStepInput', ...]
    averages: float | None = None
    steady_state: MrSteadyState | None = Field(validation_alias=AliasChoices('steady_state', 'steadyState'), serialization_alias='steadyState', default=None)
    without: Annotated[tuple[MrPreparation, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, steps: 'Iterable[MrStepInput]', averages: 'float | None'=None, steady_state: 'MrSteadyState | None'=None, without: 'Iterable[MrPreparation] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrStateInput(_DeferredModel):
    """The recorded MRI scanner state: the hardware truth at the moment of acquisition. The common facts are first-class and quantity-typed, named after the BIDS sidecar; everything else (scanner, coils, gradients) is per-device named settings. Geometry is a transformation edge and slice timing an acquisition window: neither belongs here"""
    instrument: str | None = None
    components: Annotated[tuple[DeviceComponentStateInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    field_strength: MagneticFluxDensity | None = Field(validation_alias=AliasChoices('field_strength', 'fieldStrength'), serialization_alias='fieldStrength', default=None)
    imaging_frequency: Frequency | None = Field(validation_alias=AliasChoices('imaging_frequency', 'imagingFrequency'), serialization_alias='imagingFrequency', default=None)
    sequence: Annotated[tuple[MrScanningSequence, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    sequence_name: str | None = Field(validation_alias=AliasChoices('sequence_name', 'sequenceName'), serialization_alias='sequenceName', default=None)
    acquisition: MrAcquisitionKind | None = None
    repetition_time: Duration | None = Field(validation_alias=AliasChoices('repetition_time', 'repetitionTime'), serialization_alias='repetitionTime', default=None)
    echo_time: Duration | None = Field(validation_alias=AliasChoices('echo_time', 'echoTime'), serialization_alias='echoTime', default=None)
    inversion_time: Duration | None = Field(validation_alias=AliasChoices('inversion_time', 'inversionTime'), serialization_alias='inversionTime', default=None)
    flip_angle: Angle | None = Field(validation_alias=AliasChoices('flip_angle', 'flipAngle'), serialization_alias='flipAngle', default=None)
    phase_encoding: MrEncodingAxisInput | None = Field(validation_alias=AliasChoices('phase_encoding', 'phaseEncoding'), serialization_alias='phaseEncoding', default=None)
    slice_encoding: MrEncodingAxisInput | None = Field(validation_alias=AliasChoices('slice_encoding', 'sliceEncoding'), serialization_alias='sliceEncoding', default=None)
    total_readout_time: Duration | None = Field(validation_alias=AliasChoices('total_readout_time', 'totalReadoutTime'), serialization_alias='totalReadoutTime', default=None)
    in_plane_acceleration: float | None = Field(validation_alias=AliasChoices('in_plane_acceleration', 'inPlaneAcceleration'), serialization_alias='inPlaneAcceleration', default=None)
    multiband_factor: int | None = Field(validation_alias=AliasChoices('multiband_factor', 'multibandFactor'), serialization_alias='multibandFactor', default=None)
    diffusion: MrDiffusionInput | None = None
    nucleus: MrNucleus | None = None
    pulse_train: MrPulseTrainInput | None = Field(validation_alias=AliasChoices('pulse_train', 'pulseTrain'), serialization_alias='pulseTrain', default=None)
    devices: Annotated[tuple[DeviceStateInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    instrument_graph: DeviceGraphInput | None = Field(validation_alias=AliasChoices('instrument_graph', 'instrumentGraph'), serialization_alias='instrumentGraph', default=None)
    hardware: MrHardwareInput | None = None

    @_signature_only
    def __init__(self, *, instrument: 'str | None'=None, components: 'Iterable[DeviceComponentStateInput] | None'=None, field_strength: 'MagneticFluxDensityCoercible | None'=None, imaging_frequency: 'FrequencyCoercible | None'=None, sequence: 'Iterable[MrScanningSequence] | None'=None, sequence_name: 'str | None'=None, acquisition: 'MrAcquisitionKind | None'=None, repetition_time: 'DurationCoercible | None'=None, echo_time: 'DurationCoercible | None'=None, inversion_time: 'DurationCoercible | None'=None, flip_angle: 'AngleCoercible | None'=None, phase_encoding: 'MrEncodingAxisInput | None'=None, slice_encoding: 'MrEncodingAxisInput | None'=None, total_readout_time: 'DurationCoercible | None'=None, in_plane_acceleration: 'float | None'=None, multiband_factor: 'int | None'=None, diffusion: 'MrDiffusionInput | None'=None, nucleus: 'MrNucleus | None'=None, pulse_train: 'MrPulseTrainInput | None'=None, devices: 'Iterable[DeviceStateInput] | None'=None, instrument_graph: 'DeviceGraphInput | None'=None, hardware: 'MrHardwareInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
MrStepInput = Annotated[MrDiffuseStepInput | MrExciteStepInput | MrPrepareStepInput | MrReadStepInput | MrRefocusStepInput | MrSpoilStepInput, Field(discriminator='kind')]

class ObjectiveConfigInput(_DeferredModel):
    """What OBJECTIVE was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    focus: Length | None = Field(default=None, description='The focus drive, when the objective moves. When the stage does, its `position.z`')
    correction_collar: Length | None = Field(validation_alias=AliasChoices('correction_collar', 'correctionCollar'), serialization_alias='correctionCollar', default=None, description='Correction collar, as the coverslip thickness')
    iris: Length | None = Field(default=None, description='Objective iris diameter')

    @_signature_only
    def __init__(self, *, focus: 'LengthCoercible | None'=None, correction_collar: 'LengthCoercible | None'=None, iris: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class OmeMetadataInput(_DeferredModel):
    """Input type for OME metadata"""
    metadata_string: str = Field(validation_alias=AliasChoices('metadata_string', 'metadataString'), serialization_alias='metadataString', description='The OME metadata as a JSON string')
    model_config = ConfigDict(frozen=True, extra='forbid')

class OptikitStateInput(OptikitStateInputTrait, _DeferredModel):
    """The recorded microscope state: which instrument (by ref, or inline to be stored by its content), how its elements were set, and the facts every microscope has"""
    instrument: str | None = None
    elements: Annotated[tuple[ElementStateInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    beams: Annotated[tuple[EdgeBeamInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    stage: 'StageStateInput | None' = None
    focus: Length | None = None
    temperature: Temperature | None = None
    humidity: float | None = None
    co2: float | None = None
    scan: 'ScanStateInput | None' = None
    channel: ChannelSpectrumInput | None = None
    devices: Annotated[tuple[DeviceStateInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    instrument_graph: InstrumentInput | None = Field(validation_alias=AliasChoices('instrument_graph', 'instrumentGraph'), serialization_alias='instrumentGraph', default=None)
    light_path: LightPathInput | None = Field(validation_alias=AliasChoices('light_path', 'lightPath'), serialization_alias='lightPath', default=None)

    @_signature_only
    def __init__(self, *, instrument: 'str | None'=None, elements: 'Iterable[ElementStateInput] | None'=None, beams: 'Iterable[EdgeBeamInput] | None'=None, stage: 'StageStateInput | None'=None, focus: 'LengthCoercible | None'=None, temperature: 'TemperatureCoercible | None'=None, humidity: 'float | None'=None, co2: 'float | None'=None, scan: 'ScanStateInput | None'=None, channel: 'ChannelSpectrumInput | None'=None, devices: 'Iterable[DeviceStateInput] | None'=None, instrument_graph: 'InstrumentInput | None'=None, light_path: 'LightPathInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasorCalibrationInput(_DeferredModel):
    """Input type for an instrument-response correction: the phase offset and modulation factor taking a raw phasor to a calibrated one"""
    axis: str = Field(description='The axis the correction applies to')
    harmonic: int | None = Field(default=None, description='The harmonic the correction applies at')
    phase_offset: float | None = Field(validation_alias=AliasChoices('phase_offset', 'phaseOffset'), serialization_alias='phaseOffset', default=None, description='The phase correction in radians')
    modulation_factor: float | None = Field(validation_alias=AliasChoices('modulation_factor', 'modulationFactor'), serialization_alias='modulationFactor', default=None, description='The modulation correction')
    reference: str | None = Field(default=None, description='What the correction was measured against')
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasorHistogramInput(_DeferredModel):
    """Input type for a phasor distribution: the 2D (g, s) density of a phasor taken over one axis at one harmonic, plus the summed profile it came from. Persisted so a client can pick a value range for a phasor overlay without reading the cube"""
    axis: str = Field(description='The axis the phasor was taken over')
    counts: tuple[float, ...] = Field(description='The flattened bins x bins density')
    harmonic: int | None = Field(default=None, description='The harmonic the phasor was taken at')
    bins: int | None = Field(default=None, description='The resolution of the square (g, s) density grid')
    g_min: float | None = Field(validation_alias=AliasChoices('g_min', 'gMin'), serialization_alias='gMin', default=None)
    g_max: float | None = Field(validation_alias=AliasChoices('g_max', 'gMax'), serialization_alias='gMax', default=None)
    s_min: float | None = Field(validation_alias=AliasChoices('s_min', 'sMin'), serialization_alias='sMin', default=None)
    s_max: float | None = Field(validation_alias=AliasChoices('s_max', 'sMax'), serialization_alias='sMax', default=None)
    total: int | None = None
    calibrated: bool | None = None
    profile: tuple[float, ...] | None = None

    @_signature_only
    def __init__(self, *, axis: 'str', counts: 'Iterable[float]', harmonic: 'int | None'=None, bins: 'int | None'=None, g_min: 'float | None'=None, g_max: 'float | None'=None, s_min: 'float | None'=None, s_max: 'float | None'=None, total: 'int | None'=None, calibrated: 'bool | None'=None, profile: 'Iterable[float] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigStateInput(_DeferredModel):
    """The recorded electrophysiology rig state: the hardware truth at the moment of acquisition. The common facts (clamp mode, holding level, access and membrane measurements, temperature) are first-class and quantity-typed; everything else is per-device named settings"""
    instrument: str | None = None
    components: Annotated[tuple[DeviceComponentStateInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    mode: ClampMode | None = None
    holding_potential: ElectricPotential | None = Field(validation_alias=AliasChoices('holding_potential', 'holdingPotential'), serialization_alias='holdingPotential', default=None)
    holding_current: ElectricCurrent | None = Field(validation_alias=AliasChoices('holding_current', 'holdingCurrent'), serialization_alias='holdingCurrent', default=None)
    series_resistance: ElectricalResistance | None = Field(validation_alias=AliasChoices('series_resistance', 'seriesResistance'), serialization_alias='seriesResistance', default=None)
    membrane_capacitance: Capacitance | None = Field(validation_alias=AliasChoices('membrane_capacitance', 'membraneCapacitance'), serialization_alias='membraneCapacitance', default=None)
    temperature: Temperature | None = None
    devices: Annotated[tuple[DeviceStateInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    instrument_graph: DeviceGraphInput | None = Field(validation_alias=AliasChoices('instrument_graph', 'instrumentGraph'), serialization_alias='instrumentGraph', default=None)

    @_signature_only
    def __init__(self, *, instrument: 'str | None'=None, components: 'Iterable[DeviceComponentStateInput] | None'=None, mode: 'ClampMode | None'=None, holding_potential: 'ElectricPotentialCoercible | None'=None, holding_current: 'ElectricCurrentCoercible | None'=None, series_resistance: 'ElectricalResistanceCoercible | None'=None, membrane_capacitance: 'CapacitanceCoercible | None'=None, temperature: 'TemperatureCoercible | None'=None, devices: 'Iterable[DeviceStateInput] | None'=None, instrument_graph: 'DeviceGraphInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RotationConfigInput(_DeferredModel):
    """What POLARIZER was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    angle: Angle | None = Field(default=None, description="Rotation of a polarizer or waveplate, or of a modulator's stripes")

    @_signature_only
    def __init__(self, *, angle: 'AngleCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SampleConfigInput(_DeferredModel):
    """What SAMPLE was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    temperature: Temperature | None = Field(default=None, description="Around the sample, e.g. '37 degC'")
    humidity: float | None = Field(default=None, description='Relative humidity, 0-1')
    co2: float | None = Field(default=None, description='CO2 fraction, 0-1')

    @_signature_only
    def __init__(self, *, temperature: 'TemperatureCoercible | None'=None, humidity: 'float | None'=None, co2: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScanStateInput(_DeferredModel):
    """How a point scanner swept"""
    dwell_time: Duration | None = Field(validation_alias=AliasChoices('dwell_time', 'dwellTime'), serialization_alias='dwellTime', default=None)
    zoom: float | None = None
    averaging: int | None = None
    bidirectional: bool | None = None

    @_signature_only
    def __init__(self, *, dwell_time: 'DurationCoercible | None'=None, zoom: 'float | None'=None, averaging: 'int | None'=None, bidirectional: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScannerConfigInput(_DeferredModel):
    """What SCANNER was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    zoom: float | None = Field(default=None, description='Scan zoom')
    dwell_time: Duration | None = Field(validation_alias=AliasChoices('dwell_time', 'dwellTime'), serialization_alias='dwellTime', default=None, description='Pixel dwell time')
    averaging: int | None = Field(default=None, description='Averages per line or frame')
    bidirectional: bool | None = Field(default=None, description='Scanned both ways')

    @_signature_only
    def __init__(self, *, zoom: 'float | None'=None, dwell_time: 'DurationCoercible | None'=None, averaging: 'int | None'=None, bidirectional: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SegmentationInput(_DeferredModel):
    """The values at the anchor's coordinates are a segmentation of this kind"""
    kind: SegmentationKind
    model_config = ConfigDict(frozen=True, extra='forbid')

class SourceConfigInput(_DeferredModel):
    """What LASER was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    wavelength: Length | None = Field(default=None, description='The wavelength emitted')
    power: Power | None = Field(default=None, description="Output power, e.g. '20 mW'")
    intensity: float | None = Field(default=None, description='Relative intensity, 0-1')
    repetition_rate: Frequency | None = Field(validation_alias=AliasChoices('repetition_rate', 'repetitionRate'), serialization_alias='repetitionRate', default=None, description='Pulse repetition rate')
    pulse_width: Duration | None = Field(validation_alias=AliasChoices('pulse_width', 'pulseWidth'), serialization_alias='pulseWidth', default=None, description="How long each pulse is, e.g. '100 ps'")
    pulse_delay: Duration | None = Field(validation_alias=AliasChoices('pulse_delay', 'pulseDelay'), serialization_alias='pulseDelay', default=None, description="When it fires, on the clock a detector's gate counts from")

    @_signature_only
    def __init__(self, *, wavelength: 'LengthCoercible | None'=None, power: 'PowerCoercible | None'=None, intensity: 'float | None'=None, repetition_rate: 'FrequencyCoercible | None'=None, pulse_width: 'DurationCoercible | None'=None, pulse_delay: 'DurationCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StageConfigInput(_DeferredModel):
    """What STAGE was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    position: 'StageStateInput | None' = Field(default=None, description='Where the stage was, as it reads')
    model_config = ConfigDict(frozen=True, extra='forbid')
StatedValueInput = Annotated[StatedPinholeInput | StatedPixelSizeInput, Field(discriminator='kind')]

class ValueHistogramInput(ValueHistogramInputTrait, _DeferredModel):
    """Input type for a value histogram, which specifies the histogram of pixel values along certain dimensions to provide additional context about the distribution of pixel values in an image"""
    histogram: tuple[float, ...] = Field(description='The histogram of the pixel values (y values)')
    bins: tuple[float, ...] = Field(description='The bin indices of the histogram (x values)')
    min: float | None = Field(default=None, description='The minimum pixel value of the histogram')
    max: float | None = Field(default=None, description='The maximum pixel value of the histogram')
    p1: float | None = Field(default=None, description='The 1st percentile pixel value of the histogram')
    p99: float | None = Field(default=None, description='The 99th percentile pixel value of the histogram')

    @_signature_only
    def __init__(self, *, histogram: 'Iterable[float]', bins: 'Iterable[float]', min: 'float | None'=None, max: 'float | None'=None, p1: 'float | None'=None, p99: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ValueMeaningInput(_DeferredModel):
    """What the values at the anchor's coordinates are of, where they are not simply how much signal there was"""
    quantity: ValueQuantity
    unit: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
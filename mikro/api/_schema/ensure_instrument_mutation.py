from collections.abc import Iterable
from kanne.scalars import Frequency, FrequencyCoercible, Length, LengthCoercible
from mikro.scalars import LengthRange
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_EmHardware, _fragment_Instrument, _fragment_MrHardware
from .enums import ChannelKind, FilterKind, ObjectiveImmersion, PortRole, PulseKind
from .instrument import Instrument
from .pose3_d_input import Pose3DInput
from .setting_input import SettingInput
from .spectrum_input import SpectrumInput

class ApertureElementInput(_DeferredModel):
    """The fields an APERTURE element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['APERTURE'] = Field(default='APERTURE')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['APERTURE']"='APERTURE', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BeamSplitterElementInput(_DeferredModel):
    """The fields a BEAM_SPLITTER element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['BEAM_SPLITTER'] = Field(default='BEAM_SPLITTER')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    r_fraction: float | None = Field(validation_alias=AliasChoices('r_fraction', 'rFraction'), serialization_alias='rFraction', default=None)
    t_fraction: float | None = Field(validation_alias=AliasChoices('t_fraction', 'tFraction'), serialization_alias='tFraction', default=None)
    band_min: Length | None = Field(validation_alias=AliasChoices('band_min', 'bandMin'), serialization_alias='bandMin', default=None)
    band_max: Length | None = Field(validation_alias=AliasChoices('band_max', 'bandMax'), serialization_alias='bandMax', default=None)
    surfaces: Annotated[tuple['OpticalSurfaceInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['BEAM_SPLITTER']"='BEAM_SPLITTER', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, r_fraction: 'float | None'=None, t_fraction: 'float | None'=None, band_min: 'LengthCoercible | None'=None, band_max: 'LengthCoercible | None'=None, surfaces: 'Iterable[OpticalSurfaceInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CCDElementInput(_DeferredModel):
    """The fields a CCD element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['CCD'] = Field(default='CCD')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    pixel_size: Length | None = Field(validation_alias=AliasChoices('pixel_size', 'pixelSize'), serialization_alias='pixelSize', default=None)
    resolution: tuple[int, ...] | None = None

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CCD']"='CCD', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, pixel_size: 'LengthCoercible | None'=None, resolution: 'Iterable[int] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CustomElementInput(_DeferredModel):
    """The fields a CUSTOM element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    custom_kind: str = Field(validation_alias=AliasChoices('custom_kind', 'customKind'), serialization_alias='customKind')
    description: str | None = None
    settings: Annotated[tuple['SettingInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    surfaces: Annotated[tuple['OpticalSurfaceInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, custom_kind: 'str', description: 'str | None'=None, settings: 'Iterable[SettingInput] | None'=None, surfaces: 'Iterable[OpticalSurfaceInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DetectorElementInput(_DeferredModel):
    """The fields a DETECTOR element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['DETECTOR'] = Field(default='DETECTOR')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    nepd_w_per_sqrt_hz: float | None = Field(validation_alias=AliasChoices('nepd_w_per_sqrt_hz', 'nepdWPerSqrtHz'), serialization_alias='nepdWPerSqrtHz', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DETECTOR']"='DETECTOR', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, nepd_w_per_sqrt_hz: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FilterElementInput(_DeferredModel):
    """The fields a FILTER element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['FILTER'] = Field(default='FILTER')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    description: str | None = None
    filter_kind: FilterKind | None = Field(validation_alias=AliasChoices('filter_kind', 'filterKind'), serialization_alias='filterKind', default=None)
    transmittance: float | None = None
    surfaces: Annotated[tuple['OpticalSurfaceInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['FILTER']"='FILTER', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, description: 'str | None'=None, filter_kind: 'FilterKind | None'=None, transmittance: 'float | None'=None, surfaces: 'Iterable[OpticalSurfaceInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LampElementInput(_DeferredModel):
    """The fields a LAMP element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['LAMP'] = Field(default='LAMP')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    channel: ChannelKind | None = None
    lamp_type: str | None = Field(validation_alias=AliasChoices('lamp_type', 'lampType'), serialization_alias='lampType', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LAMP']"='LAMP', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, channel: 'ChannelKind | None'=None, lamp_type: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LaserElementInput(_DeferredModel):
    """The fields a LASER element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['LASER'] = Field(default='LASER')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    nominal_wavelength: Length = Field(validation_alias=AliasChoices('nominal_wavelength', 'nominalWavelength'), serialization_alias='nominalWavelength')
    channel: ChannelKind | None = None
    laser_medium: str | None = Field(validation_alias=AliasChoices('laser_medium', 'laserMedium'), serialization_alias='laserMedium', default=None)
    pulse_kind: PulseKind | None = Field(validation_alias=AliasChoices('pulse_kind', 'pulseKind'), serialization_alias='pulseKind', default=None)
    repetition_rate: Frequency | None = Field(validation_alias=AliasChoices('repetition_rate', 'repetitionRate'), serialization_alias='repetitionRate', default=None)
    has_pockels_cell: bool | None = Field(validation_alias=AliasChoices('has_pockels_cell', 'hasPockelsCell'), serialization_alias='hasPockelsCell', default=None)
    has_q_switch: bool | None = Field(validation_alias=AliasChoices('has_q_switch', 'hasQSwitch'), serialization_alias='hasQSwitch', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LASER']"='LASER', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, nominal_wavelength: 'LengthCoercible', channel: 'ChannelKind | None'=None, laser_medium: 'str | None'=None, pulse_kind: 'PulseKind | None'=None, repetition_rate: 'FrequencyCoercible | None'=None, has_pockels_cell: 'bool | None'=None, has_q_switch: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensElementInput(_DeferredModel):
    """The fields a LENS element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['LENS'] = Field(default='LENS')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    focal_length: Length | None = Field(validation_alias=AliasChoices('focal_length', 'focalLength'), serialization_alias='focalLength', default=None)
    surfaces: Annotated[tuple['OpticalSurfaceInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LENS']"='LENS', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, focal_length: 'LengthCoercible | None'=None, surfaces: 'Iterable[OpticalSurfaceInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MirrorElementInput(_DeferredModel):
    """The fields a MIRROR element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['MIRROR'] = Field(default='MIRROR')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    angle_deg: float | None = Field(validation_alias=AliasChoices('angle_deg', 'angleDeg'), serialization_alias='angleDeg', default=None)
    band_min: Length | None = Field(validation_alias=AliasChoices('band_min', 'bandMin'), serialization_alias='bandMin', default=None)
    band_max: Length | None = Field(validation_alias=AliasChoices('band_max', 'bandMax'), serialization_alias='bandMax', default=None)
    surfaces: Annotated[tuple['OpticalSurfaceInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MIRROR']"='MIRROR', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, angle_deg: 'float | None'=None, band_min: 'LengthCoercible | None'=None, band_max: 'LengthCoercible | None'=None, surfaces: 'Iterable[OpticalSurfaceInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ObjectiveElementInput(_DeferredModel):
    """The fields an OBJECTIVE element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['OBJECTIVE'] = Field(default='OBJECTIVE')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    magnification: float | None = None
    numerical_aperture: float | None = Field(validation_alias=AliasChoices('numerical_aperture', 'numericalAperture'), serialization_alias='numericalAperture', default=None)
    brand: str | None = None
    working_distance: Length | None = Field(validation_alias=AliasChoices('working_distance', 'workingDistance'), serialization_alias='workingDistance', default=None)
    immersion_medium: ObjectiveImmersion | None = Field(validation_alias=AliasChoices('immersion_medium', 'immersionMedium'), serialization_alias='immersionMedium', default=None)
    iris: bool | None = None
    surfaces: Annotated[tuple['OpticalSurfaceInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['OBJECTIVE']"='OBJECTIVE', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, magnification: 'float | None'=None, numerical_aperture: 'float | None'=None, brand: 'str | None'=None, working_distance: 'LengthCoercible | None'=None, immersion_medium: 'ObjectiveImmersion | None'=None, iris: 'bool | None'=None, surfaces: 'Iterable[OpticalSurfaceInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class OtherElementInput(_DeferredModel):
    """The fields an OTHER element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['OTHER'] = Field(default='OTHER')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    description: str | None = None

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['OTHER']"='OTHER', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class OtherSourceElementInput(_DeferredModel):
    """The fields an OTHER_SOURCE element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['OTHER_SOURCE'] = Field(default='OTHER_SOURCE')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    channel: ChannelKind | None = None
    lamp_type: str | None = Field(validation_alias=AliasChoices('lamp_type', 'lampType'), serialization_alias='lampType', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['OTHER_SOURCE']"='OTHER_SOURCE', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, channel: 'ChannelKind | None'=None, lamp_type: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PinholeElementInput(_DeferredModel):
    """The fields a PINHOLE element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['PINHOLE'] = Field(default='PINHOLE')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PINHOLE']"='PINHOLE', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PolarizerElementInput(_DeferredModel):
    """The fields a POLARIZER element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['POLARIZER'] = Field(default='POLARIZER')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    extinction_ratio: float | None = Field(validation_alias=AliasChoices('extinction_ratio', 'extinctionRatio'), serialization_alias='extinctionRatio', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['POLARIZER']"='POLARIZER', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, extinction_ratio: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SampleElementInput(_DeferredModel):
    """The fields a SAMPLE element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['SAMPLE'] = Field(default='SAMPLE')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    description: str | None = None

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SAMPLE']"='SAMPLE', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ShutterElementInput(_DeferredModel):
    """The fields a SHUTTER element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['SHUTTER'] = Field(default='SHUTTER')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    shutter_type: str | None = Field(validation_alias=AliasChoices('shutter_type', 'shutterType'), serialization_alias='shutterType', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SHUTTER']"='SHUTTER', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, shutter_type: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class WaveplateElementInput(_DeferredModel):
    """The fields a WAVEPLATE element reads. Published for codegen; the wire type is the flat OpticalElementInput"""
    kind: Literal['WAVEPLATE'] = Field(default='WAVEPLATE')
    id: ID
    label: str
    pose: 'Pose3DInput | None' = None
    ports: Annotated[tuple['LightPortInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    part_key: str | None = Field(validation_alias=AliasChoices('part_key', 'partKey'), serialization_alias='partKey', default=None)
    asset: str | None = None
    asset_pose: 'Pose3DInput | None' = Field(validation_alias=AliasChoices('asset_pose', 'assetPose'), serialization_alias='assetPose', default=None)
    retardance: float | None = None
    design_wavelength: Length | None = Field(validation_alias=AliasChoices('design_wavelength', 'designWavelength'), serialization_alias='designWavelength', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['WAVEPLATE']"='WAVEPLATE', id: 'IDCoercible', label: 'str', pose: 'Pose3DInput | None'=None, ports: 'Iterable[LightPortInput] | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, part_key: 'str | None'=None, asset: 'str | None'=None, asset_pose: 'Pose3DInput | None'=None, retardance: 'float | None'=None, design_wavelength: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ElementGroupInput(_DeferredModel):
    """Elements of which at most one is engaged at a time: a turret, a filter wheel, a slider."""
    name: str
    elements: tuple[ID, ...]

    @_signature_only
    def __init__(self, *, name: 'str', elements: 'Iterable[IDCoercible]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class InstrumentInput(_DeferredModel):
    """An instrument: every element it has, the edges light can take between their ports, and the groups of which one is engaged at a time. Stored once by its content; an optikit state names it and says how it was set."""
    elements: tuple['OpticalElementInput', ...]
    edges: tuple['LightpathGraphEdgeInput', ...]
    groups: Annotated[tuple[ElementGroupInput, ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, elements: 'Iterable[OpticalElementInput]', edges: 'Iterable[LightpathGraphEdgeInput]', groups: 'Iterable[ElementGroupInput]'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LightPortInput(_DeferredModel):
    """Input definition for an optical port on an element."""
    id: ID | None = None
    name: str
    role: PortRole
    channel: Annotated[ChannelKind | None, GraphQLDefault('FREE_SPACE'), BeforeValidator(_not_null)] = None
    'Default: FREE_SPACE'
    spectrum: 'SpectrumInput | None' = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible | None'=None, name: 'str', role: 'PortRole', channel: 'ChannelKind'=..., spectrum: 'SpectrumInput | LengthRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LightpathGraphEdgeInput(_DeferredModel):
    """Input for connecting two optical ports."""
    id: str | None = None
    source_element_id: ID = Field(validation_alias=AliasChoices('source_element_id', 'sourceElementId'), serialization_alias='sourceElementId')
    source_port_id: ID = Field(validation_alias=AliasChoices('source_port_id', 'sourcePortId'), serialization_alias='sourcePortId')
    target_element_id: ID = Field(validation_alias=AliasChoices('target_element_id', 'targetElementId'), serialization_alias='targetElementId')
    target_port_id: ID = Field(validation_alias=AliasChoices('target_port_id', 'targetPortId'), serialization_alias='targetPortId')
    path_length: Length | None = Field(validation_alias=AliasChoices('path_length', 'pathLength'), serialization_alias='pathLength', default=None)
    medium: Annotated[str | None, GraphQLDefault('AIR')] = None
    'Default: AIR'
    loss_db: Annotated[float | None, GraphQLDefault('0.0')] = Field(validation_alias=AliasChoices('loss_db', 'lossDb'), serialization_alias='lossDb', default=None)
    'Default: 0.0'

    @_signature_only
    def __init__(self, *, id: 'str | None'=None, source_element_id: 'IDCoercible', source_port_id: 'IDCoercible', target_element_id: 'IDCoercible', target_port_id: 'IDCoercible', path_length: 'LengthCoercible | None'=None, medium: 'str | None'=None, loss_db: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
OpticalElementInput = Annotated[ApertureElementInput | BeamSplitterElementInput | CCDElementInput | CustomElementInput | DetectorElementInput | FilterElementInput | LampElementInput | LaserElementInput | LensElementInput | MirrorElementInput | ObjectiveElementInput | OtherElementInput | OtherSourceElementInput | PinholeElementInput | PolarizerElementInput | SampleElementInput | ShutterElementInput | WaveplateElementInput, Field(discriminator='kind')]

class OpticalSurfaceInput(_DeferredModel):
    """One surface of an element's prescription, in the order light meets it. Thickness and material are what follows it; the last surface has neither (the edge after the element carries that)."""
    radius: Length | None = None
    thickness: Length | None = None
    material: str | None = None
    conic: float | None = None
    semi_diameter: Length | None = Field(validation_alias=AliasChoices('semi_diameter', 'semiDiameter'), serialization_alias='semiDiameter', default=None)
    is_stop: bool | None = Field(validation_alias=AliasChoices('is_stop', 'isStop'), serialization_alias='isStop', default=None)
    reflects: bool | None = None

    @_signature_only
    def __init__(self, *, radius: 'LengthCoercible | None'=None, thickness: 'LengthCoercible | None'=None, material: 'str | None'=None, conic: 'float | None'=None, semi_diameter: 'LengthCoercible | None'=None, is_stop: 'bool | None'=None, reflects: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EnsureInstrumentMutation(_DeferredModel):
    """ Idempotent: the same optics come back as the same instrument, with the same ref."""
    ensure_instrument: Instrument = Field(alias='ensureInstrument')
    "Store an instrument -- a microscope's optics, alternatives included -- by its content: the existing one when the same optics were stored before. Name it from an optikit state by its `ref`"

    class Arguments(_DeferredModel):
        input: InstrumentInput

    class Meta:
        document = '\n\n'.join((_fragment_EmHardware, _fragment_MrHardware, _fragment_Instrument, 'mutation EnsureInstrument($input: InstrumentInput!) {\n  ensureInstrument(input: $input) {\n    ...Instrument\n    __typename\n  }\n}'))
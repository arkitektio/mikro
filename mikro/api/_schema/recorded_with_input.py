from collections.abc import Iterable
from kanne.scalars import ElectricalResistance, ElectricalResistanceCoercible, Length, LengthCoercible
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import GraphQLDefault, _signature_only
from .device_component_group_input import DeviceComponentGroupInput
from .device_connection_input import DeviceConnectionInput
from .em_hardware_input import EmHardwareInput
from .enums import CtAcquisitionKind, CtDetectorType, EmMode, RigElectrodeType
from .light_path_input import LightPathInput
from .mr_hardware_input import MrHardwareInput
from .nominal_basis_input import NominalBasisInput
from .setting_input import SettingInput

class CtCustomComponentInput(BaseModel):
    """The fields CUSTOM reads. Published for codegen; the wire type is the flat CtComponentInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the recording, e.g. 'tube-a'. Its settings name it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    settings: tuple['SettingInput', ...] | None = Field(default=None, description='(CUSTOM) Its named settings, one value slot each')
    custom_kind: str = Field(validation_alias=AliasChoices('custom_kind', 'customKind'), serialization_alias='customKind', description="(CUSTOM) What it is, e.g. 'contrast injector'")
    description: str | None = Field(default=None, description='(CUSTOM) A free-form description')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, settings: 'Iterable[SettingInput] | None'=None, custom_kind: 'str', description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtDetectorInput(BaseModel):
    """The fields DETECTOR reads. Published for codegen; the wire type is the flat CtComponentInput"""
    kind: Literal['DETECTOR'] = Field(default='DETECTOR')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the recording, e.g. 'tube-a'. Its settings name it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    detector_type: CtDetectorType | None = Field(validation_alias=AliasChoices('detector_type', 'detectorType'), serialization_alias='detectorType', default=None, description='(DETECTOR) How it turns X-rays into a signal')
    rows: int | None = Field(default=None, description='(DETECTOR) How many rows it has')
    pixel_size: Length | None = Field(validation_alias=AliasChoices('pixel_size', 'pixelSize'), serialization_alias='pixelSize', default=None, description='(DETECTOR) The physical pixel on the chip. Not the voxel size: that is an edge')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DETECTOR']"='DETECTOR', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, detector_type: 'CtDetectorType | None'=None, rows: 'int | None'=None, pixel_size: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtFilterInput(BaseModel):
    """The fields FILTER reads. Published for codegen; the wire type is the flat CtComponentInput"""
    kind: Literal['FILTER'] = Field(default='FILTER')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the recording, e.g. 'tube-a'. Its settings name it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    material: str | None = Field(default=None, description="(FILTER) What it is made of, e.g. 'Al' or 'Sn'")
    thickness: Length | None = Field(default=None, description="(FILTER) How thick it is, e.g. '0.6 mm'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['FILTER']"='FILTER', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, material: 'str | None'=None, thickness: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtGantryInput(BaseModel):
    """The fields GANTRY reads. Published for codegen; the wire type is the flat CtComponentInput"""
    kind: Literal['GANTRY'] = Field(default='GANTRY')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the recording, e.g. 'tube-a'. Its settings name it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    bore: Length | None = Field(default=None, description="(GANTRY) The opening's diameter, e.g. '70 cm'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['GANTRY']"='GANTRY', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, bore: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtInstrumentInput(BaseModel):
    """The fields CT reads. Published for codegen; the wire type is the flat RecordedWithInput"""
    kind: Literal['CT'] = Field(default='CT')
    ct: 'CtRecordingInput' = Field(description="(CT) The CT scanner's parts, and how it moved")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtScannerInput(BaseModel):
    """The fields SCANNER reads. Published for codegen; the wire type is the flat CtComponentInput"""
    kind: Literal['SCANNER'] = Field(default='SCANNER')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the recording, e.g. 'tube-a'. Its settings name it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SCANNER']"='SCANNER', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtTableInput(BaseModel):
    """The fields TABLE reads. Published for codegen; the wire type is the flat CtComponentInput"""
    kind: Literal['TABLE'] = Field(default='TABLE')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the recording, e.g. 'tube-a'. Its settings name it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['TABLE']"='TABLE', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtTubeInput(BaseModel):
    """The fields TUBE reads. Published for codegen; the wire type is the flat CtComponentInput"""
    kind: Literal['TUBE'] = Field(default='TUBE')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the recording, e.g. 'tube-a'. Its settings name it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    anode: str | None = Field(default=None, description="(TUBE) What its anode is made of, e.g. 'W'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['TUBE']"='TUBE', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, anode: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmInstrumentInput(BaseModel):
    """The fields EM reads. Published for codegen; the wire type is the flat RecordedWithInput"""
    kind: Literal['EM'] = Field(default='EM')
    em: 'EmRecordingInput' = Field(description="(EM) The electron microscope's parts")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})
    model_config = ConfigDict(frozen=True, extra='forbid')

class LightPathInstrumentInput(BaseModel):
    """The fields LIGHT_PATH reads. Published for codegen; the wire type is the flat RecordedWithInput"""
    kind: Literal['LIGHT_PATH'] = Field(default='LIGHT_PATH')
    light_path: 'LightPathInput' = Field(validation_alias=AliasChoices('light_path', 'lightPath'), serialization_alias='lightPath', description='(LIGHT_PATH) Every element the light could meet and every way it could go, for the whole dataset. A turret or wheel lists its `slots`. No element has a `config`')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrInstrumentInput(BaseModel):
    """The fields MR reads. Published for codegen; the wire type is the flat RecordedWithInput"""
    kind: Literal['MR'] = Field(default='MR')
    mr: 'MrRecordingInput' = Field(description='(MR) The scanner. Its pulses and echoes are in the `recording`, as holds and reads of its coils')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigAmplifierInput(BaseModel):
    """The fields AMPLIFIER reads. Published for codegen; the wire type is the flat RigComponentInput"""
    kind: Literal['AMPLIFIER'] = Field(default='AMPLIFIER')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the recording, e.g. 'headstage-1'")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name, e.g. 'MultiClamp 700B'")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['AMPLIFIER']"='AMPLIFIER', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigBathInput(BaseModel):
    """The fields BATH reads. Published for codegen; the wire type is the flat RigComponentInput"""
    kind: Literal['BATH'] = Field(default='BATH')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the recording, e.g. 'headstage-1'")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name, e.g. 'MultiClamp 700B'")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['BATH']"='BATH', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigCustomComponentInput(BaseModel):
    """The fields CUSTOM reads. Published for codegen; the wire type is the flat RigComponentInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the recording, e.g. 'headstage-1'")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name, e.g. 'MultiClamp 700B'")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    settings: tuple['SettingInput', ...] | None = Field(default=None, description='(CUSTOM) Its named settings, one value slot each')
    custom_kind: str = Field(validation_alias=AliasChoices('custom_kind', 'customKind'), serialization_alias='customKind', description="(CUSTOM) What it is, e.g. 'puffer'")
    description: str | None = Field(default=None, description='(CUSTOM) A free-form description')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, settings: 'Iterable[SettingInput] | None'=None, custom_kind: 'str', description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigDigitizerInput(BaseModel):
    """The fields DIGITIZER reads. Published for codegen; the wire type is the flat RigComponentInput"""
    kind: Literal['DIGITIZER'] = Field(default='DIGITIZER')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the recording, e.g. 'headstage-1'")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name, e.g. 'MultiClamp 700B'")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    bits: int | None = Field(default=None, description='(DIGITIZER) How many bits a sample has')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DIGITIZER']"='DIGITIZER', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, bits: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigElectrodeInput(BaseModel):
    """The fields ELECTRODE reads. Published for codegen; the wire type is the flat RigComponentInput"""
    kind: Literal['ELECTRODE'] = Field(default='ELECTRODE')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the recording, e.g. 'headstage-1'")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name, e.g. 'MultiClamp 700B'")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    electrode_type: RigElectrodeType | None = Field(validation_alias=AliasChoices('electrode_type', 'electrodeType'), serialization_alias='electrodeType', default=None, description='(ELECTRODE) What sort it is')
    resistance: ElectricalResistance | None = Field(default=None, description="(ELECTRODE) Its own resistance, before it touched a cell, e.g. '5 Mohm'")
    contacts: int | None = Field(default=None, description='(ELECTRODE) How many contacts it has')
    filling: str | None = Field(default=None, description='(ELECTRODE) The solution a pipette was filled with, as the lab names it')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ELECTRODE']"='ELECTRODE', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, electrode_type: 'RigElectrodeType | None'=None, resistance: 'ElectricalResistanceCoercible | None'=None, contacts: 'int | None'=None, filling: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigHeadstageInput(BaseModel):
    """The fields HEADSTAGE reads. Published for codegen; the wire type is the flat RigComponentInput"""
    kind: Literal['HEADSTAGE'] = Field(default='HEADSTAGE')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the recording, e.g. 'headstage-1'")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name, e.g. 'MultiClamp 700B'")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['HEADSTAGE']"='HEADSTAGE', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigInstrumentInput(BaseModel):
    """The fields RIG reads. Published for codegen; the wire type is the flat RecordedWithInput"""
    kind: Literal['RIG'] = Field(default='RIG')
    rig: 'RigRecordingInput' = Field(description="(RIG) The electrophysiology rig's parts")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigStimulatorInput(BaseModel):
    """The fields STIMULATOR reads. Published for codegen; the wire type is the flat RigComponentInput"""
    kind: Literal['STIMULATOR'] = Field(default='STIMULATOR')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the recording, e.g. 'headstage-1'")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name, e.g. 'MultiClamp 700B'")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['STIMULATOR']"='STIMULATOR', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
CtComponentInput = Annotated[CtCustomComponentInput | CtDetectorInput | CtFilterInput | CtGantryInput | CtScannerInput | CtTableInput | CtTubeInput, Field(discriminator='kind')]

class CtHardwareInput(BaseModel):
    """A CT scanner in typed parts and their wiring"""
    components: tuple[CtComponentInput, ...]
    connections: Annotated[tuple['DeviceConnectionInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    groups: Annotated[tuple['DeviceComponentGroupInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, components: 'Iterable[CtComponentInput]', connections: 'Iterable[DeviceConnectionInput] | None'=None, groups: 'Iterable[DeviceComponentGroupInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtRecordingInput(BaseModel):
    """The CT scanner a dataset was recorded with. How it was set -- tube voltage, tilt, pitch -- is in the `recording`, and so is how the volume was calculated"""
    hardware: CtHardwareInput
    acquisition: CtAcquisitionKind | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmRecordingInput(BaseModel):
    """The electron microscope a dataset was recorded with. How it was set -- voltage, defocus, tilt, which aperture was in -- is in the `recording`, and what the specimen was is said by what `measures` the dataset"""
    hardware: EmHardwareInput
    mode: EmMode | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrRecordingInput(BaseModel):
    """The MR scanner a dataset was recorded with. What it played is in the `recording`: a pulse is a HOLD of the transmit coil, an echo a READ of the receive coil, a repetition a LOOP, and a RECONSTRUCTION is around what the image was calculated from"""
    hardware: MrHardwareInput
    model_config = ConfigDict(frozen=True, extra='forbid')
RecordedWithInput = Annotated[CtInstrumentInput | EmInstrumentInput | LightPathInstrumentInput | MrInstrumentInput | RigInstrumentInput, Field(discriminator='kind')]
RigComponentInput = Annotated[RigAmplifierInput | RigBathInput | RigCustomComponentInput | RigDigitizerInput | RigElectrodeInput | RigHeadstageInput | RigStimulatorInput, Field(discriminator='kind')]

class RigHardwareInput(BaseModel):
    """An electrophysiology rig in typed parts and their wiring"""
    components: tuple[RigComponentInput, ...]
    connections: Annotated[tuple[DeviceConnectionInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    groups: Annotated[tuple[DeviceComponentGroupInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, components: 'Iterable[RigComponentInput]', connections: 'Iterable[DeviceConnectionInput] | None'=None, groups: 'Iterable[DeviceComponentGroupInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigRecordingInput(BaseModel):
    """The electrophysiology rig a dataset was recorded with. How it was set -- clamp, holding level, bath temperature -- is in the `recording`"""
    hardware: RigHardwareInput
    model_config = ConfigDict(frozen=True, extra='forbid')
CtCustomComponentInput.model_rebuild()
CtDetectorInput.model_rebuild()
CtFilterInput.model_rebuild()
CtGantryInput.model_rebuild()
CtHardwareInput.model_rebuild()
CtInstrumentInput.model_rebuild()
CtScannerInput.model_rebuild()
CtTableInput.model_rebuild()
CtTubeInput.model_rebuild()
EmInstrumentInput.model_rebuild()
LightPathInstrumentInput.model_rebuild()
MrInstrumentInput.model_rebuild()
RigAmplifierInput.model_rebuild()
RigBathInput.model_rebuild()
RigCustomComponentInput.model_rebuild()
RigDigitizerInput.model_rebuild()
RigElectrodeInput.model_rebuild()
RigHeadstageInput.model_rebuild()
RigInstrumentInput.model_rebuild()
RigStimulatorInput.model_rebuild()
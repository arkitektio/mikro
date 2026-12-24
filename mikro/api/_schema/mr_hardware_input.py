from collections.abc import Iterable
from kanne.scalars import GenericQuantity, GenericQuantityCoercible, Length, LengthCoercible, MagneticFluxDensity, MagneticFluxDensityCoercible
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import GraphQLDefault, _signature_only
from .device_component_group_input import DeviceComponentGroupInput
from .device_connection_input import DeviceConnectionInput
from .enums import MrCoilType, MrNucleus
from .nominal_basis_input import NominalBasisInput
from .setting_input import SettingInput

class MrCoilInput(BaseModel):
    """The fields a COIL part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['COIL'] = Field(default='COIL')
    basis: tuple['NominalBasisInput', ...] | None = None
    id: ID
    label: str | None = None
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    coil_type: MrCoilType | None = Field(validation_alias=AliasChoices('coil_type', 'coilType'), serialization_alias='coilType', default=None)
    transmits: bool | None = None
    receives: bool | None = None
    channels: int | None = None
    nuclei: Annotated[tuple[MrNucleus, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['COIL']"='COIL', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, coil_type: 'MrCoilType | None'=None, transmits: 'bool | None'=None, receives: 'bool | None'=None, channels: 'int | None'=None, nuclei: 'Iterable[MrNucleus] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrCustomComponentInput(BaseModel):
    """The fields a CUSTOM part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
    basis: tuple['NominalBasisInput', ...] | None = None
    id: ID
    label: str | None = None
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    settings: Annotated[tuple['SettingInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    custom_kind: str = Field(validation_alias=AliasChoices('custom_kind', 'customKind'), serialization_alias='customKind')
    description: str | None = None

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, settings: 'Iterable[SettingInput] | None'=None, custom_kind: 'str', description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrGradientInput(BaseModel):
    """The fields a GRADIENT part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['GRADIENT'] = Field(default='GRADIENT')
    basis: tuple['NominalBasisInput', ...] | None = None
    id: ID
    label: str | None = None
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    max_amplitude: GenericQuantity | None = Field(validation_alias=AliasChoices('max_amplitude', 'maxAmplitude'), serialization_alias='maxAmplitude', default=None)
    max_slew_rate: GenericQuantity | None = Field(validation_alias=AliasChoices('max_slew_rate', 'maxSlewRate'), serialization_alias='maxSlewRate', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['GRADIENT']"='GRADIENT', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, max_amplitude: 'GenericQuantityCoercible | None'=None, max_slew_rate: 'GenericQuantityCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrMagnetInput(BaseModel):
    """The fields a MAGNET part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['MAGNET'] = Field(default='MAGNET')
    basis: tuple['NominalBasisInput', ...] | None = None
    id: ID
    label: str | None = None
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    field_strength: MagneticFluxDensity | None = Field(validation_alias=AliasChoices('field_strength', 'fieldStrength'), serialization_alias='fieldStrength', default=None)
    bore: Length | None = None

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MAGNET']"='MAGNET', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, field_strength: 'MagneticFluxDensityCoercible | None'=None, bore: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrScannerInput(BaseModel):
    """The fields a SCANNER part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['SCANNER'] = Field(default='SCANNER')
    basis: tuple['NominalBasisInput', ...] | None = None
    id: ID
    label: str | None = None
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SCANNER']"='SCANNER', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrShimInput(BaseModel):
    """The fields a SHIM part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['SHIM'] = Field(default='SHIM')
    basis: tuple['NominalBasisInput', ...] | None = None
    id: ID
    label: str | None = None
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SHIM']"='SHIM', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrTableInput(BaseModel):
    """The fields a TABLE part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['TABLE'] = Field(default='TABLE')
    basis: tuple['NominalBasisInput', ...] | None = None
    id: ID
    label: str | None = None
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['TABLE']"='TABLE', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
MrComponentInput = Annotated[MrCoilInput | MrCustomComponentInput | MrGradientInput | MrMagnetInput | MrScannerInput | MrShimInput | MrTableInput, Field(discriminator='kind')]

class MrHardwareInput(BaseModel):
    """An MR scanner in typed parts: what can act on the spins and what can hear them. Stored once by its content. Keep to the hardware's identity -- the coil used and the software version belong in the state, or every series makes a new instrument"""
    components: tuple[MrComponentInput, ...]
    connections: Annotated[tuple[DeviceConnectionInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    groups: Annotated[tuple[DeviceComponentGroupInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, components: 'Iterable[MrComponentInput]', connections: 'Iterable[DeviceConnectionInput] | None'=None, groups: 'Iterable[DeviceComponentGroupInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
MrCoilInput.model_rebuild()
MrCustomComponentInput.model_rebuild()
MrGradientInput.model_rebuild()
MrMagnetInput.model_rebuild()
MrScannerInput.model_rebuild()
MrShimInput.model_rebuild()
MrTableInput.model_rebuild()
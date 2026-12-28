from collections.abc import Iterable
from kanne.scalars import GenericQuantity, GenericQuantityCoercible, Length, LengthCoercible, MagneticFluxDensity, MagneticFluxDensityCoercible
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .device_component_group_input import DeviceComponentGroupInput
from .device_connection_input import DeviceConnectionInput
from .documents import _fragment_EmHardware, _fragment_Instrument, _fragment_MrHardware
from .enums import MrCoilType, MrNucleus
from .instrument import Instrument
from .setting_input import SettingInput

class MrCoilInput(_DeferredModel):
    """The fields a COIL part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['COIL'] = Field(default='COIL')
    id: ID
    label: str | None = None
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    coil_type: MrCoilType | None = Field(validation_alias=AliasChoices('coil_type', 'coilType'), serialization_alias='coilType', default=None)
    transmits: bool | None = None
    receives: bool | None = None
    channels: int | None = None
    nuclei: Annotated[tuple[MrNucleus, ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = None
    'Default: []'

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['COIL']"='COIL', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, coil_type: 'MrCoilType | None'=None, transmits: 'bool | None'=None, receives: 'bool | None'=None, channels: 'int | None'=None, nuclei: 'Iterable[MrNucleus]'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrCustomComponentInput(_DeferredModel):
    """The fields a CUSTOM part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
    id: ID
    label: str | None = None
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)
    settings: Annotated[tuple['SettingInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = None
    'Default: []'
    custom_kind: str = Field(validation_alias=AliasChoices('custom_kind', 'customKind'), serialization_alias='customKind')
    description: str | None = None

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, settings: 'Iterable[SettingInput]'=..., custom_kind: 'str', description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrGradientInput(_DeferredModel):
    """The fields a GRADIENT part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['GRADIENT'] = Field(default='GRADIENT')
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
    def __init__(self, *, kind: "Literal['GRADIENT']"='GRADIENT', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, max_amplitude: 'GenericQuantityCoercible | None'=None, max_slew_rate: 'GenericQuantityCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrMagnetInput(_DeferredModel):
    """The fields a MAGNET part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['MAGNET'] = Field(default='MAGNET')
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
    def __init__(self, *, kind: "Literal['MAGNET']"='MAGNET', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, field_strength: 'MagneticFluxDensityCoercible | None'=None, bore: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrScannerInput(_DeferredModel):
    """The fields a SCANNER part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['SCANNER'] = Field(default='SCANNER')
    id: ID
    label: str | None = None
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SCANNER']"='SCANNER', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
MrComponentInput = Annotated[MrCoilInput | MrCustomComponentInput | MrGradientInput | MrMagnetInput | MrScannerInput, Field(discriminator='kind')]

class MrHardwareInput(_DeferredModel):
    """An MR scanner in typed parts: what can act on the spins and what can hear them. Stored once by its content. Keep to the hardware's identity -- the coil used and the software version belong in the state, or every series makes a new instrument"""
    components: tuple[MrComponentInput, ...]
    connections: Annotated[tuple[DeviceConnectionInput, ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = None
    'Default: []'
    groups: Annotated[tuple[DeviceComponentGroupInput, ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, components: 'Iterable[MrComponentInput]', connections: 'Iterable[DeviceConnectionInput]'=..., groups: 'Iterable[DeviceComponentGroupInput]'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EnsureMrInstrumentMutation(_DeferredModel):
    """No documentation found for this operation."""
    ensure_mr_instrument: Instrument = Field(alias='ensureMrInstrument')
    "Store an MR scanner in typed parts -- magnet, gradients, coils, or CUSTOM -- by its content: the existing one when the same hardware was stored before. Name it from an mr state by its `ref`, and its parts from the pulse train's steps"

    class Arguments(_DeferredModel):
        input: MrHardwareInput

    class Meta:
        document = '\n\n'.join((_fragment_EmHardware, _fragment_MrHardware, _fragment_Instrument, 'mutation EnsureMrInstrument($input: MrHardwareInput!) {\n  ensureMrInstrument(input: $input) {\n    ...Instrument\n    __typename\n  }\n}'))
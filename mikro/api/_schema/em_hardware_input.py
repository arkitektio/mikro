from collections.abc import Iterable
from kanne.scalars import Angle, AngleCoercible, GenericQuantity, GenericQuantityCoercible, Length, LengthCoercible
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import GraphQLDefault, _signature_only
from .device_component_group_input import DeviceComponentGroupInput
from .device_connection_input import DeviceConnectionInput
from .enums import DetectorMode, EmAberration, EmDetectorType, EmEmitterType, EmLensRole
from .nominal_basis_input import NominalBasisInput
from .setting_input import SettingInput

class EmApertureInput(BaseModel):
    """The fields APERTURE reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['APERTURE'] = Field(default='APERTURE')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    diameter: Length | None = Field(default=None, description="(APERTURE) The hole's diameter, e.g. '70 um'. Each hole of a strip is a part, and the strip a group")
    role: EmLensRole | None = Field(default=None, description='(LENS, APERTURE, CORRECTOR) Where in the column it acts: an aperture by the lens it belongs to, a corrector by CONDENSER for the probe and OBJECTIVE for the image')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['APERTURE']"='APERTURE', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, diameter: 'LengthCoercible | None'=None, role: 'EmLensRole | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmCorrectorInput(BaseModel):
    """The fields CORRECTOR reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['CORRECTOR'] = Field(default='CORRECTOR')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    corrects: tuple[EmAberration, ...] | None = Field(default=None, description='(CORRECTOR) What it takes away. Empty: not stated')
    role: EmLensRole | None = Field(default=None, description='(LENS, APERTURE, CORRECTOR) Where in the column it acts: an aperture by the lens it belongs to, a corrector by CONDENSER for the probe and OBJECTIVE for the image')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CORRECTOR']"='CORRECTOR', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, corrects: 'Iterable[EmAberration] | None'=None, role: 'EmLensRole | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmCustomComponentInput(BaseModel):
    """The fields CUSTOM reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    settings: tuple['SettingInput', ...] | None = Field(default=None, description='(CUSTOM) Its named settings, one value slot each')
    custom_kind: str = Field(validation_alias=AliasChoices('custom_kind', 'customKind'), serialization_alias='customKind', description="(CUSTOM) What it is, e.g. 'gas injector' or 'beam blanker'")
    description: str | None = Field(default=None, description='(CUSTOM) A free-form description')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, settings: 'Iterable[SettingInput] | None'=None, custom_kind: 'str', description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmDetectorInput(BaseModel):
    """The fields DETECTOR reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['DETECTOR'] = Field(default='DETECTOR')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    detector_type: EmDetectorType | None = Field(validation_alias=AliasChoices('detector_type', 'detectorType'), serialization_alias='detectorType', default=None, description='(DETECTOR) How it turns a hit into a signal')
    pixel_size: Length | None = Field(validation_alias=AliasChoices('pixel_size', 'pixelSize'), serialization_alias='pixelSize', default=None, description="(DETECTOR) The physical pixel on the chip, e.g. '5 um'. Not the image's pixel size: that is an edge")
    modes: tuple[DetectorMode, ...] | None = Field(default=None, description='(DETECTOR) The modes it can work in. One: it can only ever work in that. Empty: not stated')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DETECTOR']"='DETECTOR', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, detector_type: 'EmDetectorType | None'=None, pixel_size: 'LengthCoercible | None'=None, modes: 'Iterable[DetectorMode] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmEnergyFilterInput(BaseModel):
    """The fields ENERGY_FILTER reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['ENERGY_FILTER'] = Field(default='ENERGY_FILTER')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    in_column: bool | None = Field(validation_alias=AliasChoices('in_column', 'inColumn'), serialization_alias='inColumn', default=None, description='(ENERGY_FILTER) Whether it sits in the column (an omega filter) or behind it. Null: not stated')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ENERGY_FILTER']"='ENERGY_FILTER', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, in_column: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmIonColumnInput(BaseModel):
    """The fields ION_COLUMN reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['ION_COLUMN'] = Field(default='ION_COLUMN')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    species: str | None = Field(default=None, description="(ION_COLUMN) The ions it shoots, e.g. 'Ga'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ION_COLUMN']"='ION_COLUMN', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, species: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmLensInput(BaseModel):
    """The fields LENS reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['LENS'] = Field(default='LENS')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    role: EmLensRole | None = Field(default=None, description='(LENS, APERTURE, CORRECTOR) Where in the column it acts: an aperture by the lens it belongs to, a corrector by CONDENSER for the probe and OBJECTIVE for the image')
    spherical_aberration: Length | None = Field(validation_alias=AliasChoices('spherical_aberration', 'sphericalAberration'), serialization_alias='sphericalAberration', default=None, description="(LENS) Its Cs, e.g. '2.7 mm'")
    chromatic_aberration: Length | None = Field(validation_alias=AliasChoices('chromatic_aberration', 'chromaticAberration'), serialization_alias='chromaticAberration', default=None, description="(LENS) Its Cc, e.g. '2.7 mm'")
    focal_length: Length | None = Field(validation_alias=AliasChoices('focal_length', 'focalLength'), serialization_alias='focalLength', default=None, description='(LENS) Its focal length')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LENS']"='LENS', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, role: 'EmLensRole | None'=None, spherical_aberration: 'LengthCoercible | None'=None, chromatic_aberration: 'LengthCoercible | None'=None, focal_length: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmMicroscopeInput(BaseModel):
    """The fields MICROSCOPE reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['MICROSCOPE'] = Field(default='MICROSCOPE')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MICROSCOPE']"='MICROSCOPE', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmMonochromatorInput(BaseModel):
    """The fields MONOCHROMATOR reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['MONOCHROMATOR'] = Field(default='MONOCHROMATOR')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    energy_spread: GenericQuantity | None = Field(validation_alias=AliasChoices('energy_spread', 'energySpread'), serialization_alias='energySpread', default=None, description="(SOURCE, MONOCHROMATOR) The spread of the energies it lets out, e.g. '0.7 eV'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MONOCHROMATOR']"='MONOCHROMATOR', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, energy_spread: 'GenericQuantityCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmPhasePlateInput(BaseModel):
    """The fields PHASE_PLATE reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['PHASE_PLATE'] = Field(default='PHASE_PLATE')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PHASE_PLATE']"='PHASE_PLATE', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmSourceInput(BaseModel):
    """The fields SOURCE reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['SOURCE'] = Field(default='SOURCE')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    emitter: EmEmitterType | None = Field(default=None, description='(SOURCE) How it frees its electrons')
    material: str | None = Field(default=None, description="(SOURCE) What it is made of, e.g. 'LaB6'")
    energy_spread: GenericQuantity | None = Field(validation_alias=AliasChoices('energy_spread', 'energySpread'), serialization_alias='energySpread', default=None, description="(SOURCE, MONOCHROMATOR) The spread of the energies it lets out, e.g. '0.7 eV'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SOURCE']"='SOURCE', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, emitter: 'EmEmitterType | None'=None, material: 'str | None'=None, energy_spread: 'GenericQuantityCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmStageInput(BaseModel):
    """The fields STAGE reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['STAGE'] = Field(default='STAGE')
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of what it is, is known. What it does not name, the part or its maker says')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    max_tilt: Angle | None = Field(validation_alias=AliasChoices('max_tilt', 'maxTilt'), serialization_alias='maxTilt', default=None, description="(STAGE) How far it tilts, e.g. '70 deg'")
    cryo: bool | None = Field(default=None, description='(STAGE) Whether it keeps the specimen cold. Null: not stated')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['STAGE']"='STAGE', basis: 'Iterable[NominalBasisInput] | None'=None, id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, max_tilt: 'AngleCoercible | None'=None, cryo: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
EmComponentInput = Annotated[EmApertureInput | EmCorrectorInput | EmCustomComponentInput | EmDetectorInput | EmEnergyFilterInput | EmIonColumnInput | EmLensInput | EmMicroscopeInput | EmMonochromatorInput | EmPhasePlateInput | EmSourceInput | EmStageInput, Field(discriminator='kind')]

class EmHardwareInput(BaseModel):
    """An electron microscope in typed parts: what makes the beam, shapes it, filters it and detects it. Stored once by its content. Keep to the hardware's identity -- voltage, defocus and the detector used belong in the state, or every session makes a new instrument"""
    components: tuple[EmComponentInput, ...]
    connections: Annotated[tuple[DeviceConnectionInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    groups: Annotated[tuple[DeviceComponentGroupInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, components: 'Iterable[EmComponentInput]', connections: 'Iterable[DeviceConnectionInput] | None'=None, groups: 'Iterable[DeviceComponentGroupInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
EmApertureInput.model_rebuild()
EmCorrectorInput.model_rebuild()
EmCustomComponentInput.model_rebuild()
EmDetectorInput.model_rebuild()
EmEnergyFilterInput.model_rebuild()
EmIonColumnInput.model_rebuild()
EmLensInput.model_rebuild()
EmMicroscopeInput.model_rebuild()
EmMonochromatorInput.model_rebuild()
EmPhasePlateInput.model_rebuild()
EmSourceInput.model_rebuild()
EmStageInput.model_rebuild()
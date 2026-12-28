from collections.abc import Iterable
from kanne.scalars import Angle, AngleCoercible, Duration, DurationCoercible, ElectricalResistance, ElectricalResistanceCoercible, Frequency, FrequencyCoercible, GenericQuantity, GenericQuantityCoercible, Length, LengthCoercible, MagneticFluxDensity, MagneticFluxDensityCoercible
from mikro.scalars import LengthRange
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .enums import Aberration, CoilType, ColumnPosition, DetectorMode, DetectorType, ElectrodeType, EmitterType, MrNucleus, PathElementSubkind
from .nominal_basis_input import NominalBasisInput
from .part_identifier_input import PartIdentifierInput
from .pose3_d_input import Pose3DInput
from .setting_input import SettingInput
from .spectrum_input import SpectrumInput

class AmplifierInput(_DeferredModel):
    """The fields AMPLIFIER reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['AMPLIFIER'] = Field(default='AMPLIFIER')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['AMPLIFIER']"='AMPLIFIER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ApertureInput(_DeferredModel):
    """The fields APERTURE reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['APERTURE'] = Field(default='APERTURE')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'ApertureNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['APERTURE']"='APERTURE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'ApertureNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BathInput(_DeferredModel):
    """The fields BATH reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['BATH'] = Field(default='BATH')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    holds: tuple[ID, ...] | None = Field(default=None, description='(STAGE, BATH, GANTRY, CUSTOM) The ids of what is on or in it: the sample on a stage or in a bath, the tube and the detector on a gantry. It needs no edge to them')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['BATH']"='BATH', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, holds: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BeamSplitterInput(_DeferredModel):
    """The fields BEAM_SPLITTER reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['BEAM_SPLITTER'] = Field(default='BEAM_SPLITTER')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'SplitterNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['BEAM_SPLITTER']"='BEAM_SPLITTER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'SplitterNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CameraInput(_DeferredModel):
    """The fields CAMERA reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['CAMERA'] = Field(default='CAMERA')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'CameraNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CAMERA']"='CAMERA', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'CameraNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChangerInput(_DeferredModel):
    """The fields CHANGER reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['CHANGER'] = Field(default='CHANGER')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    slots: tuple['InstrumentSlotInput', ...] | None = Field(default=None, description='(CHANGER) Every slot that was used. Edges name the changer, which stands for what it had in the beam; which slot, when, is in the `recording`')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CHANGER']"='CHANGER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, slots: 'Iterable[InstrumentSlotInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CoilInput(_DeferredModel):
    """The fields COIL reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['COIL'] = Field(default='COIL')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'CoilNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['COIL']"='COIL', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'CoilNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ConsoleInput(_DeferredModel):
    """The fields CONSOLE reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['CONSOLE'] = Field(default='CONSOLE')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CONSOLE']"='CONSOLE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CorrectorInput(_DeferredModel):
    """The fields CORRECTOR reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['CORRECTOR'] = Field(default='CORRECTOR')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'CorrectorNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CORRECTOR']"='CORRECTOR', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'CorrectorNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CustomInput(_DeferredModel):
    """The fields CUSTOM reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    holds: tuple[ID, ...] | None = Field(default=None, description='(STAGE, BATH, GANTRY, CUSTOM) The ids of what is on or in it: the sample on a stage or in a bath, the tube and the detector on a gantry. It needs no edge to them')
    custom_kind: str = Field(validation_alias=AliasChoices('custom_kind', 'customKind'), serialization_alias='customKind', description="(CUSTOM) What it is, e.g. 'gas injector' or 'treadmill'")
    description: str | None = Field(default=None, description='(CUSTOM) What it does, in your own words')
    nominal: 'CustomNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, holds: 'Iterable[IDCoercible] | None'=None, custom_kind: 'str', description: 'str | None'=None, nominal: 'CustomNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DetectorInput(_DeferredModel):
    """The fields DETECTOR reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['DETECTOR'] = Field(default='DETECTOR')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'DetectorNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DETECTOR']"='DETECTOR', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'DetectorNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DigitizerInput(_DeferredModel):
    """The fields DIGITIZER reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['DIGITIZER'] = Field(default='DIGITIZER')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'DigitizerNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DIGITIZER']"='DIGITIZER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'DigitizerNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DisperserInput(_DeferredModel):
    """The fields DISPERSER reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['DISPERSER'] = Field(default='DISPERSER')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'DisperserNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DISPERSER']"='DISPERSER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'DisperserNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ElectrodeInput(_DeferredModel):
    """The fields ELECTRODE reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['ELECTRODE'] = Field(default='ELECTRODE')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'ElectrodeNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ELECTRODE']"='ELECTRODE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'ElectrodeNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ElectronLensInput(_DeferredModel):
    """The fields ELECTRON_LENS reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['ELECTRON_LENS'] = Field(default='ELECTRON_LENS')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'ElectronLensNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ELECTRON_LENS']"='ELECTRON_LENS', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'ElectronLensNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ElectronSourceInput(_DeferredModel):
    """The fields ELECTRON_SOURCE reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['ELECTRON_SOURCE'] = Field(default='ELECTRON_SOURCE')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'ElectronSourceNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ELECTRON_SOURCE']"='ELECTRON_SOURCE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'ElectronSourceNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EnergyFilterInput(_DeferredModel):
    """The fields ENERGY_FILTER reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['ENERGY_FILTER'] = Field(default='ENERGY_FILTER')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'EnergyFilterNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ENERGY_FILTER']"='ENERGY_FILTER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'EnergyFilterNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FilterInput(_DeferredModel):
    """The fields FILTER reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['FILTER'] = Field(default='FILTER')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'FilterNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['FILTER']"='FILTER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'FilterNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GantryInput(_DeferredModel):
    """The fields GANTRY reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['GANTRY'] = Field(default='GANTRY')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    holds: tuple[ID, ...] | None = Field(default=None, description='(STAGE, BATH, GANTRY, CUSTOM) The ids of what is on or in it: the sample on a stage or in a bath, the tube and the detector on a gantry. It needs no edge to them')
    nominal: 'GantryNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['GANTRY']"='GANTRY', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, holds: 'Iterable[IDCoercible] | None'=None, nominal: 'GantryNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GradientInput(_DeferredModel):
    """The fields GRADIENT reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['GRADIENT'] = Field(default='GRADIENT')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'GradientNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['GRADIENT']"='GRADIENT', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'GradientNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class HeadstageInput(_DeferredModel):
    """The fields HEADSTAGE reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['HEADSTAGE'] = Field(default='HEADSTAGE')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['HEADSTAGE']"='HEADSTAGE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class IonColumnInput(_DeferredModel):
    """The fields ION_COLUMN reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['ION_COLUMN'] = Field(default='ION_COLUMN')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'IonColumnNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ION_COLUMN']"='ION_COLUMN', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'IonColumnNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LampInput(_DeferredModel):
    """The fields LAMP reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['LAMP'] = Field(default='LAMP')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'SourceNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LAMP']"='LAMP', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'SourceNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LaserInput(_DeferredModel):
    """The fields LASER reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['LASER'] = Field(default='LASER')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'SourceNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LASER']"='LASER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'SourceNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensInput(_DeferredModel):
    """The fields LENS reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['LENS'] = Field(default='LENS')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'LensNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LENS']"='LENS', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'LensNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MagnetInput(_DeferredModel):
    """The fields MAGNET reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['MAGNET'] = Field(default='MAGNET')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'MagnetNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MAGNET']"='MAGNET', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'MagnetNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MirrorInput(_DeferredModel):
    """The fields MIRROR reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['MIRROR'] = Field(default='MIRROR')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MIRROR']"='MIRROR', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ModulatorInput(_DeferredModel):
    """The fields MODULATOR reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['MODULATOR'] = Field(default='MODULATOR')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    subkind: PathElementSubkind | None = Field(default=None, description='(MODULATOR) What sort of it; null when not stated')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MODULATOR']"='MODULATOR', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, subkind: 'PathElementSubkind | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MonochromatorInput(_DeferredModel):
    """The fields MONOCHROMATOR reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['MONOCHROMATOR'] = Field(default='MONOCHROMATOR')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'MonochromatorNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MONOCHROMATOR']"='MONOCHROMATOR', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'MonochromatorNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ObjectiveInput(_DeferredModel):
    """The fields OBJECTIVE reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['OBJECTIVE'] = Field(default='OBJECTIVE')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'ObjectiveNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['OBJECTIVE']"='OBJECTIVE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'ObjectiveNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasePlateInput(_DeferredModel):
    """The fields PHASE_PLATE reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['PHASE_PLATE'] = Field(default='PHASE_PLATE')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'PhasePlateNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PHASE_PLATE']"='PHASE_PLATE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'PhasePlateNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PinholeInput(_DeferredModel):
    """The fields PINHOLE reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['PINHOLE'] = Field(default='PINHOLE')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PINHOLE']"='PINHOLE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PolarizerInput(_DeferredModel):
    """The fields POLARIZER reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['POLARIZER'] = Field(default='POLARIZER')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['POLARIZER']"='POLARIZER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SampleInput(_DeferredModel):
    """The fields SAMPLE reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['SAMPLE'] = Field(default='SAMPLE')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SAMPLE']"='SAMPLE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScannerInput(_DeferredModel):
    """The fields SCANNER reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['SCANNER'] = Field(default='SCANNER')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SCANNER']"='SCANNER', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ShimInput(_DeferredModel):
    """The fields SHIM reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['SHIM'] = Field(default='SHIM')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SHIM']"='SHIM', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StageInput(_DeferredModel):
    """The fields STAGE reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['STAGE'] = Field(default='STAGE')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    holds: tuple[ID, ...] | None = Field(default=None, description='(STAGE, BATH, GANTRY, CUSTOM) The ids of what is on or in it: the sample on a stage or in a bath, the tube and the detector on a gantry. It needs no edge to them')
    nominal: 'StageNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['STAGE']"='STAGE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, holds: 'Iterable[IDCoercible] | None'=None, nominal: 'StageNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StimulatorInput(_DeferredModel):
    """The fields STIMULATOR reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['STIMULATOR'] = Field(default='STIMULATOR')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['STIMULATOR']"='STIMULATOR', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class WaveplateInput(_DeferredModel):
    """The fields WAVEPLATE reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['WAVEPLATE'] = Field(default='WAVEPLATE')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'WaveplateNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['WAVEPLATE']"='WAVEPLATE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'WaveplateNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class XrayTubeInput(_DeferredModel):
    """The fields XRAY_TUBE reads. Published for codegen; the wire type is the flat InstrumentElementInput"""
    kind: Literal['XRAY_TUBE'] = Field(default='XRAY_TUBE')
    id: ID = Field(description="Its id in the instrument, e.g. 'objective' or 'head-coil'. Edges and the `recording` name it by this")
    label: str | None = Field(default=None, description='Its display name')
    behaviour: str | None = Field(default=None, description="The vendor's own kind, prefixed: 'nikon/filter-turret'")
    identifiers: Annotated[tuple['PartIdentifierInput', ...] | None, GraphQLDefault('[]'), BeforeValidator(_not_null)] = Field(default=None, description='Which part it is, as far as the file says. The same part in another instrument is found by them')
    'Which part it is, as far as the file says. The same part in another instrument is found by them\nDefault: []'
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    pose: 'Pose3DInput | None' = Field(default=None, description="Where it sat, in the instrument's frame")
    nominal: 'XrayTubeNominalInput | None' = Field(default=None, description='What it is sold as. Goes to its part when an identifier names one (PRODUCT before UNIT), and stays on the instrument otherwise')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['XRAY_TUBE']"='XRAY_TUBE', id: 'IDCoercible', label: 'str | None'=None, behaviour: 'str | None'=None, identifiers: 'Iterable[PartIdentifierInput]'=..., manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, pose: 'Pose3DInput | None'=None, nominal: 'XrayTubeNominalInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ApertureNominalInput(_DeferredModel):
    """What APERTURE is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    diameter: Length | None = Field(default=None, description="The diameter of an aperture's hole")
    column: ColumnPosition | None = Field(default=None, description='Where in an electron column it acts, or for an aperture: which lens it belongs to')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, diameter: 'LengthCoercible | None'=None, column: 'ColumnPosition | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CameraNominalInput(_DeferredModel):
    """What CAMERA is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    pixel_size: Length | None = Field(validation_alias=AliasChoices('pixel_size', 'pixelSize'), serialization_alias='pixelSize', default=None, description="A camera's or detector's physical pixel, unbinned")
    width: int | None = Field(default=None, description='Pixels across')
    height: int | None = Field(default=None, description='Pixels down')
    modes: tuple[DetectorMode, ...] | None = Field(default=None, description='The modes a detector or camera can work in. One: it can only ever work in that')
    detector_type: DetectorType | None = Field(validation_alias=AliasChoices('detector_type', 'detectorType'), serialization_alias='detectorType', default=None, description='How a detector or camera turns what hits it into a signal')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, pixel_size: 'LengthCoercible | None'=None, width: 'int | None'=None, height: 'int | None'=None, modes: 'Iterable[DetectorMode] | None'=None, detector_type: 'DetectorType | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CoilNominalInput(_DeferredModel):
    """What COIL is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    coil_type: CoilType | None = Field(validation_alias=AliasChoices('coil_type', 'coilType'), serialization_alias='coilType', default=None, description='How a coil is built')
    transmits: bool | None = Field(default=None, description='Whether a coil sends pulses. Null: not stated')
    receives: bool | None = Field(default=None, description='Whether a coil hears echoes. Null: not stated')
    channels: int | None = Field(default=None, description='How many channels a coil receives with')
    nuclei: tuple[MrNucleus, ...] | None = Field(default=None, description='The nuclei a coil is tuned to')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, coil_type: 'CoilType | None'=None, transmits: 'bool | None'=None, receives: 'bool | None'=None, channels: 'int | None'=None, nuclei: 'Iterable[MrNucleus] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CorrectorNominalInput(_DeferredModel):
    """What CORRECTOR is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    corrects: tuple[Aberration, ...] | None = Field(default=None, description='What a corrector takes away')
    column: ColumnPosition | None = Field(default=None, description='Where in an electron column it acts, or for an aperture: which lens it belongs to')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, corrects: 'Iterable[Aberration] | None'=None, column: 'ColumnPosition | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CustomNominalInput(_DeferredModel):
    """What CUSTOM is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    specs: tuple['SettingInput', ...] | None = Field(default=None, description="What a CUSTOM part is sold as, under the maker's own names")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, specs: 'Iterable[SettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DetectorNominalInput(_DeferredModel):
    """What DETECTOR is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    elements: int | None = Field(default=None, description='How many detectors are read as this one: 32 for an Airyscan')
    modes: tuple[DetectorMode, ...] | None = Field(default=None, description='The modes a detector or camera can work in. One: it can only ever work in that')
    detector_type: DetectorType | None = Field(validation_alias=AliasChoices('detector_type', 'detectorType'), serialization_alias='detectorType', default=None, description='How a detector or camera turns what hits it into a signal')
    pixel_size: Length | None = Field(validation_alias=AliasChoices('pixel_size', 'pixelSize'), serialization_alias='pixelSize', default=None, description="A camera's or detector's physical pixel, unbinned")
    rows: int | None = Field(default=None, description="How many rows of pixels a CT scanner's detector has")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, elements: 'int | None'=None, modes: 'Iterable[DetectorMode] | None'=None, detector_type: 'DetectorType | None'=None, pixel_size: 'LengthCoercible | None'=None, rows: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DigitizerNominalInput(_DeferredModel):
    """What DIGITIZER is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    bits: int | None = Field(default=None, description='How finely a digitizer reads, e.g. 16')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, bits: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DisperserNominalInput(_DeferredModel):
    """What DISPERSER is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    line_spacing: Length | None = Field(validation_alias=AliasChoices('line_spacing', 'lineSpacing'), serialization_alias='lineSpacing', default=None, description='From one line of a grating to the next')
    free_spectral_range: Frequency | None = Field(validation_alias=AliasChoices('free_spectral_range', 'freeSpectralRange'), serialization_alias='freeSpectralRange', default=None, description="After how much an etalon's spectrum repeats")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, line_spacing: 'LengthCoercible | None'=None, free_spectral_range: 'FrequencyCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ElectrodeNominalInput(_DeferredModel):
    """What ELECTRODE is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    electrode_type: ElectrodeType | None = Field(validation_alias=AliasChoices('electrode_type', 'electrodeType'), serialization_alias='electrodeType', default=None, description='What sort of electrode it is')
    resistance: ElectricalResistance | None = Field(default=None, description="An electrode's resistance in the bath, before it was sealed, e.g. '5 Mohm'")
    contacts: int | None = Field(default=None, description='How many contacts an electrode has')
    filling: str | None = Field(default=None, description='What a pipette is filled with, as the lab names it')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, electrode_type: 'ElectrodeType | None'=None, resistance: 'ElectricalResistanceCoercible | None'=None, contacts: 'int | None'=None, filling: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ElectronLensNominalInput(_DeferredModel):
    """What ELECTRON_LENS is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    column: ColumnPosition | None = Field(default=None, description='Where in an electron column it acts, or for an aperture: which lens it belongs to')
    spherical_aberration: Length | None = Field(validation_alias=AliasChoices('spherical_aberration', 'sphericalAberration'), serialization_alias='sphericalAberration', default=None, description="An electron lens's Cs, e.g. '2.7 mm'")
    chromatic_aberration: Length | None = Field(validation_alias=AliasChoices('chromatic_aberration', 'chromaticAberration'), serialization_alias='chromaticAberration', default=None, description="An electron lens's Cc")
    focal_length: Length | None = Field(validation_alias=AliasChoices('focal_length', 'focalLength'), serialization_alias='focalLength', default=None, description="A lens' focal length, of glass or an electron lens")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, column: 'ColumnPosition | None'=None, spherical_aberration: 'LengthCoercible | None'=None, chromatic_aberration: 'LengthCoercible | None'=None, focal_length: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ElectronSourceNominalInput(_DeferredModel):
    """What ELECTRON_SOURCE is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    emitter: EmitterType | None = Field(default=None, description='How an electron source frees its electrons')
    material: str | None = Field(default=None, description="What an electron source's tip, an X-ray tube's anode or a filter's sheet is of, e.g. 'W'")
    energy_spread: GenericQuantity | None = Field(validation_alias=AliasChoices('energy_spread', 'energySpread'), serialization_alias='energySpread', default=None, description="The width of the beam's energies, e.g. '0.7 eV'")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, emitter: 'EmitterType | None'=None, material: 'str | None'=None, energy_spread: 'GenericQuantityCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EnergyFilterNominalInput(_DeferredModel):
    """What ENERGY_FILTER is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    in_column: bool | None = Field(validation_alias=AliasChoices('in_column', 'inColumn'), serialization_alias='inColumn', default=None, description='Whether an energy filter is in the column, and not behind it')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, in_column: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FilterNominalInput(_DeferredModel):
    """What FILTER is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    bands: tuple['SpectrumInput', ...] | None = Field(default=None, description='What a filter lets through')
    material: str | None = Field(default=None, description="What an electron source's tip, an X-ray tube's anode or a filter's sheet is of, e.g. 'W'")
    thickness: Length | None = Field(default=None, description="How thick a filter's sheet is")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, bands: 'Iterable[SpectrumInput | LengthRange] | None'=None, material: 'str | None'=None, thickness: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GantryNominalInput(_DeferredModel):
    """What GANTRY is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    bore: Length | None = Field(default=None, description="How wide a magnet's or a gantry's opening is")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, bore: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GradientNominalInput(_DeferredModel):
    """What GRADIENT is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    max_amplitude: GenericQuantity | None = Field(validation_alias=AliasChoices('max_amplitude', 'maxAmplitude'), serialization_alias='maxAmplitude', default=None, description="The strongest gradient per axis, e.g. '45 mT/m'")
    max_slew_rate: GenericQuantity | None = Field(validation_alias=AliasChoices('max_slew_rate', 'maxSlewRate'), serialization_alias='maxSlewRate', default=None, description="How fast a gradient rises, e.g. '200 T/m/s'")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, max_amplitude: 'GenericQuantityCoercible | None'=None, max_slew_rate: 'GenericQuantityCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
InstrumentElementInput = Annotated[AmplifierInput | ApertureInput | BathInput | BeamSplitterInput | CameraInput | ChangerInput | CoilInput | ConsoleInput | CorrectorInput | CustomInput | DetectorInput | DigitizerInput | DisperserInput | ElectrodeInput | ElectronLensInput | ElectronSourceInput | EnergyFilterInput | FilterInput | GantryInput | GradientInput | HeadstageInput | IonColumnInput | LampInput | LaserInput | LensInput | MagnetInput | MirrorInput | ModulatorInput | MonochromatorInput | ObjectiveInput | PhasePlateInput | PinholeInput | PolarizerInput | SampleInput | ScannerInput | ShimInput | StageInput | StimulatorInput | WaveplateInput | XrayTubeInput, Field(discriminator='kind')]

class InstrumentSlotInput(_DeferredModel):
    """One slot of a turret, wheel or slider"""
    name: str = Field(description='What the machine calls it')
    holds: ID | None = Field(default=None, description='The id of the part in it. Leave it out for an empty slot')

    @_signature_only
    def __init__(self, *, name: 'str', holds: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class IonColumnNominalInput(_DeferredModel):
    """What ION_COLUMN is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    species: str | None = Field(default=None, description="The ions a column sends, e.g. 'Ga'")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, species: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensNominalInput(_DeferredModel):
    """What LENS is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    focal_length: Length | None = Field(validation_alias=AliasChoices('focal_length', 'focalLength'), serialization_alias='focalLength', default=None, description="A lens' focal length, of glass or an electron lens")
    numerical_aperture: float | None = Field(validation_alias=AliasChoices('numerical_aperture', 'numericalAperture'), serialization_alias='numericalAperture', default=None, description='Numerical aperture')
    magnification: float | None = Field(default=None, description="An objective's engraved magnification, or a camera adapter's")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, focal_length: 'LengthCoercible | None'=None, numerical_aperture: 'float | None'=None, magnification: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MagnetNominalInput(_DeferredModel):
    """What MAGNET is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    field_strength: MagneticFluxDensity | None = Field(validation_alias=AliasChoices('field_strength', 'fieldStrength'), serialization_alias='fieldStrength', default=None, description="A magnet's field, e.g. '3 T'")
    bore: Length | None = Field(default=None, description="How wide a magnet's or a gantry's opening is")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, field_strength: 'MagneticFluxDensityCoercible | None'=None, bore: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MonochromatorNominalInput(_DeferredModel):
    """What MONOCHROMATOR is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    energy_spread: GenericQuantity | None = Field(validation_alias=AliasChoices('energy_spread', 'energySpread'), serialization_alias='energySpread', default=None, description="The width of the beam's energies, e.g. '0.7 eV'")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, energy_spread: 'GenericQuantityCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ObjectiveNominalInput(_DeferredModel):
    """What OBJECTIVE is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    magnification: float | None = Field(default=None, description="An objective's engraved magnification, or a camera adapter's")
    design_tube_length: Length | None = Field(validation_alias=AliasChoices('design_tube_length', 'designTubeLength'), serialization_alias='designTubeLength', default=None, description="The tube lens an objective's magnification is engraved for, e.g. '200 mm'")
    numerical_aperture: float | None = Field(validation_alias=AliasChoices('numerical_aperture', 'numericalAperture'), serialization_alias='numericalAperture', default=None, description='Numerical aperture')
    immersion: str | None = Field(default=None, description='The medium an objective is made for')
    working_distance: Length | None = Field(validation_alias=AliasChoices('working_distance', 'workingDistance'), serialization_alias='workingDistance', default=None, description='Working distance')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, magnification: 'float | None'=None, design_tube_length: 'LengthCoercible | None'=None, numerical_aperture: 'float | None'=None, immersion: 'str | None'=None, working_distance: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasePlateNominalInput(_DeferredModel):
    """What PHASE_PLATE is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    retardance: float | None = Field(default=None, description="Retardance in waves: a waveplate's, or a phase ring's")
    vortex_charge: int | None = Field(validation_alias=AliasChoices('vortex_charge', 'vortexCharge'), serialization_alias='vortexCharge', default=None, description='Turns of phase a vortex plate adds around the axis: 1 makes a doughnut beam')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, retardance: 'float | None'=None, vortex_charge: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SourceNominalInput(_DeferredModel):
    """What LASER or LAMP is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    wavelength: Length | None = Field(default=None, description="A source's line, e.g. '488 nm'")
    bandwidth: Length | None = Field(default=None, description='How broad a source is: the full width at half maximum')
    pulse_width: Duration | None = Field(validation_alias=AliasChoices('pulse_width', 'pulseWidth'), serialization_alias='pulseWidth', default=None, description="How long a pulse is, of a laser that knows only one length, e.g. '650 ps'")
    repetition_rate: Frequency | None = Field(validation_alias=AliasChoices('repetition_rate', 'repetitionRate'), serialization_alias='repetitionRate', default=None, description="How often a laser pulses that knows only one rate, e.g. '80 MHz'")
    tunable: 'SpectrumInput | None' = Field(default=None, description='The range a source can be tuned over')
    lamp_type: str | None = Field(validation_alias=AliasChoices('lamp_type', 'lampType'), serialization_alias='lampType', default=None, description="e.g. 'halogen', 'led'")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, wavelength: 'LengthCoercible | None'=None, bandwidth: 'LengthCoercible | None'=None, pulse_width: 'DurationCoercible | None'=None, repetition_rate: 'FrequencyCoercible | None'=None, tunable: 'SpectrumInput | LengthRange | None'=None, lamp_type: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SplitterNominalInput(_DeferredModel):
    """What BEAM_SPLITTER is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    reflects: float | None = Field(default=None, description='The fraction a splitter reflects, 0-1')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, reflects: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StageNominalInput(_DeferredModel):
    """What STAGE is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    max_tilt: Angle | None = Field(validation_alias=AliasChoices('max_tilt', 'maxTilt'), serialization_alias='maxTilt', default=None, description="How far a stage tilts, e.g. '70 deg'")
    cryo: bool | None = Field(default=None, description='Whether a stage is cooled for frozen specimens. Null: not stated')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, max_tilt: 'AngleCoercible | None'=None, cryo: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class WaveplateNominalInput(_DeferredModel):
    """What WAVEPLATE is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    retardance: float | None = Field(default=None, description="Retardance in waves: a waveplate's, or a phase ring's")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, retardance: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class XrayTubeNominalInput(_DeferredModel):
    """What XRAY_TUBE is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    material: str | None = Field(default=None, description="What an electron source's tip, an X-ray tube's anode or a filter's sheet is of, e.g. 'W'")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, material: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
from collections.abc import Iterable
from kanne.scalars import Angle, AngleCoercible, Duration, DurationCoercible, ElectricPotential, ElectricPotentialCoercible, Frequency, FrequencyCoercible, Length, LengthCoercible, Power, PowerCoercible, Temperature, TemperatureCoercible
from mikro.scalars import Beam, LengthRange, RoleCoercible
from mikro.traits import LightPathEdgeInputTrait, LightPathInputTrait
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import GraphQLDefault, _signature_only
from .detector_gate_input import DetectorGateInput
from .enums import DetectorMode, LightRole, PartScope, PathElementSubkind, PathVia, StatedBasis, StatedTrust
from .nominal_basis_input import NominalBasisInput
from .pose3_d_input import Pose3DInput
from .setting_input import SettingInput
from .spectrum_input import SpectrumInput
from .stage_state_input import StageStateInput

class PathApertureInput(BaseModel):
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

class PathBeamSplitterInput(BaseModel):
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

class PathCameraInput(BaseModel):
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

class PathChangerInput(BaseModel):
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

class PathCustomInput(BaseModel):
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

class PathDetectorInput(BaseModel):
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

class PathDisperserInput(BaseModel):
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

class PathFilterInput(BaseModel):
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

class PathLampInput(BaseModel):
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

class PathLaserInput(BaseModel):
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

class PathLensInput(BaseModel):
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

class PathMirrorInput(BaseModel):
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

class PathModulatorInput(BaseModel):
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

class PathObjectiveInput(BaseModel):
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

class PathPhasePlateInput(BaseModel):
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

class PathPinholeInput(BaseModel):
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

class PathPolarizerInput(BaseModel):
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

class PathSampleInput(BaseModel):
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

class PathScannerInput(BaseModel):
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

class PathStageInput(BaseModel):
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

class PathWaveplateInput(BaseModel):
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

class StatedPinholeInput(BaseModel):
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

class StatedPixelSizeInput(BaseModel):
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

class ApertureConfigInput(BaseModel):
    """What PINHOLE was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    diameter: Length | None = Field(default=None, description='Pinhole or aperture diameter')
    inner_diameter: Length | None = Field(validation_alias=AliasChoices('inner_diameter', 'innerDiameter'), serialization_alias='innerDiameter', default=None, description='Up to where a ring stop blocks the light: dark field, phase contrast')

    @_signature_only
    def __init__(self, *, diameter: 'LengthCoercible | None'=None, inner_diameter: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CameraNominalInput(BaseModel):
    """What CCD is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    pixel_size: Length | None = Field(validation_alias=AliasChoices('pixel_size', 'pixelSize'), serialization_alias='pixelSize', default=None, description="A camera's physical pixel, unbinned")
    width: int | None = Field(default=None, description='Pixels across')
    height: int | None = Field(default=None, description='Pixels down')
    modes: tuple[DetectorMode, ...] | None = Field(default=None, description='The modes a detector or camera can work in. One: it can only ever work in that')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, pixel_size: 'LengthCoercible | None'=None, width: 'int | None'=None, height: 'int | None'=None, modes: 'Iterable[DetectorMode] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChangerSlotInput(BaseModel):
    """One slot of a turret, wheel or slider"""
    name: str = Field(description='What the machine calls it')
    holds: 'LightPathElementInput | None' = Field(default=None, description='What is in it. Leave it out for an empty slot')
    model_config = ConfigDict(frozen=True, extra='forbid')

class CustomConfigInput(BaseModel):
    """What CUSTOM was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    settings: tuple['SettingInput', ...] | None = Field(default=None, description='Named settings of a CUSTOM element')

    @_signature_only
    def __init__(self, *, settings: 'Iterable[SettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DetectorConfigInput(BaseModel):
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

class DetectorNominalInput(BaseModel):
    """What DETECTOR is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    elements: int | None = Field(default=None, description='How many detectors are read as this one: 32 for an Airyscan')
    modes: tuple[DetectorMode, ...] | None = Field(default=None, description='The modes a detector or camera can work in. One: it can only ever work in that')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, elements: 'int | None'=None, modes: 'Iterable[DetectorMode] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DisperserNominalInput(BaseModel):
    """What DISPERSER is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    line_spacing: Length | None = Field(validation_alias=AliasChoices('line_spacing', 'lineSpacing'), serialization_alias='lineSpacing', default=None, description='From one line of a grating to the next')
    free_spectral_range: Frequency | None = Field(validation_alias=AliasChoices('free_spectral_range', 'freeSpectralRange'), serialization_alias='freeSpectralRange', default=None, description="After how much an etalon's spectrum repeats")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, line_spacing: 'LengthCoercible | None'=None, free_spectral_range: 'FrequencyCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FilterConfigInput(BaseModel):
    """What FILTER was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    band: 'SpectrumInput | None' = Field(default=None, description='What a tunable filter let through')
    transmission: float | None = Field(default=None, description='Fraction let through, 0-1')

    @_signature_only
    def __init__(self, *, band: 'SpectrumInput | LengthRange | None'=None, transmission: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FilterNominalInput(BaseModel):
    """What FILTER is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    bands: tuple['SpectrumInput', ...] | None = Field(default=None, description='What a filter lets through')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, bands: 'Iterable[SpectrumInput | LengthRange] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensNominalInput(BaseModel):
    """What LENS is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    focal_length: Length | None = Field(validation_alias=AliasChoices('focal_length', 'focalLength'), serialization_alias='focalLength', default=None, description="A lens' focal length")
    numerical_aperture: float | None = Field(validation_alias=AliasChoices('numerical_aperture', 'numericalAperture'), serialization_alias='numericalAperture', default=None, description='Numerical aperture')
    magnification: float | None = Field(default=None, description="An objective's engraved magnification, or a camera adapter's")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, focal_length: 'LengthCoercible | None'=None, numerical_aperture: 'float | None'=None, magnification: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LightPathEdgeInput(LightPathEdgeInputTrait, BaseModel):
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

class LightPathInput(LightPathInputTrait, BaseModel):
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

class ModulatorConfigInput(BaseModel):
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

class ObjectiveConfigInput(BaseModel):
    """What OBJECTIVE was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    focus: Length | None = Field(default=None, description='The focus drive, when the objective moves. When the stage does, its `position.z`')
    correction_collar: Length | None = Field(validation_alias=AliasChoices('correction_collar', 'correctionCollar'), serialization_alias='correctionCollar', default=None, description='Correction collar, as the coverslip thickness')
    iris: Length | None = Field(default=None, description='Objective iris diameter')

    @_signature_only
    def __init__(self, *, focus: 'LengthCoercible | None'=None, correction_collar: 'LengthCoercible | None'=None, iris: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ObjectiveNominalInput(BaseModel):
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

class PartIdentifierInput(BaseModel):
    """Names a part. An app is held to `value` being unique within `scope`; the server adds which app from the login"""
    scope: PartScope = Field(description='How much `value` names')
    value: str = Field(description='The serial number, article number or design name')
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasePlateNominalInput(BaseModel):
    """What PHASE_PLATE is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    retardance: float | None = Field(default=None, description="Retardance in waves: a waveplate's, or a phase ring's")
    vortex_charge: int | None = Field(validation_alias=AliasChoices('vortex_charge', 'vortexCharge'), serialization_alias='vortexCharge', default=None, description='Turns of phase a vortex plate adds around the axis: 1 makes a doughnut beam')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, retardance: 'float | None'=None, vortex_charge: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RotationConfigInput(BaseModel):
    """What POLARIZER was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    angle: Angle | None = Field(default=None, description="Rotation of a polarizer or waveplate, or of a modulator's stripes")

    @_signature_only
    def __init__(self, *, angle: 'AngleCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SampleConfigInput(BaseModel):
    """What SAMPLE was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    temperature: Temperature | None = Field(default=None, description="Around the sample, e.g. '37 degC'")
    humidity: float | None = Field(default=None, description='Relative humidity, 0-1')
    co2: float | None = Field(default=None, description='CO2 fraction, 0-1')

    @_signature_only
    def __init__(self, *, temperature: 'TemperatureCoercible | None'=None, humidity: 'float | None'=None, co2: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScannerConfigInput(BaseModel):
    """What SCANNER was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    zoom: float | None = Field(default=None, description='Scan zoom')
    dwell_time: Duration | None = Field(validation_alias=AliasChoices('dwell_time', 'dwellTime'), serialization_alias='dwellTime', default=None, description='Pixel dwell time')
    averaging: int | None = Field(default=None, description='Averages per line or frame')
    bidirectional: bool | None = Field(default=None, description='Scanned both ways')

    @_signature_only
    def __init__(self, *, zoom: 'float | None'=None, dwell_time: 'DurationCoercible | None'=None, averaging: 'int | None'=None, bidirectional: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SourceConfigInput(BaseModel):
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

class SourceNominalInput(BaseModel):
    """What LASER is sold as. Published for codegen; the wire type is the flat NominalInput"""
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

class SplitterNominalInput(BaseModel):
    """What BEAM_SPLITTER is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    reflects: float | None = Field(default=None, description='The fraction a splitter reflects, 0-1')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, reflects: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StageConfigInput(BaseModel):
    """What STAGE was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    position: 'StageStateInput | None' = Field(default=None, description='Where the stage was, as it reads')
    model_config = ConfigDict(frozen=True, extra='forbid')
StatedValueInput = Annotated[StatedPinholeInput | StatedPixelSizeInput, Field(discriminator='kind')]

class WaveplateNominalInput(BaseModel):
    """What WAVEPLATE is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    retardance: float | None = Field(default=None, description="Retardance in waves: a waveplate's, or a phase ring's")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, retardance: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
CameraNominalInput.model_rebuild()
ChangerSlotInput.model_rebuild()
CustomConfigInput.model_rebuild()
DetectorConfigInput.model_rebuild()
DetectorNominalInput.model_rebuild()
DisperserNominalInput.model_rebuild()
FilterConfigInput.model_rebuild()
FilterNominalInput.model_rebuild()
LensNominalInput.model_rebuild()
LightPathInput.model_rebuild()
PathApertureInput.model_rebuild()
PathBeamSplitterInput.model_rebuild()
PathCameraInput.model_rebuild()
PathChangerInput.model_rebuild()
PathCustomInput.model_rebuild()
PathDetectorInput.model_rebuild()
PathDisperserInput.model_rebuild()
PathFilterInput.model_rebuild()
PathLampInput.model_rebuild()
PathLaserInput.model_rebuild()
PathLensInput.model_rebuild()
PathMirrorInput.model_rebuild()
PathModulatorInput.model_rebuild()
PathObjectiveInput.model_rebuild()
PathPhasePlateInput.model_rebuild()
PathPinholeInput.model_rebuild()
PathPolarizerInput.model_rebuild()
PathSampleInput.model_rebuild()
PathScannerInput.model_rebuild()
PathStageInput.model_rebuild()
PathWaveplateInput.model_rebuild()
SourceNominalInput.model_rebuild()
StageConfigInput.model_rebuild()
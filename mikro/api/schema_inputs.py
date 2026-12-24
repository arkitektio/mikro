from collections.abc import Iterable
from datetime import date, datetime
from kanne.scalars import Angle, AngleCoercible, Capacitance, CapacitanceCoercible, Duration, DurationCoercible, ElectricCharge, ElectricChargeCoercible, ElectricCurrent, ElectricCurrentCoercible, ElectricPotential, ElectricPotentialCoercible, ElectricalResistance, ElectricalResistanceCoercible, Frequency, FrequencyCoercible, GenericQuantity, GenericQuantityCoercible, Length, LengthCoercible, MagneticFluxDensity, MagneticFluxDensityCoercible, Power, PowerCoercible, Temperature, TemperatureCoercible, Unit
from kursiv import Descendants, DescendantsCoercible
from mikro.scalars import ArrayCoercible, ArrayLike, AxisName, AxisPositions, Beam, ByteCount, ByteCountCoercible, Corners, DerivationKey, FabriksCoercible, FabriksLike, FileLike, ImageFileCoercible, ImageFileLike, KonnektionCoercible, KonnektionLike, KulisseCoercible, KulisseLike, LengthRange, LightPathCoercible, NumberRange, ParquetCoercible, ParquetLike, PlainValue, RoleCoercible, SporadikCoercible, SporadikLike, ThreeDVector, axis_value
from mikro.traits import AxisAnchorsInputTrait, AxisInputTrait, CoordinateAnchorInputTrait, CreateADatasetTrait, CreateSparseDatasetTrait, CreateTableDatasetTrait, GraphColorByInputTrait, LabelInputTrait, LightPathEdgeInputTrait, LightPathInputTrait, NamedValueSettingsInputTrait, OptikitStateInputTrait, RGBAColorInputTrait, RangeInputTrait, SparseAxisInputTrait, SparseColorByInputTrait, ValueHistogramInputTrait
from pydantic import AliasChoices, BaseModel, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Any, Literal, TYPE_CHECKING, TypeVar
from .schema_base import GraphQLDefault
from .schema_enums import AnchorSpoke, AnnotationKind, AnnotationKindChoices, AnnotationLensRelation, AnnotationRelation, ArrayDatasetSpec, AxisType, BarcodeSymbology, BehaviourType, Blending, BlendingChoices, BlindHide, BlockOrder, BootstrapLayerKind, BoundSide, ChannelEvidence, ChannelKind, ChartLayerKind, ChartLayerKindChoices, ChartLayout, ChartMark, ChartMarkerShape, ClaimKind, ClampMode, ClassVerb, ColorMap, ColorSourceKind, ColumnControl, ColumnRole, Combination, CtAcquisitionKind, CtDetectorType, DescriptorOperator, DetectorMode, Easing, EmAberration, EmDetectorType, EmEmitterType, EmLensRole, EmMode, EmRemovalMethod, EmSignal, EntityGraphRootKind, EventCategory, FeatureCardinality, FilterKind, FrameRelation, GraphTarget, HoldRole, InstanceVerb, KindCategory, KindSource, KnownBy, LayerKind, LayerKindChoices, LensKind, LightRole, LineageNodeKind, MeshShading, MrAcquisitionKind, MrCoilType, MrNucleus, MrPreparation, MrScanningSequence, MrSpoiling, MrSteadyState, MrTrajectory, ObjectiveImmersion, Origin, ParameterType, PartKind, PartScope, PathElementSubkind, PathVia, PhasorColorMode, PhasorCursorKind, PlacementValidity, PlanStatus, PortRole, PreferredView, ProjectionMode, PulseKind, ReadoutAggregate, ReadoutPick, ReadoutSource, ReadoutWithin, ReconstructedBy, RigElectrodeType, RoleDirection, RuleMode, ScaleMethod, SegmentationKind, SourceCompression, SparseDatasetSpec, StatedBasis, StatedTrust, TableDatasetSpec, TransformKindChoices, ValueQuantity, ValueRelation, VolumeRole
if TYPE_CHECKING:
    _Init = TypeVar('_Init')

    def _signature_only(init: _Init) -> _Init:
        ...
else:

    class _signature_only:
        """A constructor for type checkers to read: it takes itself out of its class, which keeps the constructor it inherits."""

        def __init__(self, init: object) -> None:
            pass

        def __set_name__(self, owner: type, name: str) -> None:
            delattr(owner, name)

class AffineTransformInput(BaseModel):
    """The fields an AFFINE member of TransformInput reads. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['AFFINE'] = Field(default='AFFINE')
    affine: tuple[tuple[float, ...], ...]

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['AFFINE']"='AFFINE', affine: 'Iterable[Iterable[float]]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AnnotationCollectionDerivedFromInput(BaseModel):
    """The fields an ANNOTATION_COLLECTION derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['ANNOTATION_COLLECTION'] = Field(default='ANNOTATION_COLLECTION')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    annotation_collection: ID = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection')
    labels: tuple['ShapeLabelInput', ...] | None = None

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ANNOTATION_COLLECTION']"='ANNOTATION_COLLECTION', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, annotation_collection: 'IDCoercible', labels: 'Iterable[ShapeLabelInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AnnotationCollectionExportOfInput(BaseModel):
    """The fields an ANNOTATION_COLLECTION export link reads. Published for codegen; the wire type is the flat ExportOfInput"""
    kind: Literal['ANNOTATION_COLLECTION'] = Field(default='ANNOTATION_COLLECTION')
    series_identifier: str | None = Field(validation_alias=AliasChoices('series_identifier', 'seriesIdentifier'), serialization_alias='seriesIdentifier', default=None)
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    annotation_collection: ID = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ANNOTATION_COLLECTION']"='ANNOTATION_COLLECTION', series_identifier: 'str | None'=None, value_relation: 'ValueRelation | None'=None, annotation_collection: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AnnotationCollectionIdentifiesInput(BaseModel):
    """The fields an ANNOTATION_COLLECTION identification reads. Published for codegen; the wire type is the flat IdentificationInput"""
    kind: Literal['ANNOTATION_COLLECTION'] = Field(default='ANNOTATION_COLLECTION')
    name: str | None = None
    validity: PlacementValidity | None = None
    annotation_collection: ID = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ANNOTATION_COLLECTION']"='ANNOTATION_COLLECTION', name: 'str | None'=None, validity: 'PlacementValidity | None'=None, annotation_collection: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AnnotationDerivedFromInput(BaseModel):
    """The fields an ANNOTATION derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['ANNOTATION'] = Field(default='ANNOTATION')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    annotation: ID

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ANNOTATION']"='ANNOTATION', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, annotation: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ApertureElementInput(BaseModel):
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

class ApertureSettingsInput(BaseModel):
    """The fields APERTURE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['APERTURE'] = Field(default='APERTURE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    diameter: 'AxisValueInput | None' = Field(default=None, description='(PINHOLE, APERTURE) Its diameter')
    inner_diameter: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('inner_diameter', 'innerDiameter'), serialization_alias='innerDiameter', default=None, description='(PINHOLE, APERTURE) Up to where a ring blocks the light')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['APERTURE']"='APERTURE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, diameter: 'AxisValueInput | PlainValue | None'=None, inner_diameter: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BeamSplitterElementInput(BaseModel):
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

class BeamSplitterSettingsInput(BaseModel):
    """The fields BEAM_SPLITTER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['BEAM_SPLITTER'] = Field(default='BEAM_SPLITTER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['BEAM_SPLITTER']"='BEAM_SPLITTER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BlockInput(BaseModel):
    """The fields BLOCK reads. Published for codegen; the wire type is the flat RecordingBlockInput"""
    kind: Literal['BLOCK'] = Field(default='BLOCK')
    where: tuple['SliceInput', ...] | None = Field(default=None, description='Only at these positions, e.g. every fifth frame. `stop` is excluded. Left out: at all')
    at: 'AxisValueInput | None' = Field(default=None, description="When it began, counted from the start of what is around it: a loop's turn, a hold, or at the outside the recording's `startedAt`. Can be negative. On an MR scanner, the middle of a pulse or a readout, counted from the middle of the first excitation: TE, and -TI")
    how: BlockOrder | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) How the blocks in `do` ran. Left out: UNKNOWN')
    do: tuple['RecordingBlockInput', ...] | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) The blocks in it. Those in a HOLD or a ROUTINE ran while it lasted. A ROUTINE without any ran once')
    combined: Combination | None = Field(default=None, description='(LOOP, HOLD, BLOCK) How the reads in it became one value, where several made the same data: the turns of a loop the data does not show, or several detectors. A RECONSTRUCTION around them says so by itself. Only what was done before the data was there; what was calculated from it later is a dataset of its own. Left out: nobody said')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['BLOCK']"='BLOCK', where: 'Iterable[SliceInput] | None'=None, at: 'AxisValueInput | PlainValue | None'=None, how: 'BlockOrder | None'=None, do: 'Iterable[RecordingBlockInput] | None'=None, combined: 'Combination | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ByDimensionTransformInput(BaseModel):
    """The fields a BY_DIMENSION member of TransformInput reads. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['BY_DIMENSION'] = Field(default='BY_DIMENSION')
    parts: tuple['DimensionPartInput', ...]

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['BY_DIMENSION']"='BY_DIMENSION', parts: 'Iterable[DimensionPartInput]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CCDElementInput(BaseModel):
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

class CameraSettingsInput(BaseModel):
    """The fields CCD reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CCD'] = Field(default='CCD')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    mode: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD, EM_DETECTOR) What made it report: INTEGRATING, COUNTING, CHANGES. One of the `modes` its part has, where those are known; a part that has only one need not say it')
    gain: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD, RIG_HEADSTAGE, RIG_AMPLIFIER) Its gain')
    offset: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD) Its offset')
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    binning: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD) Its binning')
    dead_time: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('dead_time', 'deadTime'), serialization_alias='deadTime', default=None, description='(DETECTOR, CCD) How long it is blind after a photon')
    time_resolution: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('time_resolution', 'timeResolution'), serialization_alias='timeResolution', default=None, description="(DETECTOR, CCD) How finely a photon's arrival was timed")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CCD']"='CCD', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, mode: 'AxisValueInput | PlainValue | None'=None, gain: 'AxisValueInput | PlainValue | None'=None, offset: 'AxisValueInput | PlainValue | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, binning: 'AxisValueInput | PlainValue | None'=None, dead_time: 'AxisValueInput | PlainValue | None'=None, time_resolution: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChangerSettingsInput(NamedValueSettingsInputTrait, BaseModel):
    """The fields CHANGER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CHANGER'] = Field(default='CHANGER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    slot: 'AxisValueInput | None' = Field(default=None, description='(CHANGER) The slot it was at, by its name')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CHANGER']"='CHANGER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, slot: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ColumnColorByInput(BaseModel):
    """The fields a COLUMN member of a colour picker entry reads. Published for codegen; the wire type is the flat LabelColorByInput / MeshColorByInput / NetworkColorByInput"""
    kind: Literal['COLUMN'] = Field(default='COLUMN')
    colormap: ColorMap | None = None
    min: float | None = None
    max: float | None = None
    label: str | None = None
    table: ID
    column: str
    join_path: Annotated[tuple['JoinStepInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('join_path', 'joinPath'), serialization_alias='joinPath', default=None)
    'Default: []'

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['COLUMN']"='COLUMN', colormap: 'ColorMap | None'=None, min: 'float | None'=None, max: 'float | None'=None, label: 'str | None'=None, table: 'IDCoercible', column: 'str', join_path: 'Iterable[JoinStepInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ConstantValueInput(BaseModel):
    """The fields CONSTANT reads. Published for codegen; the wire type is the flat AxisValueInput"""
    kind: Literal['CONSTANT'] = Field(default='CONSTANT')
    known_by: KnownBy | None = Field(validation_alias=AliasChoices('known_by', 'knownBy'), serialization_alias='knownBy', default=None, description='How it is known. In PIECES and a SUM it holds for every part that does not say so itself. Left out: nobody said. A setting both set and measured is stated as measured')
    quantity: GenericQuantity | None = Field(default=None, description="(CONSTANT) With its unit, e.g. '37 degC'")
    number: float | None = Field(default=None, description='(CONSTANT) A number that has no unit')
    text: str | None = Field(default=None, description='(CONSTANT) A name')
    flag: bool | None = Field(default=None, description='(CONSTANT) Yes or no')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CONSTANT']"='CONSTANT', known_by: 'KnownBy | None'=None, quantity: 'GenericQuantityCoercible | None'=None, number: 'float | None'=None, text: 'str | None'=None, flag: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CoordinateSystemDerivedFromInput(BaseModel):
    """The fields a COORDINATE_SYSTEM derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['COORDINATE_SYSTEM'] = Field(default='COORDINATE_SYSTEM')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['COORDINATE_SYSTEM']"='COORDINATE_SYSTEM', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, coordinate_system: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtCustomComponentInput(BaseModel):
    """The fields CUSTOM reads. Published for codegen; the wire type is the flat CtComponentInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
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
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, settings: 'Iterable[SettingInput] | None'=None, custom_kind: 'str', description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtDetectorInput(BaseModel):
    """The fields DETECTOR reads. Published for codegen; the wire type is the flat CtComponentInput"""
    kind: Literal['DETECTOR'] = Field(default='DETECTOR')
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
    def __init__(self, *, kind: "Literal['DETECTOR']"='DETECTOR', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, detector_type: 'CtDetectorType | None'=None, rows: 'int | None'=None, pixel_size: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtDetectorSettingsInput(BaseModel):
    """The fields CT_DETECTOR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CT_DETECTOR'] = Field(default='CT_DETECTOR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    row_width: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('row_width', 'rowWidth'), serialization_alias='rowWidth', default=None, description='(CT_DETECTOR) How wide one of its rows was, at the axis it turned around')
    collimation: 'AxisValueInput | None' = Field(default=None, description='(CT_DETECTOR) How wide all the rows it used were together, at the axis it turned around')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CT_DETECTOR']"='CT_DETECTOR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, row_width: 'AxisValueInput | PlainValue | None'=None, collimation: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtFilterInput(BaseModel):
    """The fields FILTER reads. Published for codegen; the wire type is the flat CtComponentInput"""
    kind: Literal['FILTER'] = Field(default='FILTER')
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
    def __init__(self, *, kind: "Literal['FILTER']"='FILTER', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, material: 'str | None'=None, thickness: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtFilterSettingsInput(BaseModel):
    """The fields CT_FILTER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CT_FILTER'] = Field(default='CT_FILTER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CT_FILTER']"='CT_FILTER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtGantryInput(BaseModel):
    """The fields GANTRY reads. Published for codegen; the wire type is the flat CtComponentInput"""
    kind: Literal['GANTRY'] = Field(default='GANTRY')
    id: ID = Field(description="Its id in the recording, e.g. 'tube-a'. Its settings name it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    bore: Length | None = Field(default=None, description="(GANTRY) The opening's diameter, e.g. '70 cm'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['GANTRY']"='GANTRY', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, bore: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtGantrySettingsInput(BaseModel):
    """The fields CT_GANTRY reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CT_GANTRY'] = Field(default='CT_GANTRY')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    angle: 'AxisValueInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, MR_GRADIENT, CT_GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")
    tilt: 'AxisValueInput | None' = Field(default=None, description="(MIRROR, EM_STAGE, CT_GANTRY) Its own tilt: a mirror's, a gantry's, or a stage's first (alpha). Not the angle the light met the sample at: a machine that says so makes a claim, in `stated`")
    source_to_detector: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('source_to_detector', 'sourceToDetector'), serialization_alias='sourceToDetector', default=None, description='(CT_GANTRY) From the X-ray source to the detector')
    source_to_isocenter: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('source_to_isocenter', 'sourceToIsocenter'), serialization_alias='sourceToIsocenter', default=None, description='(CT_GANTRY) From the X-ray source to the rotation axis')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CT_GANTRY']"='CT_GANTRY', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, angle: 'AxisValueInput | PlainValue | None'=None, tilt: 'AxisValueInput | PlainValue | None'=None, source_to_detector: 'AxisValueInput | PlainValue | None'=None, source_to_isocenter: 'AxisValueInput | PlainValue | None'=None) -> None:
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
    id: ID = Field(description="Its id in the recording, e.g. 'tube-a'. Its settings name it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SCANNER']"='SCANNER', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtScannerSettingsInput(BaseModel):
    """The fields CT_SCANNER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CT_SCANNER'] = Field(default='CT_SCANNER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CT_SCANNER']"='CT_SCANNER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtTableInput(BaseModel):
    """The fields TABLE reads. Published for codegen; the wire type is the flat CtComponentInput"""
    kind: Literal['TABLE'] = Field(default='TABLE')
    id: ID = Field(description="Its id in the recording, e.g. 'tube-a'. Its settings name it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['TABLE']"='TABLE', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtTableSettingsInput(BaseModel):
    """The fields CT_TABLE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CT_TABLE'] = Field(default='CT_TABLE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    pitch: 'AxisValueInput | None' = Field(default=None, description='(CT_TABLE) The spiral pitch factor: table feed per rotation over the total collimation')
    x: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along x, as the stage reads')
    y: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along y, as the stage reads')
    z: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along z, as the stage reads')
    patient_position: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('patient_position', 'patientPosition'), serialization_alias='patientPosition', default=None, description="(MR_TABLE, CT_TABLE) How the subject lay on it, as DICOM (0018,5100) names it, e.g. 'HFS' for head first, on the back")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CT_TABLE']"='CT_TABLE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, pitch: 'AxisValueInput | PlainValue | None'=None, x: 'AxisValueInput | PlainValue | None'=None, y: 'AxisValueInput | PlainValue | None'=None, z: 'AxisValueInput | PlainValue | None'=None, patient_position: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtTubeInput(BaseModel):
    """The fields TUBE reads. Published for codegen; the wire type is the flat CtComponentInput"""
    kind: Literal['TUBE'] = Field(default='TUBE')
    id: ID = Field(description="Its id in the recording, e.g. 'tube-a'. Its settings name it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    anode: str | None = Field(default=None, description="(TUBE) What its anode is made of, e.g. 'W'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['TUBE']"='TUBE', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, anode: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtTubeSettingsInput(BaseModel):
    """The fields CT_TUBE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CT_TUBE'] = Field(default='CT_TUBE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'AxisValueInput | None' = Field(default=None, description="(EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) The current of its beam, e.g. '50 pA', or of its tube, e.g. '250 mA', or what a cell was held at, e.g. '-50 pA'")
    focal_spot: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('focal_spot', 'focalSpot'), serialization_alias='focalSpot', default=None, description='(CT_TUBE) The size of its focal spot')
    current_modulation: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('current_modulation', 'currentModulation'), serialization_alias='currentModulation', default=None, description='(CT_TUBE) How its current followed the subject, as the scanner names it')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CT_TUBE']"='CT_TUBE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, current: 'AxisValueInput | PlainValue | None'=None, focal_spot: 'AxisValueInput | PlainValue | None'=None, current_modulation: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CustomElementInput(BaseModel):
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

class CustomSettingsInput(BaseModel):
    """The fields CUSTOM reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DatasetDerivedFromInput(BaseModel):
    """The fields a DATASET derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['DATASET'] = Field(default='DATASET')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    dataset: ID

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DATASET']"='DATASET', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, dataset: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DatasetExportOfInput(BaseModel):
    """The fields a DATASET export link reads. Published for codegen; the wire type is the flat ExportOfInput"""
    kind: Literal['DATASET'] = Field(default='DATASET')
    series_identifier: str | None = Field(validation_alias=AliasChoices('series_identifier', 'seriesIdentifier'), serialization_alias='seriesIdentifier', default=None)
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    dataset: ID

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DATASET']"='DATASET', series_identifier: 'str | None'=None, value_relation: 'ValueRelation | None'=None, dataset: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DatasetIdentifiesInput(BaseModel):
    """The fields a DATASET identification reads. Published for codegen; the wire type is the flat IdentificationInput"""
    kind: Literal['DATASET'] = Field(default='DATASET')
    name: str | None = None
    validity: PlacementValidity | None = None
    dataset: ID

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DATASET']"='DATASET', name: 'str | None'=None, validity: 'PlacementValidity | None'=None, dataset: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DetectorElementInput(BaseModel):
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

class DetectorSettingsInput(BaseModel):
    """The fields DETECTOR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['DETECTOR'] = Field(default='DETECTOR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    mode: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD, EM_DETECTOR) What made it report: INTEGRATING, COUNTING, CHANGES. One of the `modes` its part has, where those are known; a part that has only one need not say it')
    gain: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD, RIG_HEADSTAGE, RIG_AMPLIFIER) Its gain')
    offset: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD) Its offset')
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    binning: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD) Its binning')
    dead_time: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('dead_time', 'deadTime'), serialization_alias='deadTime', default=None, description='(DETECTOR, CCD) How long it is blind after a photon')
    time_resolution: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('time_resolution', 'timeResolution'), serialization_alias='timeResolution', default=None, description="(DETECTOR, CCD) How finely a photon's arrival was timed")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DETECTOR']"='DETECTOR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, mode: 'AxisValueInput | PlainValue | None'=None, gain: 'AxisValueInput | PlainValue | None'=None, offset: 'AxisValueInput | PlainValue | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, binning: 'AxisValueInput | PlainValue | None'=None, dead_time: 'AxisValueInput | PlainValue | None'=None, time_resolution: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DisperserSettingsInput(BaseModel):
    """The fields DISPERSER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['DISPERSER'] = Field(default='DISPERSER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DISPERSER']"='DISPERSER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmApertureInput(BaseModel):
    """The fields APERTURE reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['APERTURE'] = Field(default='APERTURE')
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
    def __init__(self, *, kind: "Literal['APERTURE']"='APERTURE', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, diameter: 'LengthCoercible | None'=None, role: 'EmLensRole | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmApertureSettingsInput(BaseModel):
    """The fields EM_APERTURE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_APERTURE'] = Field(default='EM_APERTURE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_APERTURE']"='EM_APERTURE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmCorrectorInput(BaseModel):
    """The fields CORRECTOR reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['CORRECTOR'] = Field(default='CORRECTOR')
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
    def __init__(self, *, kind: "Literal['CORRECTOR']"='CORRECTOR', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, corrects: 'Iterable[EmAberration] | None'=None, role: 'EmLensRole | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmCorrectorSettingsInput(BaseModel):
    """The fields EM_CORRECTOR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_CORRECTOR'] = Field(default='EM_CORRECTOR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_CORRECTOR']"='EM_CORRECTOR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmCustomComponentInput(BaseModel):
    """The fields CUSTOM reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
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
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, settings: 'Iterable[SettingInput] | None'=None, custom_kind: 'str', description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmDetectorInput(BaseModel):
    """The fields DETECTOR reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['DETECTOR'] = Field(default='DETECTOR')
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
    def __init__(self, *, kind: "Literal['DETECTOR']"='DETECTOR', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, detector_type: 'EmDetectorType | None'=None, pixel_size: 'LengthCoercible | None'=None, modes: 'Iterable[DetectorMode] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmDetectorSettingsInput(BaseModel):
    """The fields EM_DETECTOR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_DETECTOR'] = Field(default='EM_DETECTOR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    signal: 'AxisValueInput | None' = Field(default=None, description='(EM_DETECTOR) What it heard: TRANSMITTED, BRIGHT_FIELD, DARK_FIELD, HIGH_ANGLE_DARK_FIELD, DIFFRACTION, ENERGY_LOSS, SECONDARY, BACKSCATTERED, XRAY, CATHODOLUMINESCENCE, SPECIMEN_CURRENT')
    inner_angle: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('inner_angle', 'innerAngle'), serialization_alias='innerAngle', default=None, description='(EM_DETECTOR) The smallest scattering angle it collected')
    outer_angle: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('outer_angle', 'outerAngle'), serialization_alias='outerAngle', default=None, description='(EM_DETECTOR) The largest scattering angle it collected')
    mode: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD, EM_DETECTOR) What made it report: INTEGRATING, COUNTING, CHANGES. One of the `modes` its part has, where those are known; a part that has only one need not say it')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_DETECTOR']"='EM_DETECTOR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, signal: 'AxisValueInput | PlainValue | None'=None, inner_angle: 'AxisValueInput | PlainValue | None'=None, outer_angle: 'AxisValueInput | PlainValue | None'=None, mode: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmEnergyFilterInput(BaseModel):
    """The fields ENERGY_FILTER reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['ENERGY_FILTER'] = Field(default='ENERGY_FILTER')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    in_column: bool | None = Field(validation_alias=AliasChoices('in_column', 'inColumn'), serialization_alias='inColumn', default=None, description='(ENERGY_FILTER) Whether it sits in the column (an omega filter) or behind it. Null: not stated')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ENERGY_FILTER']"='ENERGY_FILTER', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, in_column: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmEnergyFilterSettingsInput(BaseModel):
    """The fields EM_ENERGY_FILTER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_ENERGY_FILTER'] = Field(default='EM_ENERGY_FILTER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    energy_loss: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('energy_loss', 'energyLoss'), serialization_alias='energyLoss', default=None, description="(EM_ENERGY_FILTER) The energy loss at the centre of its window, e.g. '20 eV'. '0 eV' keeps the zero-loss peak")
    energy_width: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('energy_width', 'energyWidth'), serialization_alias='energyWidth', default=None, description='(EM_ENERGY_FILTER) How wide its window was')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_ENERGY_FILTER']"='EM_ENERGY_FILTER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, energy_loss: 'AxisValueInput | PlainValue | None'=None, energy_width: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmInstrumentInput(BaseModel):
    """The fields EM reads. Published for codegen; the wire type is the flat RecordedWithInput"""
    kind: Literal['EM'] = Field(default='EM')
    em: 'EmRecordingInput' = Field(description="(EM) The electron microscope's parts, and the specimen")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmIonColumnInput(BaseModel):
    """The fields ION_COLUMN reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['ION_COLUMN'] = Field(default='ION_COLUMN')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    species: str | None = Field(default=None, description="(ION_COLUMN) The ions it shoots, e.g. 'Ga'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ION_COLUMN']"='ION_COLUMN', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, species: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmIonColumnSettingsInput(BaseModel):
    """The fields EM_ION_COLUMN reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_ION_COLUMN'] = Field(default='EM_ION_COLUMN')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'AxisValueInput | None' = Field(default=None, description="(EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) The current of its beam, e.g. '50 pA', or of its tube, e.g. '250 mA', or what a cell was held at, e.g. '-50 pA'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_ION_COLUMN']"='EM_ION_COLUMN', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, current: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmLensInput(BaseModel):
    """The fields LENS reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['LENS'] = Field(default='LENS')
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
    def __init__(self, *, kind: "Literal['LENS']"='LENS', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, role: 'EmLensRole | None'=None, spherical_aberration: 'LengthCoercible | None'=None, chromatic_aberration: 'LengthCoercible | None'=None, focal_length: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmLensSettingsInput(BaseModel):
    """The fields EM_LENS reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_LENS'] = Field(default='EM_LENS')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    defocus: 'AxisValueInput | None' = Field(default=None, description='(EM_LENS) How far out of focus it was; negative is underfocus')
    working_distance: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('working_distance', 'workingDistance'), serialization_alias='workingDistance', default=None, description='(EM_LENS) From the lens to the specimen')
    convergence_angle: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('convergence_angle', 'convergenceAngle'), serialization_alias='convergenceAngle', default=None, description="(EM_LENS) The half-angle of the beam's cone at the specimen")
    magnification: 'AxisValueInput | None' = Field(default=None, description='(EM_LENS) The nominal magnification')
    camera_length: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('camera_length', 'cameraLength'), serialization_alias='cameraLength', default=None, description='(EM_LENS) The camera length of a diffraction pattern')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_LENS']"='EM_LENS', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, defocus: 'AxisValueInput | PlainValue | None'=None, working_distance: 'AxisValueInput | PlainValue | None'=None, convergence_angle: 'AxisValueInput | PlainValue | None'=None, magnification: 'AxisValueInput | PlainValue | None'=None, camera_length: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmMicroscopeInput(BaseModel):
    """The fields MICROSCOPE reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['MICROSCOPE'] = Field(default='MICROSCOPE')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MICROSCOPE']"='MICROSCOPE', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmMicroscopeSettingsInput(BaseModel):
    """The fields EM_MICROSCOPE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_MICROSCOPE'] = Field(default='EM_MICROSCOPE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    pressure: 'AxisValueInput | None' = Field(default=None, description='(EM_MICROSCOPE) The pressure in its chamber')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_MICROSCOPE']"='EM_MICROSCOPE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, pressure: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmMonochromatorInput(BaseModel):
    """The fields MONOCHROMATOR reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['MONOCHROMATOR'] = Field(default='MONOCHROMATOR')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    energy_spread: GenericQuantity | None = Field(validation_alias=AliasChoices('energy_spread', 'energySpread'), serialization_alias='energySpread', default=None, description="(SOURCE, MONOCHROMATOR) The spread of the energies it lets out, e.g. '0.7 eV'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MONOCHROMATOR']"='MONOCHROMATOR', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, energy_spread: 'GenericQuantityCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmMonochromatorSettingsInput(BaseModel):
    """The fields EM_MONOCHROMATOR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_MONOCHROMATOR'] = Field(default='EM_MONOCHROMATOR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_MONOCHROMATOR']"='EM_MONOCHROMATOR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmPhasePlateInput(BaseModel):
    """The fields PHASE_PLATE reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['PHASE_PLATE'] = Field(default='PHASE_PLATE')
    id: ID = Field(description="Its id in the instrument, authored, e.g. 'haadf'. A state names it by this")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PHASE_PLATE']"='PHASE_PLATE', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmPhasePlateSettingsInput(BaseModel):
    """The fields EM_PHASE_PLATE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_PHASE_PLATE'] = Field(default='EM_PHASE_PLATE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_PHASE_PLATE']"='EM_PHASE_PLATE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmSourceInput(BaseModel):
    """The fields SOURCE reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['SOURCE'] = Field(default='SOURCE')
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
    def __init__(self, *, kind: "Literal['SOURCE']"='SOURCE', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, emitter: 'EmEmitterType | None'=None, material: 'str | None'=None, energy_spread: 'GenericQuantityCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmSourceSettingsInput(BaseModel):
    """The fields EM_SOURCE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_SOURCE'] = Field(default='EM_SOURCE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'AxisValueInput | None' = Field(default=None, description="(EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) The current of its beam, e.g. '50 pA', or of its tube, e.g. '250 mA', or what a cell was held at, e.g. '-50 pA'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_SOURCE']"='EM_SOURCE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, current: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmSpecimenSettingsInput(BaseModel):
    """The fields EM_SPECIMEN reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_SPECIMEN'] = Field(default='EM_SPECIMEN')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    temperature: 'AxisValueInput | None' = Field(default=None, description='(SAMPLE, EM_SPECIMEN, RIG_BATH) Its temperature, or that around it')
    section_thickness: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('section_thickness', 'sectionThickness'), serialization_alias='sectionThickness', default=None, description='(EM_SPECIMEN) What was taken off between one section and the next')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_SPECIMEN']"='EM_SPECIMEN', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, temperature: 'AxisValueInput | PlainValue | None'=None, section_thickness: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmStageInput(BaseModel):
    """The fields STAGE reads. Published for codegen; the wire type is the flat EmComponentInput"""
    kind: Literal['STAGE'] = Field(default='STAGE')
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
    def __init__(self, *, kind: "Literal['STAGE']"='STAGE', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, max_tilt: 'AngleCoercible | None'=None, cryo: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmStageSettingsInput(BaseModel):
    """The fields EM_STAGE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['EM_STAGE'] = Field(default='EM_STAGE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    x: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along x, as the stage reads')
    y: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along y, as the stage reads')
    z: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along z, as the stage reads')
    tilt: 'AxisValueInput | None' = Field(default=None, description="(MIRROR, EM_STAGE, CT_GANTRY) Its own tilt: a mirror's, a gantry's, or a stage's first (alpha). Not the angle the light met the sample at: a machine that says so makes a claim, in `stated`")
    second_tilt: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('second_tilt', 'secondTilt'), serialization_alias='secondTilt', default=None, description='(EM_STAGE) Its second tilt (beta)')
    rotation: 'AxisValueInput | None' = Field(default=None, description='(EM_STAGE) How it was turned in its plane')
    bias: 'AxisValueInput | None' = Field(default=None, description="(EM_STAGE) The specimen's own voltage, negative where it slows the beam")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['EM_STAGE']"='EM_STAGE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, x: 'AxisValueInput | PlainValue | None'=None, y: 'AxisValueInput | PlainValue | None'=None, z: 'AxisValueInput | PlainValue | None'=None, tilt: 'AxisValueInput | PlainValue | None'=None, second_tilt: 'AxisValueInput | PlainValue | None'=None, rotation: 'AxisValueInput | PlainValue | None'=None, bias: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FilterElementInput(BaseModel):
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

class FilterSettingsInput(BaseModel):
    """The fields FILTER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['FILTER'] = Field(default='FILTER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    band_min: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('band_min', 'bandMin'), serialization_alias='bandMin', default=None, description='(FILTER) Where the band it let through begins')
    band_max: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('band_max', 'bandMax'), serialization_alias='bandMax', default=None, description='(FILTER) Where the band it let through ends')
    transmission: 'AxisValueInput | None' = Field(default=None, description='(FILTER) The fraction let through, 0-1')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['FILTER']"='FILTER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, band_min: 'AxisValueInput | PlainValue | None'=None, band_max: 'AxisValueInput | PlainValue | None'=None, transmission: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GraphColorByInput(GraphColorByInputTrait, BaseModel):
    """The fields a GRAPH member of a colour picker entry reads: a per-node value the network collection itself carries. Published for codegen; the wire type is the flat NetworkColorByInput -- and only that one, because a mask and a mesh have no per-node values to read"""
    kind: Literal['GRAPH'] = Field(default='GRAPH')
    colormap: ColorMap | None = None
    min: float | None = None
    max: float | None = None
    label: str | None = None
    attribute: str
    target: Annotated[GraphTarget | None, GraphQLDefault('NODE')] = None
    'Default: NODE'

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})
    model_config = ConfigDict(frozen=True, extra='forbid')

class HoldInput(BaseModel):
    """The fields HOLD reads. Published for codegen; the wire type is the flat RecordingBlockInput"""
    kind: Literal['HOLD'] = Field(default='HOLD')
    where: tuple['SliceInput', ...] | None = Field(default=None, description='Only at these positions, e.g. every fifth frame. `stop` is excluded. Left out: at all')
    at: 'AxisValueInput | None' = Field(default=None, description="When it began, counted from the start of what is around it: a loop's turn, a hold, or at the outside the recording's `startedAt`. Can be negative. On an MR scanner, the middle of a pulse or a readout, counted from the middle of the first excitation: TE, and -TI")
    how: BlockOrder | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) How the blocks in `do` ran. Left out: UNKNOWN')
    do: tuple['RecordingBlockInput', ...] | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) The blocks in it. Those in a HOLD or a ROUTINE ran while it lasted. A ROUTINE without any ran once')
    combined: Combination | None = Field(default=None, description='(LOOP, HOLD, BLOCK) How the reads in it became one value, where several made the same data: the turns of a loop the data does not show, or several detectors. A RECONSTRUCTION around them says so by itself. Only what was done before the data was there; what was calculated from it later is a dataset of its own. Left out: nobody said')
    settings: tuple['SettingsInput', ...] = Field(description='(HOLD, READ) What was held, one entry per part. A READ has those of its own part. A setting a block further in holds differently is overruled there')
    duration: 'AxisValueInput | None' = Field(default=None, description='(HOLD, READ, ROUTINE) How long it took: an exposure, a pulse, a pixel, a search. A HOLD without one lasted as long as what is in it; with nothing in it, nobody said how long')
    role: HoldRole | None = Field(default=None, description="(HOLD) What it was for: a laser's DEPLETION, where the light path does not say, or an MR pulse's INVERSION")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['HOLD']"='HOLD', where: 'Iterable[SliceInput] | None'=None, at: 'AxisValueInput | PlainValue | None'=None, how: 'BlockOrder | None'=None, do: 'Iterable[RecordingBlockInput] | None'=None, combined: 'Combination | None'=None, settings: 'Iterable[SettingsInput]', duration: 'AxisValueInput | PlainValue | None'=None, role: 'HoldRole | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class IdentityTransformInput(BaseModel):
    """The fields an IDENTITY member of TransformInput reads -- only the discriminator, the map having no parameters. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['IDENTITY'] = Field(default='IDENTITY')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})
    model_config = ConfigDict(frozen=True, extra='forbid')

class LampElementInput(BaseModel):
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

class LampSettingsInput(BaseModel):
    """The fields LAMP reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['LAMP'] = Field(default='LAMP')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    wavelength: 'AxisValueInput | None' = Field(default=None, description='(LASER, LAMP) The wavelength it was tuned to')
    power: 'AxisValueInput | None' = Field(default=None, description='(LASER, LAMP) Its power. At zero it gave no light')
    intensity: 'AxisValueInput | None' = Field(default=None, description='(LASER, LAMP) Its share of full power, 0-1. At zero it gave no light')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LAMP']"='LAMP', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, wavelength: 'AxisValueInput | PlainValue | None'=None, power: 'AxisValueInput | PlainValue | None'=None, intensity: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LaserElementInput(BaseModel):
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

class LaserSettingsInput(BaseModel):
    """The fields LASER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['LASER'] = Field(default='LASER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    wavelength: 'AxisValueInput | None' = Field(default=None, description='(LASER, LAMP) The wavelength it was tuned to')
    power: 'AxisValueInput | None' = Field(default=None, description='(LASER, LAMP) Its power. At zero it gave no light')
    intensity: 'AxisValueInput | None' = Field(default=None, description='(LASER, LAMP) Its share of full power, 0-1. At zero it gave no light')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LASER']"='LASER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, wavelength: 'AxisValueInput | PlainValue | None'=None, power: 'AxisValueInput | PlainValue | None'=None, intensity: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensDerivedFromInput(BaseModel):
    """The fields a LENS derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['LENS'] = Field(default='LENS')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    lens: ID

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LENS']"='LENS', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, lens: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensElementInput(BaseModel):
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

class LensSettingsInput(BaseModel):
    """The fields LENS reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['LENS'] = Field(default='LENS')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LENS']"='LENS', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LightPathInstrumentInput(BaseModel):
    """The fields LIGHT_PATH reads. Published for codegen; the wire type is the flat RecordedWithInput"""
    kind: Literal['LIGHT_PATH'] = Field(default='LIGHT_PATH')
    light_path: 'LightPathInput' = Field(validation_alias=AliasChoices('light_path', 'lightPath'), serialization_alias='lightPath', description='(LIGHT_PATH) Every element the light could meet and every way it could go, for the whole dataset. A turret or wheel lists its `slots`. No element has a `config`')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})
    model_config = ConfigDict(frozen=True, extra='forbid')

class LinearValueInput(BaseModel):
    """The fields LINEAR reads. Published for codegen; the wire type is the flat AxisValueInput"""
    kind: Literal['LINEAR'] = Field(default='LINEAR')
    known_by: KnownBy | None = Field(validation_alias=AliasChoices('known_by', 'knownBy'), serialization_alias='knownBy', default=None, description='How it is known. In PIECES and a SUM it holds for every part that does not say so itself. Left out: nobody said. A setting both set and measured is stated as measured')
    axis: str = Field(description='(LINEAR) The axis it runs along')
    start: GenericQuantity = Field(description="(LINEAR) At the first position, e.g. '5 mW'")
    stop: GenericQuantity | None = Field(default=None, description='(LINEAR) At the last position. This or `step`')
    step: GenericQuantity | None = Field(default=None, description='(LINEAR) From one position to the next')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LINEAR']"='LINEAR', known_by: 'KnownBy | None'=None, axis: 'str', start: 'GenericQuantityCoercible', stop: 'GenericQuantityCoercible | None'=None, step: 'GenericQuantityCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ListValueInput(BaseModel):
    """The fields LIST reads. Published for codegen; the wire type is the flat AxisValueInput"""
    kind: Literal['LIST'] = Field(default='LIST')
    known_by: KnownBy | None = Field(validation_alias=AliasChoices('known_by', 'knownBy'), serialization_alias='knownBy', default=None, description='How it is known. In PIECES and a SUM it holds for every part that does not say so itself. Left out: nobody said. A setting both set and measured is stated as measured')
    axes: tuple[str, ...] = Field(description='(LIST) The axes it lists, the last one running fastest')
    numbers: tuple[float | None, ...] | None = Field(default=None, description='(LIST) One number per position; null where nobody knows')
    unit: str | None = Field(default=None, description='(LIST, LOOKUP) The unit of the numbers')
    texts: tuple[str | None, ...] | None = Field(default=None, description='(LIST) One name per position')
    flags: tuple[bool | None, ...] | None = Field(default=None, description='(LIST) One yes or no per position')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LIST']"='LIST', known_by: 'KnownBy | None'=None, axes: 'Iterable[str]', numbers: 'Iterable[float | None] | None'=None, unit: 'str | None'=None, texts: 'Iterable[str | None] | None'=None, flags: 'Iterable[bool | None] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LookupValueInput(BaseModel):
    """The fields LOOKUP reads. Published for codegen; the wire type is the flat AxisValueInput"""
    kind: Literal['LOOKUP'] = Field(default='LOOKUP')
    known_by: KnownBy | None = Field(validation_alias=AliasChoices('known_by', 'knownBy'), serialization_alias='knownBy', default=None, description='How it is known. In PIECES and a SUM it holds for every part that does not say so itself. Left out: nobody said. A setting both set and measured is stated as measured')
    dataset: ID = Field(description="(LOOKUP) The array dataset holding it. It follows that dataset's axes, which this one has under the same names and sizes; it cannot be deleted while it is used")
    unit: str | None = Field(default=None, description='(LIST, LOOKUP) The unit of the numbers')
    low: float = Field(description='(LOOKUP) The lowest number in it')
    high: float = Field(description='(LOOKUP) The highest number in it')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LOOKUP']"='LOOKUP', known_by: 'KnownBy | None'=None, dataset: 'IDCoercible', unit: 'str | None'=None, low: 'float', high: 'float') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LoopInput(BaseModel):
    """The fields LOOP reads. Published for codegen; the wire type is the flat RecordingBlockInput"""
    kind: Literal['LOOP'] = Field(default='LOOP')
    where: tuple['SliceInput', ...] | None = Field(default=None, description='Only at these positions, e.g. every fifth frame. `stop` is excluded. Left out: at all')
    at: 'AxisValueInput | None' = Field(default=None, description="When it began, counted from the start of what is around it: a loop's turn, a hold, or at the outside the recording's `startedAt`. Can be negative. On an MR scanner, the middle of a pulse or a readout, counted from the middle of the first excitation: TE, and -TI")
    how: BlockOrder | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) How the blocks in `do` ran. Left out: UNKNOWN')
    do: tuple['RecordingBlockInput', ...] | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) The blocks in it. Those in a HOLD or a ROUTINE ran while it lasted. A ROUTINE without any ran once')
    combined: Combination | None = Field(default=None, description='(LOOP, HOLD, BLOCK) How the reads in it became one value, where several made the same data: the turns of a loop the data does not show, or several detectors. A RECONSTRUCTION around them says so by itself. Only what was done before the data was there; what was calculated from it later is a dataset of its own. Left out: nobody said')
    over: tuple['SliceInput', ...] | None = Field(default=None, description="(LOOP) The axes it runs over, the slowest first, and which of their positions: the dataset's, or the raw ones of a RECONSTRUCTION around it. Or, when the data does not show it, a `name` or `times`")
    name: str | None = Field(default=None, description="(LOOP) What a loop the data does not show is called. With `times`, values in it can follow it as they follow an axis. (ROUTINE) What it is called, e.g. 'Autofocus'")
    times: int | None = Field(default=None, description='(LOOP) How often a loop the data does not show ran')
    every: 'AxisValueInput | None' = Field(default=None, description="(LOOP) From the start of one turn to the start of the next, e.g. '30 s'")
    starts: 'AxisValueInput | None' = Field(default=None, description="(LOOP) When each turn began, counted from the loop's start. This or `every`")
    ordered: bool | None = Field(default=None, description='(LOOP) False when nobody said in which order it went. Left out: from the first position to the last')
    triggered_by: ID | None = Field(validation_alias=AliasChoices('triggered_by', 'triggeredBy'), serialization_alias='triggeredBy', default=None, description="(LOOP) The id in `recordedWith` of what each turn waited for: a gate, a heartbeat's trace. Its turns then keep no pace, and an `every` is their average")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['LOOP']"='LOOP', where: 'Iterable[SliceInput] | None'=None, at: 'AxisValueInput | PlainValue | None'=None, how: 'BlockOrder | None'=None, do: 'Iterable[RecordingBlockInput] | None'=None, combined: 'Combination | None'=None, over: 'Iterable[SliceInput] | None'=None, name: 'str | None'=None, times: 'int | None'=None, every: 'AxisValueInput | PlainValue | None'=None, starts: 'AxisValueInput | PlainValue | None'=None, ordered: 'bool | None'=None, triggered_by: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MapAxisTransformInput(BaseModel):
    """The fields a MAP_AXIS member of TransformInput reads. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['MAP_AXIS'] = Field(default='MAP_AXIS')
    input_axes: tuple[str, ...] = Field(validation_alias=AliasChoices('input_axes', 'inputAxes'), serialization_alias='inputAxes')
    output_axes: tuple[str, ...] = Field(validation_alias=AliasChoices('output_axes', 'outputAxes'), serialization_alias='outputAxes')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MAP_AXIS']"='MAP_AXIS', input_axes: 'Iterable[str]', output_axes: 'Iterable[str]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MeshCollectionDerivedFromInput(BaseModel):
    """The fields a MESH_COLLECTION derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['MESH_COLLECTION'] = Field(default='MESH_COLLECTION')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    mesh_collection: ID = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MESH_COLLECTION']"='MESH_COLLECTION', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, mesh_collection: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MeshCollectionExportOfInput(BaseModel):
    """The fields a MESH_COLLECTION export link reads. Published for codegen; the wire type is the flat ExportOfInput"""
    kind: Literal['MESH_COLLECTION'] = Field(default='MESH_COLLECTION')
    series_identifier: str | None = Field(validation_alias=AliasChoices('series_identifier', 'seriesIdentifier'), serialization_alias='seriesIdentifier', default=None)
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    mesh_collection: ID = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MESH_COLLECTION']"='MESH_COLLECTION', series_identifier: 'str | None'=None, value_relation: 'ValueRelation | None'=None, mesh_collection: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MeshCollectionIdentifiesInput(BaseModel):
    """The fields a MESH_COLLECTION identification reads. Published for codegen; the wire type is the flat IdentificationInput"""
    kind: Literal['MESH_COLLECTION'] = Field(default='MESH_COLLECTION')
    name: str | None = None
    validity: PlacementValidity | None = None
    mesh_collection: ID = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MESH_COLLECTION']"='MESH_COLLECTION', name: 'str | None'=None, validity: 'PlacementValidity | None'=None, mesh_collection: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MeshObjectDerivedFromInput(BaseModel):
    """The fields a MESH_OBJECT derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['MESH_OBJECT'] = Field(default='MESH_OBJECT')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    mesh_collection: ID = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection')
    mesh_object: int = Field(validation_alias=AliasChoices('mesh_object', 'meshObject'), serialization_alias='meshObject')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MESH_OBJECT']"='MESH_OBJECT', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, mesh_collection: 'IDCoercible', mesh_object: 'int') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MirrorElementInput(BaseModel):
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

class MirrorSettingsInput(BaseModel):
    """The fields MIRROR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MIRROR'] = Field(default='MIRROR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    tilt: 'AxisValueInput | None' = Field(default=None, description="(MIRROR, EM_STAGE, CT_GANTRY) Its own tilt: a mirror's, a gantry's, or a stage's first (alpha). Not the angle the light met the sample at: a machine that says so makes a claim, in `stated`")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MIRROR']"='MIRROR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, tilt: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ModulatorSettingsInput(BaseModel):
    """The fields MODULATOR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MODULATOR'] = Field(default='MODULATOR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    open: 'AxisValueInput | None' = Field(default=None, description='(MODULATOR) Whether it let light through: a shutter, or a modulator used as one')
    angle: 'AxisValueInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, MR_GRADIENT, CT_GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")
    phase: 'AxisValueInput | None' = Field(default=None, description='(MODULATOR) How far its stripes were shifted; 360 deg is from one to the next')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MODULATOR']"='MODULATOR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, open: 'AxisValueInput | PlainValue | None'=None, angle: 'AxisValueInput | PlainValue | None'=None, phase: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrCoilInput(BaseModel):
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
    nuclei: Annotated[tuple[MrNucleus, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['COIL']"='COIL', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, coil_type: 'MrCoilType | None'=None, transmits: 'bool | None'=None, receives: 'bool | None'=None, channels: 'int | None'=None, nuclei: 'Iterable[MrNucleus] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrCoilSettingsInput(NamedValueSettingsInputTrait, BaseModel):
    """The fields MR_COIL reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MR_COIL'] = Field(default='MR_COIL')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    flip_angle: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('flip_angle', 'flipAngle'), serialization_alias='flipAngle', default=None, description='(MR_COIL) How far its pulse tipped the magnetization, as it was asked for')
    thickness: 'AxisValueInput | None' = Field(default=None, description='(MR_COIL) The thickness excited: a slice, or a slab')
    pixel_bandwidth: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('pixel_bandwidth', 'pixelBandwidth'), serialization_alias='pixelBandwidth', default=None, description="(MR_COIL) The readout bandwidth per pixel, e.g. '240 Hz'")
    elements: 'AxisValueInput | None' = Field(default=None, description="(MR_COIL) Which of its elements were used, as the scanner names them, e.g. 'HEA;HEP'")
    reference_voltage: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('reference_voltage', 'referenceVoltage'), serialization_alias='referenceVoltage', default=None, description="(MR_COIL) What it was calibrated to need for a standard pulse, e.g. '213.4 V'")
    selects: 'AxisValueInput | None' = Field(default=None, description='(MR_COIL) What its pulse excited alone: WATER, FAT')
    multiband_factor: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('multiband_factor', 'multibandFactor'), serialization_alias='multibandFactor', default=None, description='(MR_COIL) How many slices its pulse excited at once')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MR_COIL']"='MR_COIL', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, flip_angle: 'AxisValueInput | PlainValue | None'=None, thickness: 'AxisValueInput | PlainValue | None'=None, pixel_bandwidth: 'AxisValueInput | PlainValue | None'=None, elements: 'AxisValueInput | PlainValue | None'=None, reference_voltage: 'AxisValueInput | PlainValue | None'=None, selects: 'AxisValueInput | PlainValue | None'=None, multiband_factor: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrCustomComponentInput(BaseModel):
    """The fields a CUSTOM part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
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
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, settings: 'Iterable[SettingInput] | None'=None, custom_kind: 'str', description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrDiffuseStepInput(BaseModel):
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

class MrExciteStepInput(BaseModel):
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

class MrGradientInput(BaseModel):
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

class MrGradientSettingsInput(BaseModel):
    """The fields MR_GRADIENT reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MR_GRADIENT'] = Field(default='MR_GRADIENT')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    b_value: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('b_value', 'bValue'), serialization_alias='bValue', default=None, description="(MR_GRADIENT) How strongly it weighted diffusion, e.g. '1000 s/mm**2'. '0 s/mm**2': not at all")
    direction_x: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('direction_x', 'directionX'), serialization_alias='directionX', default=None, description="(MR_GRADIENT) The x of the unit gradient direction, in SCANNER space and not the image's")
    direction_y: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('direction_y', 'directionY'), serialization_alias='directionY', default=None, description="(MR_GRADIENT) The y of the unit gradient direction, in SCANNER space and not the image's")
    direction_z: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('direction_z', 'directionZ'), serialization_alias='directionZ', default=None, description="(MR_GRADIENT) The z of the unit gradient direction, in SCANNER space and not the image's")
    gradient_duration: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('gradient_duration', 'gradientDuration'), serialization_alias='gradientDuration', default=None, description='(MR_GRADIENT) How long each gradient lobe lasted (delta)')
    gradient_separation: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('gradient_separation', 'gradientSeparation'), serialization_alias='gradientSeparation', default=None, description="(MR_GRADIENT) The time between the lobes' leading edges (big delta)")
    velocity_encoding: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('velocity_encoding', 'velocityEncoding'), serialization_alias='velocityEncoding', default=None, description="(MR_GRADIENT) The speed that turns the phase by half a turn, e.g. '150 cm/s'")
    flow_compensated: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('flow_compensated', 'flowCompensated'), serialization_alias='flowCompensated', default=None, description='(MR_GRADIENT) Whether it was played so that steady flow leaves no trace')
    angle: 'AxisValueInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, MR_GRADIENT, CT_GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")
    trajectory: 'AxisValueInput | None' = Field(default=None, description='(MR_GRADIENT) The path it took through the frequencies: RECTILINEAR, RADIAL, SPIRAL')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MR_GRADIENT']"='MR_GRADIENT', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, b_value: 'AxisValueInput | PlainValue | None'=None, direction_x: 'AxisValueInput | PlainValue | None'=None, direction_y: 'AxisValueInput | PlainValue | None'=None, direction_z: 'AxisValueInput | PlainValue | None'=None, gradient_duration: 'AxisValueInput | PlainValue | None'=None, gradient_separation: 'AxisValueInput | PlainValue | None'=None, velocity_encoding: 'AxisValueInput | PlainValue | None'=None, flow_compensated: 'AxisValueInput | PlainValue | None'=None, angle: 'AxisValueInput | PlainValue | None'=None, trajectory: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrInstrumentInput(BaseModel):
    """The fields MR reads. Published for codegen; the wire type is the flat RecordedWithInput"""
    kind: Literal['MR'] = Field(default='MR')
    mr: 'MrRecordingInput' = Field(description='(MR) The scanner. Its pulses and echoes are in the `recording`, as holds and reads of its coils')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrMagnetInput(BaseModel):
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

class MrMagnetSettingsInput(BaseModel):
    """The fields MR_MAGNET reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MR_MAGNET'] = Field(default='MR_MAGNET')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MR_MAGNET']"='MR_MAGNET', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrPrepareStepInput(BaseModel):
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

class MrReadStepInput(BaseModel):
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

class MrRefocusStepInput(BaseModel):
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

class MrScannerInput(BaseModel):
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

class MrScannerSettingsInput(BaseModel):
    """The fields MR_SCANNER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MR_SCANNER'] = Field(default='MR_SCANNER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    imaging_frequency: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('imaging_frequency', 'imagingFrequency'), serialization_alias='imagingFrequency', default=None, description='(MR_SCANNER) The resonance frequency it was tuned to')
    nucleus: 'AxisValueInput | None' = Field(default=None, description='(MR_SCANNER) The nucleus it was tuned to: H1, H2, HE3, LI7, C13, O17, F19, NA23, P31, XE129')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MR_SCANNER']"='MR_SCANNER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, imaging_frequency: 'AxisValueInput | PlainValue | None'=None, nucleus: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrShimInput(BaseModel):
    """The fields a SHIM part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['SHIM'] = Field(default='SHIM')
    id: ID
    label: str | None = None
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SHIM']"='SHIM', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrShimSettingsInput(BaseModel):
    """The fields MR_SHIM reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MR_SHIM'] = Field(default='MR_SHIM')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MR_SHIM']"='MR_SHIM', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrSpoilStepInput(BaseModel):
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

class MrTableInput(BaseModel):
    """The fields a TABLE part reads. Published for codegen; the wire type is the flat MrComponentInput"""
    kind: Literal['TABLE'] = Field(default='TABLE')
    id: ID
    label: str | None = None
    manufacturer: str | None = None
    model: str | None = None
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None)

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['TABLE']"='TABLE', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrTableSettingsInput(BaseModel):
    """The fields MR_TABLE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['MR_TABLE'] = Field(default='MR_TABLE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    x: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along x, as the stage reads')
    y: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along y, as the stage reads')
    z: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along z, as the stage reads')
    patient_position: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('patient_position', 'patientPosition'), serialization_alias='patientPosition', default=None, description="(MR_TABLE, CT_TABLE) How the subject lay on it, as DICOM (0018,5100) names it, e.g. 'HFS' for head first, on the back")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['MR_TABLE']"='MR_TABLE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, x: 'AxisValueInput | PlainValue | None'=None, y: 'AxisValueInput | PlainValue | None'=None, z: 'AxisValueInput | PlainValue | None'=None, patient_position: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class NetworkCollectionIdentifiesInput(BaseModel):
    """The fields a NETWORK_COLLECTION identification reads. Published for codegen; the wire type is the flat IdentificationInput"""
    kind: Literal['NETWORK_COLLECTION'] = Field(default='NETWORK_COLLECTION')
    name: str | None = None
    validity: PlacementValidity | None = None
    network_collection: ID = Field(validation_alias=AliasChoices('network_collection', 'networkCollection'), serialization_alias='networkCollection')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['NETWORK_COLLECTION']"='NETWORK_COLLECTION', name: 'str | None'=None, validity: 'PlacementValidity | None'=None, network_collection: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class NetworkCollectionNodesIdentifiesInput(BaseModel):
    """The fields a NETWORK_COLLECTION_NODES identification reads. Published for codegen; the wire type is the flat IdentificationInput"""
    kind: Literal['NETWORK_COLLECTION_NODES'] = Field(default='NETWORK_COLLECTION_NODES')
    network_collection: ID = Field(validation_alias=AliasChoices('network_collection', 'networkCollection'), serialization_alias='networkCollection')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['NETWORK_COLLECTION_NODES']"='NETWORK_COLLECTION_NODES', network_collection: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ObjectiveElementInput(BaseModel):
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

class ObjectiveSettingsInput(BaseModel):
    """The fields OBJECTIVE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['OBJECTIVE'] = Field(default='OBJECTIVE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    focus: 'AxisValueInput | None' = Field(default=None, description='(OBJECTIVE) The focus drive, when the objective moves and not the stage')
    correction_collar: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('correction_collar', 'correctionCollar'), serialization_alias='correctionCollar', default=None, description="(OBJECTIVE) The correction collar, as the coverslip's thickness")
    iris: 'AxisValueInput | None' = Field(default=None, description='(OBJECTIVE) The diameter of its iris')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['OBJECTIVE']"='OBJECTIVE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, focus: 'AxisValueInput | PlainValue | None'=None, correction_collar: 'AxisValueInput | PlainValue | None'=None, iris: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class OtherElementInput(BaseModel):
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

class OtherSourceElementInput(BaseModel):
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

class PhasePlateSettingsInput(BaseModel):
    """The fields PHASE_PLATE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['PHASE_PLATE'] = Field(default='PHASE_PLATE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PHASE_PLATE']"='PHASE_PLATE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PiecesValueInput(BaseModel):
    """The fields PIECES reads. Published for codegen; the wire type is the flat AxisValueInput"""
    kind: Literal['PIECES'] = Field(default='PIECES')
    known_by: KnownBy | None = Field(validation_alias=AliasChoices('known_by', 'knownBy'), serialization_alias='knownBy', default=None, description='How it is known. In PIECES and a SUM it holds for every part that does not say so itself. Left out: nobody said. A setting both set and measured is stated as measured')
    pieces: tuple['PieceInput', ...] = Field(description='(PIECES) The parts, none overlapping another. Between them, nobody knows')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PIECES']"='PIECES', known_by: 'KnownBy | None'=None, pieces: 'Iterable[PieceInput]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PinholeElementInput(BaseModel):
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

class PinholeSettingsInput(BaseModel):
    """The fields PINHOLE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['PINHOLE'] = Field(default='PINHOLE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    diameter: 'AxisValueInput | None' = Field(default=None, description='(PINHOLE, APERTURE) Its diameter')
    inner_diameter: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('inner_diameter', 'innerDiameter'), serialization_alias='innerDiameter', default=None, description='(PINHOLE, APERTURE) Up to where a ring blocks the light')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['PINHOLE']"='PINHOLE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, diameter: 'AxisValueInput | PlainValue | None'=None, inner_diameter: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PolarizerElementInput(BaseModel):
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

class PolarizerSettingsInput(BaseModel):
    """The fields POLARIZER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['POLARIZER'] = Field(default='POLARIZER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    angle: 'AxisValueInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, MR_GRADIENT, CT_GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['POLARIZER']"='POLARIZER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, angle: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReadInput(BaseModel):
    """The fields READ reads. Published for codegen; the wire type is the flat RecordingBlockInput"""
    kind: Literal['READ'] = Field(default='READ')
    where: tuple['SliceInput', ...] | None = Field(default=None, description='Only at these positions, e.g. every fifth frame. `stop` is excluded. Left out: at all')
    at: 'AxisValueInput | None' = Field(default=None, description="When it began, counted from the start of what is around it: a loop's turn, a hold, or at the outside the recording's `startedAt`. Can be negative. On an MR scanner, the middle of a pulse or a readout, counted from the middle of the first excitation: TE, and -TI")
    part: ID | None = Field(default=None, description='(READ) The id in `recordedWith` of what made the data: a detector, a receiving coil, or an electrode or the headstage or amplifier behind it. Left out: not known which')
    gives: tuple[str, ...] | None = Field(default=None, description="(READ) The axes one readout makes at once: a camera's y and x, or the raw ones of a RECONSTRUCTION around it")
    into: tuple['SliceInput', ...] | None = Field(default=None, description='(READ) Which positions it made, along axes no loop around it runs over: its channel')
    settings: tuple['SettingsInput', ...] | None = Field(default=None, description='(HOLD, READ) What was held, one entry per part. A READ has those of its own part. A setting a block further in holds differently is overruled there')
    duration: 'AxisValueInput | None' = Field(default=None, description='(HOLD, READ, ROUTINE) How long it took: an exposure, a pulse, a pixel, a search. A HOLD without one lasted as long as what is in it; with nothing in it, nobody said how long')
    measured_at: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('measured_at', 'measuredAt'), serialization_alias='measuredAt', default=None, description="(READ) When each readout really began, counted from the recording's `startedAt`, whatever is around it. It wins over what the blocks add up to")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['READ']"='READ', where: 'Iterable[SliceInput] | None'=None, at: 'AxisValueInput | PlainValue | None'=None, part: 'IDCoercible | None'=None, gives: 'Iterable[str] | None'=None, into: 'Iterable[SliceInput] | None'=None, settings: 'Iterable[SettingsInput] | None'=None, duration: 'AxisValueInput | PlainValue | None'=None, measured_at: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReconstructionInput(BaseModel):
    """The fields RECONSTRUCTION reads. Published for codegen; the wire type is the flat RecordingBlockInput"""
    kind: Literal['RECONSTRUCTION'] = Field(default='RECONSTRUCTION')
    where: tuple['SliceInput', ...] | None = Field(default=None, description='Only at these positions, e.g. every fifth frame. `stop` is excluded. Left out: at all')
    at: 'AxisValueInput | None' = Field(default=None, description="When it began, counted from the start of what is around it: a loop's turn, a hold, or at the outside the recording's `startedAt`. Can be negative. On an MR scanner, the middle of a pulse or a readout, counted from the middle of the first excitation: TE, and -TI")
    how: BlockOrder | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) How the blocks in `do` ran. Left out: UNKNOWN')
    do: tuple['RecordingBlockInput', ...] | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) The blocks in it. Those in a HOLD or a ROUTINE ran while it lasted. A ROUTINE without any ran once')
    axes: tuple['RawAxisInput', ...] = Field(description="(RECONSTRUCTION) The axes that were read, at least one. They are known in the blocks in it only: loops run over them, reads make them, and values follow them. The dataset's axes they became are not")
    method: str | None = Field(default=None, description="(RECONSTRUCTION) What the calculation is called, e.g. 'GRAPPA' or 'iterative'")
    kernel: str | None = Field(default=None, description="(RECONSTRUCTION) Which filter it used, as the machine names it, e.g. 'B30f'")
    corrections: tuple[str, ...] | None = Field(default=None, description="(RECONSTRUCTION) What it corrected on the way, as the machine names it, e.g. 'DIS2D'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RECONSTRUCTION']"='RECONSTRUCTION', where: 'Iterable[SliceInput] | None'=None, at: 'AxisValueInput | PlainValue | None'=None, how: 'BlockOrder | None'=None, do: 'Iterable[RecordingBlockInput] | None'=None, axes: 'Iterable[RawAxisInput]', method: 'str | None'=None, kernel: 'str | None'=None, corrections: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigAmplifierInput(BaseModel):
    """The fields AMPLIFIER reads. Published for codegen; the wire type is the flat RigComponentInput"""
    kind: Literal['AMPLIFIER'] = Field(default='AMPLIFIER')
    id: ID = Field(description="Its id in the recording, e.g. 'headstage-1'")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name, e.g. 'MultiClamp 700B'")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['AMPLIFIER']"='AMPLIFIER', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigAmplifierSettingsInput(BaseModel):
    """The fields RIG_AMPLIFIER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['RIG_AMPLIFIER'] = Field(default='RIG_AMPLIFIER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    clamp: 'AxisValueInput | None' = Field(default=None, description='(RIG_HEADSTAGE, RIG_AMPLIFIER) What it held, and so what it left to the cell: VOLTAGE_CLAMP, CURRENT_CLAMP, ZERO_CURRENT')
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'AxisValueInput | None' = Field(default=None, description="(EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) The current of its beam, e.g. '50 pA', or of its tube, e.g. '250 mA', or what a cell was held at, e.g. '-50 pA'")
    gain: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD, RIG_HEADSTAGE, RIG_AMPLIFIER) Its gain')
    high_pass: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('high_pass', 'highPass'), serialization_alias='highPass', default=None, description="(RIG_HEADSTAGE, RIG_AMPLIFIER) What is slower than this it took out of the signal, e.g. '300 Hz'")
    low_pass: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('low_pass', 'lowPass'), serialization_alias='lowPass', default=None, description="(RIG_HEADSTAGE, RIG_AMPLIFIER) What is faster than this it took out of the signal, e.g. '10 kHz'")
    series_compensation: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('series_compensation', 'seriesCompensation'), serialization_alias='seriesCompensation', default=None, description='(RIG_HEADSTAGE, RIG_AMPLIFIER) The share of the series resistance it made up for, 0-1')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RIG_AMPLIFIER']"='RIG_AMPLIFIER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, clamp: 'AxisValueInput | PlainValue | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, current: 'AxisValueInput | PlainValue | None'=None, gain: 'AxisValueInput | PlainValue | None'=None, high_pass: 'AxisValueInput | PlainValue | None'=None, low_pass: 'AxisValueInput | PlainValue | None'=None, series_compensation: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigBathInput(BaseModel):
    """The fields BATH reads. Published for codegen; the wire type is the flat RigComponentInput"""
    kind: Literal['BATH'] = Field(default='BATH')
    id: ID = Field(description="Its id in the recording, e.g. 'headstage-1'")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name, e.g. 'MultiClamp 700B'")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['BATH']"='BATH', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigBathSettingsInput(NamedValueSettingsInputTrait, BaseModel):
    """The fields RIG_BATH reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['RIG_BATH'] = Field(default='RIG_BATH')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    temperature: 'AxisValueInput | None' = Field(default=None, description='(SAMPLE, EM_SPECIMEN, RIG_BATH) Its temperature, or that around it')
    solution: 'AxisValueInput | None' = Field(default=None, description='(RIG_BATH) The solution that ran through it, as the lab names it')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RIG_BATH']"='RIG_BATH', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, temperature: 'AxisValueInput | PlainValue | None'=None, solution: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigCustomComponentInput(BaseModel):
    """The fields CUSTOM reads. Published for codegen; the wire type is the flat RigComponentInput"""
    kind: Literal['CUSTOM'] = Field(default='CUSTOM')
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
    def __init__(self, *, kind: "Literal['CUSTOM']"='CUSTOM', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, settings: 'Iterable[SettingInput] | None'=None, custom_kind: 'str', description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigDigitizerInput(BaseModel):
    """The fields DIGITIZER reads. Published for codegen; the wire type is the flat RigComponentInput"""
    kind: Literal['DIGITIZER'] = Field(default='DIGITIZER')
    id: ID = Field(description="Its id in the recording, e.g. 'headstage-1'")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name, e.g. 'MultiClamp 700B'")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')
    bits: int | None = Field(default=None, description='(DIGITIZER) How many bits a sample has')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['DIGITIZER']"='DIGITIZER', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, bits: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigDigitizerSettingsInput(BaseModel):
    """The fields RIG_DIGITIZER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['RIG_DIGITIZER'] = Field(default='RIG_DIGITIZER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RIG_DIGITIZER']"='RIG_DIGITIZER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigElectrodeInput(BaseModel):
    """The fields ELECTRODE reads. Published for codegen; the wire type is the flat RigComponentInput"""
    kind: Literal['ELECTRODE'] = Field(default='ELECTRODE')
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
    def __init__(self, *, kind: "Literal['ELECTRODE']"='ELECTRODE', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None, electrode_type: 'RigElectrodeType | None'=None, resistance: 'ElectricalResistanceCoercible | None'=None, contacts: 'int | None'=None, filling: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigElectrodeSettingsInput(BaseModel):
    """The fields RIG_ELECTRODE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['RIG_ELECTRODE'] = Field(default='RIG_ELECTRODE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    x: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along x, as the stage reads')
    y: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along y, as the stage reads')
    z: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along z, as the stage reads')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RIG_ELECTRODE']"='RIG_ELECTRODE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, x: 'AxisValueInput | PlainValue | None'=None, y: 'AxisValueInput | PlainValue | None'=None, z: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigHeadstageInput(BaseModel):
    """The fields HEADSTAGE reads. Published for codegen; the wire type is the flat RigComponentInput"""
    kind: Literal['HEADSTAGE'] = Field(default='HEADSTAGE')
    id: ID = Field(description="Its id in the recording, e.g. 'headstage-1'")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name, e.g. 'MultiClamp 700B'")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['HEADSTAGE']"='HEADSTAGE', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigHeadstageSettingsInput(BaseModel):
    """The fields RIG_HEADSTAGE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['RIG_HEADSTAGE'] = Field(default='RIG_HEADSTAGE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    clamp: 'AxisValueInput | None' = Field(default=None, description='(RIG_HEADSTAGE, RIG_AMPLIFIER) What it held, and so what it left to the cell: VOLTAGE_CLAMP, CURRENT_CLAMP, ZERO_CURRENT')
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'AxisValueInput | None' = Field(default=None, description="(EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) The current of its beam, e.g. '50 pA', or of its tube, e.g. '250 mA', or what a cell was held at, e.g. '-50 pA'")
    gain: 'AxisValueInput | None' = Field(default=None, description='(DETECTOR, CCD, RIG_HEADSTAGE, RIG_AMPLIFIER) Its gain')
    high_pass: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('high_pass', 'highPass'), serialization_alias='highPass', default=None, description="(RIG_HEADSTAGE, RIG_AMPLIFIER) What is slower than this it took out of the signal, e.g. '300 Hz'")
    low_pass: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('low_pass', 'lowPass'), serialization_alias='lowPass', default=None, description="(RIG_HEADSTAGE, RIG_AMPLIFIER) What is faster than this it took out of the signal, e.g. '10 kHz'")
    series_compensation: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('series_compensation', 'seriesCompensation'), serialization_alias='seriesCompensation', default=None, description='(RIG_HEADSTAGE, RIG_AMPLIFIER) The share of the series resistance it made up for, 0-1')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RIG_HEADSTAGE']"='RIG_HEADSTAGE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, clamp: 'AxisValueInput | PlainValue | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, current: 'AxisValueInput | PlainValue | None'=None, gain: 'AxisValueInput | PlainValue | None'=None, high_pass: 'AxisValueInput | PlainValue | None'=None, low_pass: 'AxisValueInput | PlainValue | None'=None, series_compensation: 'AxisValueInput | PlainValue | None'=None) -> None:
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
    id: ID = Field(description="Its id in the recording, e.g. 'headstage-1'")
    label: str | None = Field(default=None, description='A display label')
    manufacturer: str | None = Field(default=None, description='Its maker')
    model: str | None = Field(default=None, description="The maker's model name, e.g. 'MultiClamp 700B'")
    serial_number: str | None = Field(validation_alias=AliasChoices('serial_number', 'serialNumber'), serialization_alias='serialNumber', default=None, description='Its serial number')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['STIMULATOR']"='STIMULATOR', id: 'IDCoercible', label: 'str | None'=None, manufacturer: 'str | None'=None, model: 'str | None'=None, serial_number: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RigStimulatorSettingsInput(BaseModel):
    """The fields RIG_STIMULATOR reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['RIG_STIMULATOR'] = Field(default='RIG_STIMULATOR')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    voltage: 'AxisValueInput | None' = Field(default=None, description="(DETECTOR, CCD, EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) Its voltage: a detector's, or what a source or a tube accelerated through, e.g. '300 kV', or what a cell was held at, e.g. '-70 mV'")
    current: 'AxisValueInput | None' = Field(default=None, description="(EM_SOURCE, EM_ION_COLUMN, CT_TUBE, RIG_HEADSTAGE, RIG_AMPLIFIER, RIG_STIMULATOR) The current of its beam, e.g. '50 pA', or of its tube, e.g. '250 mA', or what a cell was held at, e.g. '-50 pA'")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['RIG_STIMULATOR']"='RIG_STIMULATOR', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, voltage: 'AxisValueInput | PlainValue | None'=None, current: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RotationTransformInput(BaseModel):
    """The fields a ROTATION member of TransformInput reads. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['ROTATION'] = Field(default='ROTATION')
    affine: tuple[tuple[float, ...], ...]

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ROTATION']"='ROTATION', affine: 'Iterable[Iterable[float]]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RoutineInput(BaseModel):
    """The fields ROUTINE reads. Published for codegen; the wire type is the flat RecordingBlockInput"""
    kind: Literal['ROUTINE'] = Field(default='ROUTINE')
    where: tuple['SliceInput', ...] | None = Field(default=None, description='Only at these positions, e.g. every fifth frame. `stop` is excluded. Left out: at all')
    at: 'AxisValueInput | None' = Field(default=None, description="When it began, counted from the start of what is around it: a loop's turn, a hold, or at the outside the recording's `startedAt`. Can be negative. On an MR scanner, the middle of a pulse or a readout, counted from the middle of the first excitation: TE, and -TI")
    how: BlockOrder | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) How the blocks in `do` ran. Left out: UNKNOWN')
    do: tuple['RecordingBlockInput', ...] | None = Field(default=None, description='(LOOP, HOLD, BLOCK, RECONSTRUCTION, ROUTINE) The blocks in it. Those in a HOLD or a ROUTINE ran while it lasted. A ROUTINE without any ran once')
    name: str = Field(description="(LOOP) What a loop the data does not show is called. With `times`, values in it can follow it as they follow an axis. (ROUTINE) What it is called, e.g. 'Autofocus'")
    parts: tuple[ID, ...] = Field(description='(ROUTINE) The ids in `recordedWith` of everything that took part, at least one. That is not what the blocks in it name. What no part of the instrument did is not part of a recording')
    description: str | None = Field(default=None, description='(ROUTINE) How it was gone about, in your own words. Only of one that ran: a file that merely plans it does not say that it did')
    found: tuple['SettingsInput', ...] | None = Field(default=None, description='(ROUTINE) What it came up with, one entry per part: a value that follows `t` for one that kept looking. That is not how the part was set afterwards, which only a HOLD says')
    duration: 'AxisValueInput | None' = Field(default=None, description='(HOLD, READ, ROUTINE) How long it took: an exposure, a pulse, a pixel, a search. A HOLD without one lasted as long as what is in it; with nothing in it, nobody said how long')
    steps: tuple['RecordingBlockInput', ...] | None = Field(default=None, description='(ROUTINE) How it worked, where that is known. What they held and read is not taken for how the data was made: that is in `do`. A BLOCK of them says their order')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['ROUTINE']"='ROUTINE', where: 'Iterable[SliceInput] | None'=None, at: 'AxisValueInput | PlainValue | None'=None, how: 'BlockOrder | None'=None, do: 'Iterable[RecordingBlockInput] | None'=None, name: 'str', parts: 'Iterable[IDCoercible]', description: 'str | None'=None, found: 'Iterable[SettingsInput] | None'=None, duration: 'AxisValueInput | PlainValue | None'=None, steps: 'Iterable[RecordingBlockInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SampleElementInput(BaseModel):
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

class SampleSettingsInput(BaseModel):
    """The fields SAMPLE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['SAMPLE'] = Field(default='SAMPLE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    temperature: 'AxisValueInput | None' = Field(default=None, description='(SAMPLE, EM_SPECIMEN, RIG_BATH) Its temperature, or that around it')
    humidity: 'AxisValueInput | None' = Field(default=None, description='(SAMPLE) The relative humidity around it, 0-1')
    co2: 'AxisValueInput | None' = Field(default=None, description='(SAMPLE) The fraction of CO2 around it')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SAMPLE']"='SAMPLE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, temperature: 'AxisValueInput | PlainValue | None'=None, humidity: 'AxisValueInput | PlainValue | None'=None, co2: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScaleTransformInput(BaseModel):
    """The fields a SCALE member of TransformInput reads. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['SCALE'] = Field(default='SCALE')
    scale: tuple[float, ...]

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SCALE']"='SCALE', scale: 'Iterable[float]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScannerSettingsInput(BaseModel):
    """The fields SCANNER reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['SCANNER'] = Field(default='SCANNER')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    zoom: 'AxisValueInput | None' = Field(default=None, description='(SCANNER) The scan zoom')
    bidirectional: 'AxisValueInput | None' = Field(default=None, description='(SCANNER) Whether it scanned both ways')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SCANNER']"='SCANNER', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, zoom: 'AxisValueInput | PlainValue | None'=None, bidirectional: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ShutterElementInput(BaseModel):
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

class SparseColorByInput(SparseColorByInputTrait, BaseModel):
    """The fields a SPARSE member of a colour picker entry reads. Published for codegen; the wire type is the flat LabelColorByInput / MeshColorByInput / NetworkColorByInput"""
    kind: Literal['SPARSE'] = Field(default='SPARSE')
    colormap: ColorMap | None = None
    min: float | None = None
    max: float | None = None
    label: str | None = None
    lens: ID

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SPARSE']"='SPARSE', colormap: 'ColorMap | None'=None, min: 'float | None'=None, max: 'float | None'=None, label: 'str | None'=None, lens: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StageSettingsInput(BaseModel):
    """The fields STAGE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['STAGE'] = Field(default='STAGE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    x: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along x, as the stage reads')
    y: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along y, as the stage reads')
    z: 'AxisValueInput | None' = Field(default=None, description='(STAGE, MR_TABLE, EM_STAGE, CT_TABLE, RIG_ELECTRODE) Where it was along z, as the stage reads')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['STAGE']"='STAGE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, x: 'AxisValueInput | PlainValue | None'=None, y: 'AxisValueInput | PlainValue | None'=None, z: 'AxisValueInput | PlainValue | None'=None) -> None:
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

class SumValueInput(BaseModel):
    """The fields SUM reads. Published for codegen; the wire type is the flat AxisValueInput"""
    kind: Literal['SUM'] = Field(default='SUM')
    known_by: KnownBy | None = Field(validation_alias=AliasChoices('known_by', 'knownBy'), serialization_alias='knownBy', default=None, description='How it is known. In PIECES and a SUM it holds for every part that does not say so itself. Left out: nobody said. A setting both set and measured is stated as measured')
    values: tuple['AxisValueInput', ...] = Field(description='(SUM) What is added: two or more, no two along the same axis, of any kind but SUM and LOOKUP. What one axis adds depending on another is one LIST over both')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SUM']"='SUM', known_by: 'KnownBy | None'=None, values: 'Iterable[AxisValueInput | PlainValue]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class TableDatasetDerivedFromInput(BaseModel):
    """The fields a TABLE_DATASET derivation reads. Published for codegen; the wire type is the flat DerivedFromInput"""
    kind: Literal['TABLE_DATASET'] = Field(default='TABLE_DATASET')
    transform: 'TransformInput | None' = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    role: str | None = None
    table_dataset: ID = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['TABLE_DATASET']"='TABLE_DATASET', transform: 'TransformInput | None'=None, value_relation: 'ValueRelation | None'=None, role: 'str | None'=None, table_dataset: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class TableDatasetExportOfInput(BaseModel):
    """The fields a TABLE_DATASET export link reads. Published for codegen; the wire type is the flat ExportOfInput"""
    kind: Literal['TABLE_DATASET'] = Field(default='TABLE_DATASET')
    series_identifier: str | None = Field(validation_alias=AliasChoices('series_identifier', 'seriesIdentifier'), serialization_alias='seriesIdentifier', default=None)
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    table_dataset: ID = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset')

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['TABLE_DATASET']"='TABLE_DATASET', series_identifier: 'str | None'=None, value_relation: 'ValueRelation | None'=None, table_dataset: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class TableIdentifiesInput(BaseModel):
    """The fields a TABLE identification reads. Published for codegen; the wire type is the flat IdentificationInput"""
    kind: Literal['TABLE'] = Field(default='TABLE')
    table: ID

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['TABLE']"='TABLE', table: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class TranslationTransformInput(BaseModel):
    """The fields a TRANSLATION member of TransformInput reads. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['TRANSLATION'] = Field(default='TRANSLATION')
    translation: tuple[float, ...]

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['TRANSLATION']"='TRANSLATION', translation: 'Iterable[float]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UnmappableTransformInput(BaseModel):
    """The fields an UNMAPPABLE member of TransformInput reads. Published for codegen; the wire type is the flat TransformInput"""
    kind: Literal['UNMAPPABLE'] = Field(default='UNMAPPABLE')
    reason: str | None = None

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})
    model_config = ConfigDict(frozen=True, extra='forbid')

class WaveplateElementInput(BaseModel):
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

class WaveplateSettingsInput(BaseModel):
    """The fields WAVEPLATE reads. Published for codegen; the wire type is the flat SettingsInput"""
    kind: Literal['WAVEPLATE'] = Field(default='WAVEPLATE')
    part: ID = Field(description="The part's id in `recordedWith`")
    named: tuple['NamedSettingInput', ...] | None = Field(default=None, description="Settings under the maker's own names")
    in_beam: 'AxisValueInput | None' = Field(validation_alias=AliasChoices('in_beam', 'inBeam'), serialization_alias='inBeam', default=None, description='Whether the light, or the beam, went through it; out, it goes on as if the part were not there')
    angle: 'AxisValueInput | None' = Field(default=None, description="(POLARIZER, WAVEPLATE, MODULATOR, MR_GRADIENT, CT_GANTRY) How it was turned, or which way a modulator's stripes run. A gantry's, for projections, runs along their axis, and so does a gradient's for the spokes of a radial scan")

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['WAVEPLATE']"='WAVEPLATE', part: 'IDCoercible', named: 'Iterable[NamedSettingInput] | None'=None, in_beam: 'AxisValueInput | PlainValue | None'=None, angle: 'AxisValueInput | PlainValue | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AcquisitionMetadataInput(BaseModel):
    """Input type for acquisition metadata: what the source format said (a DICOM header, a BIDS sidecar, an ABF header), kept as a JSON object"""
    metadata_string: str = Field(validation_alias=AliasChoices('metadata_string', 'metadataString'), serialization_alias='metadataString', description='The acquisition metadata as a JSON string')
    format: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class AcquisitionWindowInput(BaseModel):
    """Input type for an acquisition window: when the data at an anchor's coordinates was acquired, from the first of it to the last"""
    start: datetime = Field(description='When the first of the data at these coordinates was acquired')
    end: datetime | None = Field(default=None, description='When the last of it was acquired. Defaults to start: one instant')
    model_config = ConfigDict(frozen=True, extra='forbid')

class AddAtlasVolumeInput(BaseModel):
    """Add a dataset to an atlas. An ANNOTATION volume must already key the structure table"""
    atlas: ID
    dataset: ID
    role: VolumeRole
    resolution: float | None = Field(default=None, description="Voxel size in the frame's length unit")

    @_signature_only
    def __init__(self, *, atlas: 'IDCoercible', dataset: 'IDCoercible', role: 'VolumeRole', resolution: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AddManyToCollaborationInput(BaseModel):
    """Objects to put in a collaboration at once: all of them, or none"""
    collaboration: ID = Field(description="The collaboration's key (lok's)")
    objects: tuple['CollaborationObjectRef', ...] = Field(description='What to put in; a whole before its parts')
    name: str | None = Field(default=None, description="The collaboration's name, kept here when these are the first things put in")

    @_signature_only
    def __init__(self, *, collaboration: 'IDCoercible', objects: 'Iterable[CollaborationObjectRef]', name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AdmittedByInput(BaseModel):
    """What a protocol role admits: entities of these kinds, of kinds in these categories, or of kinds carrying these tags. None given, anything"""
    kinds: tuple[ID, ...] | None = None
    categories: tuple[KindCategory, ...] | None = None
    tags: tuple[str, ...] | None = None

    @_signature_only
    def __init__(self, *, kinds: 'Iterable[IDCoercible] | None'=None, categories: 'Iterable[KindCategory] | None'=None, tags: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AmountInput(BaseModel):
    """An amount: a number in a unit"""
    value: float
    unit: str = Field(description='µl, mg, count')
    model_config = ConfigDict(frozen=True, extra='forbid')

class AnimationFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    created_through_task: str | None = Field(validation_alias=AliasChoices('created_through_task', 'createdThroughTask'), serialization_alias='createdThroughTask', default=None, description='Filter by the rekuest task id the item was created through')
    created_through: ID | None = Field(validation_alias=AliasChoices('created_through', 'createdThrough'), serialization_alias='createdThrough', default=None, description='Filter by the database ID of the task the item was created through (the `createdThrough { id }` field)')
    assigned_by: ID | None = Field(validation_alias=AliasChoices('assigned_by', 'assignedBy'), serialization_alias='assignedBy', default=None, description='Filter by the sub of the user that assigned the creating task')
    created_through_by: ID | None = Field(validation_alias=AliasChoices('created_through_by', 'createdThroughBy'), serialization_alias='createdThroughBy', default=None, description='Filter by the database ID of the user that assigned the creating task (the `createdThroughBy { id }` field)')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'AnimationFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'AnimationFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'AnimationFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    scene: ID | None = Field(default=None, description='Filter by the scene this tour flies through')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, search: 'str | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, created_through_task: 'str | None'=None, created_through: 'IDCoercible | None'=None, assigned_by: 'IDCoercible | None'=None, created_through_by: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'AnimationFilter | None'=None, or_: 'AnimationFilter | None'=None, not_: 'AnimationFilter | None'=None, distinct: 'bool | None'=None, scene: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AnimationWaypointInput(BaseModel):
    """One camera pose in a tour, and how the viewer travels to it. Its position in the tour is its position in the `waypoints` list -- there is no order field to pass"""
    camera: 'CameraStateInput' = Field(description='Where the camera is at this stop')
    name: str | None = Field(default=None, description='What this stop shows')
    duration_ms: int | None = Field(validation_alias=AliasChoices('duration_ms', 'durationMs'), serialization_alias='durationMs', default=None, description='How long the viewer takes to travel to this stop, in milliseconds')
    easing: Easing | None = Field(default=None, description='How the viewer eases the camera along that travel')
    model_config = ConfigDict(frozen=True, extra='forbid')

class AnnotationCollectionFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    key: DerivationKey | None = Field(default=None, description='Only what its app called this output (`mask`): the `key` it was created with. Roots carry `root`')
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'AnnotationCollectionFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'AnnotationCollectionFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'AnnotationCollectionFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple['DescriptorConstraintInput', ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    folder: ID | None = Field(default=None, description='Filter by the folder this annotation collection is filed in')
    folders: tuple[ID, ...] | None = Field(default=None, description='Filter by a list of folder IDs')
    scene: ID | None = Field(default=None, description='Filter by the scene this collection was minted for as its default drawing surface')
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None, description="Filter by the coordinate system the annotations are drawn in (the collection's own)")
    dataset: ID | None = Field(default=None, description='Filter by the dataset the shapes are drawn over, following the derivation edge')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, key: 'DerivationKey | None'=None, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'AnnotationCollectionFilter | None'=None, or_: 'AnnotationCollectionFilter | None'=None, not_: 'AnnotationCollectionFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, folder: 'IDCoercible | None'=None, folders: 'Iterable[IDCoercible] | None'=None, scene: 'IDCoercible | None'=None, coordinate_system: 'IDCoercible | None'=None, dataset: 'IDCoercible | None'=None, search: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AnnotationFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    description: 'StrFilterLookup | None' = None
    kind: AnnotationKindChoices | None = None
    and_: 'AnnotationFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'AnnotationFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'AnnotationFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple['DescriptorConstraintInput', ...] | None = Field(default=None, description="Filter to the annotations satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every annotation: `@mikro/annotation_kind` is the kind (named as the descriptor names it, e.g. PATH) and the axis counts are those of the collection's drawing space. A key annotations do not declare is refused rather than ignored")
    collection: ID | None = Field(default=None, description='Filter by the collection this annotation belongs to')
    indices: tuple[int, ...] | None = Field(default=None, description='Filter to the shapes with these indices: from a row of a table the collection keys back to its shape. Indices are unique per collection only, so pair it with `collection`')
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None, description="Filter by the coordinate system this annotation is drawn in (its collection's own)")
    judged_on: ID | None = Field(validation_alias=AliasChoices('judged_on', 'judgedOn'), serialization_alias='judgedOn', default=None, description='Filter to the shapes judged on this lens: the channel or layer a person drew them over. A stored fact, not geometry; `relatedTo` asks where shapes lie')
    judged_as: 'JudgedAsInput | None' = Field(validation_alias=AliasChoices('judged_as', 'judgedAs'), serialization_alias='judgedAs', default=None, description="Filter to the shapes a lens played this role for (`traced_on`): any lens, or the one named; any app's word, or one app's")
    origin: Origin | None = Field(default=None, description='Only shapes a person drew (JUDGED) or a function made (COMPUTED)')
    related_to: 'AnnotationRelationInput | None' = Field(validation_alias=AliasChoices('related_to', 'relatedTo'), serialization_alias='relatedTo', default=None, description="Filter to the annotations related to a lens, or to a dataset's whole lens, by `relation`. The mirror of `LensFilter.relatedTo`")
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    pinned_to: tuple['CoordinateInput', ...] | None = Field(validation_alias=AliasChoices('pinned_to', 'pinnedTo'), serialization_alias='pinnedTo', default=None, description="Filter to annotations pinned to every one of these coordinates, e.g. [{name: 't', value: 3}]. GIN-backed containment on the stored coordinate dict; an annotation that spans a coordinate does not match a pin on it")
    intersects: 'BoundingBoxInput | None' = Field(default=None, description='Filter to annotations whose intrinsic bounding box overlaps this box (GiST-backed). Only meaningful within one frame: pass `collection` or `coordinateSystem` alongside, and bound every axis of that frame -- a box of lower rank is refused rather than zero-filled on the missing coordinates')
    contains_point: tuple[float, ...] | None = Field(validation_alias=AliasChoices('contains_point', 'containsPoint'), serialization_alias='containsPoint', default=None, description='Filter to annotations whose intrinsic bounding box contains this point (GiST-backed). Only meaningful within one frame: pass `collection` or `coordinateSystem` alongside')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, description: 'StrFilterLookup | None'=None, kind: 'AnnotationKindChoices | None'=None, and_: 'AnnotationFilter | None'=None, or_: 'AnnotationFilter | None'=None, not_: 'AnnotationFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, collection: 'IDCoercible | None'=None, indices: 'Iterable[int] | None'=None, coordinate_system: 'IDCoercible | None'=None, judged_on: 'IDCoercible | None'=None, judged_as: 'JudgedAsInput | None'=None, origin: 'Origin | None'=None, related_to: 'AnnotationRelationInput | None'=None, search: 'str | None'=None, pinned_to: 'Iterable[CoordinateInput] | None'=None, intersects: 'BoundingBoxInput | Corners | None'=None, contains_point: 'Iterable[float] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AnnotationRelationInput(BaseModel):
    """The annotations related to a lens"""
    lens: ID | None = None
    dataset: ID | None = None
    relation: Annotated[AnnotationLensRelation | None, GraphQLDefault('OVERLAPS')] = None
    'Default: OVERLAPS'

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible | None'=None, dataset: 'IDCoercible | None'=None, relation: 'AnnotationLensRelation | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AnnotationSourceInput(BaseModel):
    """One thing a new shape was made from: a shape and how, or (`judgedFrom`) a lens it was judged on"""
    annotation: ID | None = None
    relation: AnnotationRelation | None = None
    lens: ID | None = None
    role: str | None = None
    reason: str | None = None

    @_signature_only
    def __init__(self, *, annotation: 'IDCoercible | None'=None, relation: 'AnnotationRelation | None'=None, lens: 'IDCoercible | None'=None, role: 'str | None'=None, reason: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AnnotationSpecInput(BaseModel):
    """One shape of a bulk draw: the per-annotation subset of CreateAnnotationInput, without the collection/scene target"""
    kind: AnnotationKind
    vectors: tuple[ThreeDVector, ...]
    stroke_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('stroke_color', 'strokeColor'), serialization_alias='strokeColor', default=None)
    fill_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('fill_color', 'fillColor'), serialization_alias='fillColor', default=None)
    name: str | None = None
    description: str | None = None
    coordinates: tuple['CoordinateInput', ...] | None = None
    stroke_width: float | None = Field(validation_alias=AliasChoices('stroke_width', 'strokeWidth'), serialization_alias='strokeWidth', default=None)
    filled: bool | None = None
    derived_from: tuple[AnnotationSourceInput, ...] | None = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    judged_from: tuple[AnnotationSourceInput, ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    index: int | None = None

    @_signature_only
    def __init__(self, *, kind: 'AnnotationKind', vectors: 'Iterable[ThreeDVector]', stroke_color: 'Iterable[int] | None'=None, fill_color: 'Iterable[int] | None'=None, name: 'str | None'=None, description: 'str | None'=None, coordinates: 'Iterable[CoordinateInput] | None'=None, stroke_width: 'float | None'=None, filled: 'bool | None'=None, derived_from: 'Iterable[AnnotationSourceInput] | None'=None, judged_from: 'Iterable[AnnotationSourceInput] | None'=None, index: 'int | None'=None) -> None:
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

class ApplyScheduleInput(BaseModel):
    """Plan a schedule for entities: from `start`, or (left out) from the event each was made by, its birth"""
    template: ID
    entities: tuple[ID, ...]
    start: datetime | None = None
    assignee: ID | None = None
    project: ID | None = None

    @_signature_only
    def __init__(self, *, template: 'IDCoercible', entities: 'Iterable[IDCoercible]', start: 'datetime | None'=None, assignee: 'IDCoercible | None'=None, project: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ArchiveProjectInput(BaseModel):
    """Archive a project: read-only and out of lists until unarchived"""
    id: ID
    reason: str | None = Field(default=None, description='Why: the work ended, the project moved, ...')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', reason: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ArrayDatasetFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    key: DerivationKey | None = Field(default=None, description='Only what its app called this output (`mask`): the `key` it was created with. Roots carry `root`')
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring) or by the meaning of the query against name and description. Ranked: an exact match, then a prefix, then other textual matches by trigram similarity, then by meaning; an explicit `ordering` replaces that ranking')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    created_through_task: str | None = Field(validation_alias=AliasChoices('created_through_task', 'createdThroughTask'), serialization_alias='createdThroughTask', default=None, description='Filter by the rekuest task id the item was created through')
    created_through: ID | None = Field(validation_alias=AliasChoices('created_through', 'createdThrough'), serialization_alias='createdThrough', default=None, description='Filter by the database ID of the task the item was created through (the `createdThrough { id }` field)')
    assigned_by: ID | None = Field(validation_alias=AliasChoices('assigned_by', 'assignedBy'), serialization_alias='assignedBy', default=None, description='Filter by the sub of the user that assigned the creating task')
    created_through_by: ID | None = Field(validation_alias=AliasChoices('created_through_by', 'createdThroughBy'), serialization_alias='createdThroughBy', default=None, description='Filter by the database ID of the user that assigned the creating task (the `createdThroughBy { id }` field)')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    description: 'StrFilterLookup | None' = None
    and_: 'ArrayDatasetFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'ArrayDatasetFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'ArrayDatasetFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple['DescriptorConstraintInput', ...] | None = Field(default=None, description='Filter to the datasets satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every dataset (`@mikro/value_kind` restored whenever a derivation edge leaving it is drawn). A key datasets do not declare is refused rather than ignored')
    instrument: ID | None = Field(default=None, description='Only the datasets acquired on this instrument: a state of its modality at one of their anchors names it')
    part: ID | None = Field(default=None, description='Only the datasets acquired on an instrument with this part (or a part merged into it): it was in the instrument, whether or not a channel used it')
    setup: ID | None = Field(default=None, description='Only the datasets acquired on any revision of this setup')
    fits: tuple['FitsConstraintInput', ...] | None = Field(default=None, description="Only objects at least one of these implementations can handle: their `Fits` as `Implementation.fits.compiledPath`, with their agent's hardware.")
    folder: ID | None = Field(default=None, description='Filter by the folder this dataset is filed in')
    folders: tuple[ID, ...] | None = Field(default=None, description='Filter by a list of folder IDs')
    spec: tuple[ArrayDatasetSpec, ...] | None = Field(default=None, description='Filter to datasets satisfying every one of these specs, e.g. [VOLUME, TIMESERIES] for 3D timelapses. Materialized at creation from the axes of the intrinsic coordinate system and the level-0 shape; an axis counts only when it has more than one position, so a stack of one plane is an IMAGE and a single frame is not a TIMESERIES (use `hasAxisTypes` to ask whether an axis is declared at all). A dataset carries one spatial spec (by how many such SPACE axes it has) plus a modifier per non-spatial axis type it has more than one position along (TIMESERIES, MULTICHANNEL, SPECTRAL, FLIM, DISPLACEMENT_FIELD, COORDINATE_FIELD, INDEXED), and TRACE when it is a curve along one measured axis -- `[TRACE]` finds what a chart can draw whole. Two spatial specs together match nothing')
    has_axis_types: tuple[AxisType, ...] | None = Field(validation_alias=AliasChoices('has_axis_types', 'hasAxisTypes'), serialization_alias='hasAxisTypes', default=None, description='Filter to datasets whose intrinsic coordinate system carries every one of these axis types, e.g. [TIME, CHANNEL]. The raw form of `spec`: it asks whether an axis is declared at all, where a spec counts it only when it has more than one position')
    axes: tuple['AxisConstraintInput', ...] | None = Field(default=None, description='Filter to datasets whose axes match every one of these: [{type: SPACE, size: {gte: 512}, count: {gte: 2}}] for at least two spatial axes of 512 or more pixels, [{type: TIME, count: {exact: 0}}] for none in time. Read off the intrinsic system and the full-resolution shape')
    source_compression: SourceCompression | None = Field(validation_alias=AliasChoices('source_compression', 'sourceCompression'), serialization_alias='sourceCompression', default=None, description='Only the datasets said to be this: what compression had done to their values before they came here. One nobody said anything of is neither')
    multiscale: bool | None = Field(default=None, description='Filter by whether the dataset carries a resolution pyramid: true for the multiscale ones, false for those with a single level')
    has_physical_space: bool | None = Field(validation_alias=AliasChoices('has_physical_space', 'hasPhysicalSpace'), serialization_alias='hasPhysicalSpace', default=None, description="Filter by whether the dataset has an edge into a space with real units. False finds the data that is still only pixels, with no pixel size or stage pose recorded. Unrelated to a phasor histogram's `calibrated`, which is about reference correction")
    scene: ID | None = Field(default=None, description="Filter to datasets rendered in this scene, through their lenses' layers. What is actually staged there -- for what merely could be, use `placeableIn`")
    placeable_in: ID | None = Field(validation_alias=AliasChoices('placeable_in', 'placeableIn'), serialization_alias='placeableIn', default=None, description='Filter to datasets placeable into this coordinate system: those with a lens whose space reaches it across steps that compose into one affine map, walking the transformation edges. A route crossing a FIELD is not one -- it relates the two spaces by the values of an array, which no renderer can draw with, so such a dataset is not offered and `createLayer` would refuse it. Takes a *space*, not a scene, because that is all the answer depends on -- every scene over one world offers the same candidates. Pass `scene.worldCoordinateSystem.id` to ask it of a scene. What could be staged there -- for what already is, use `scene`')
    derived_from: ID | None = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None, description='Filter to the datasets computed from this one -- the deconvolutions, segmentations and projections that named a space of it as their parent. Every child, not just the ones it places: a fusion that named it second is listed, and so is a child whose derivation is UNMAPPABLE, since it still came from here')
    descendant_of: 'DescendantOfInput | None' = Field(validation_alias=AliasChoices('descendant_of', 'descendantOf'), serialization_alias='descendantOf', default=None, description="Filter to the datasets computed from a dataset (or a lens' dataset), transitively: its children, theirs, down to `depth`. `derivedFrom` is the one-hop case")
    segmentation: SegmentationKind | None = Field(default=None, description='Filter to the datasets with an anchor recording a segmentation of this kind: the instance or semantic label maps')
    labelled_by: AnnotationKind | None = Field(validation_alias=AliasChoices('labelled_by', 'labelledBy'), serialization_alias='labelledBy', default=None, description='Filter to the label maps whose values are shapes of this kind: a derivation edge of theirs names shapes with the label each became (`DerivedFromInput.labels`), e.g. PATH for an instance map with one id per traced path')
    not_derived: bool | None = Field(validation_alias=AliasChoices('not_derived', 'notDerived'), serialization_alias='notDerived', default=None, description="Filter for datasets that were acquired rather than computed: true for the roots, those with no derivation edge into another dataset's space")
    source_file: ID | None = Field(validation_alias=AliasChoices('source_file', 'sourceFile'), serialization_alias='sourceFile', default=None, description='Filter to the datasets converted from this file -- every series of it, unless `sourceSeriesIdentifier` narrows that. A file link, not a derivation: this asks which bytes the arrays were read out of, where `derivedFrom` asks which data they were computed from. A dataset can honestly answer both')
    source_series_identifier: str | None = Field(validation_alias=AliasChoices('source_series_identifier', 'sourceSeriesIdentifier'), serialization_alias='sourceSeriesIdentifier', default=None, description='Filter to the datasets converted from one series of a file. Pair it with `sourceFile`; alone it matches that series identifier in any file')
    has_source_file: bool | None = Field(validation_alias=AliasChoices('has_source_file', 'hasSourceFile'), serialization_alias='hasSourceFile', default=None, description='Filter by whether the dataset was converted out of a file: true for the series a converter read from an upload, false for data written straight in (by an app, an agent, a script). Pair `false` with `notDerived` for the acquired data that came without a file')
    acquired_after: datetime | None = Field(validation_alias=AliasChoices('acquired_after', 'acquiredAfter'), serialization_alias='acquiredAfter', default=None, description='Filter to datasets acquired, at least in part, after this moment: their `acquisitionEnd` is at or after it. With `acquiredBefore`, the datasets whose acquisition overlaps the window. A dataset with no stated acquisition time never matches')
    acquired_before: datetime | None = Field(validation_alias=AliasChoices('acquired_before', 'acquiredBefore'), serialization_alias='acquiredBefore', default=None, description='Filter to datasets acquired, at least in part, before this moment: their `acquisitionStart` is at or before it. With `acquiredAfter`, the datasets whose acquisition overlaps the window. A dataset with no stated acquisition time never matches')
    has_derivation_conflicts: bool | None = Field(validation_alias=AliasChoices('has_derivation_conflicts', 'hasDerivationConflicts'), serialization_alias='hasDerivationConflicts', default=None, description="Filter by whether the dataset's anchors contradict each other: true finds the nonsensical metadata (`derivationConflicts`), false the consistent")
    has_default_scene: bool | None = Field(validation_alias=AliasChoices('has_default_scene', 'hasDefaultScene'), serialization_alias='hasDefaultScene', default=None, description='Filter by whether the dataset nominates a scene to open (through its whole lens). False finds the ones with no thumbnail')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, key: 'DerivationKey | None'=None, ids: 'Iterable[IDCoercible] | None'=None, search: 'str | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, created_through_task: 'str | None'=None, created_through: 'IDCoercible | None'=None, assigned_by: 'IDCoercible | None'=None, created_through_by: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, description: 'StrFilterLookup | None'=None, and_: 'ArrayDatasetFilter | None'=None, or_: 'ArrayDatasetFilter | None'=None, not_: 'ArrayDatasetFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, instrument: 'IDCoercible | None'=None, part: 'IDCoercible | None'=None, setup: 'IDCoercible | None'=None, fits: 'Iterable[FitsConstraintInput] | None'=None, folder: 'IDCoercible | None'=None, folders: 'Iterable[IDCoercible] | None'=None, spec: 'Iterable[ArrayDatasetSpec] | None'=None, has_axis_types: 'Iterable[AxisType] | None'=None, axes: 'Iterable[AxisConstraintInput] | None'=None, source_compression: 'SourceCompression | None'=None, multiscale: 'bool | None'=None, has_physical_space: 'bool | None'=None, scene: 'IDCoercible | None'=None, placeable_in: 'IDCoercible | None'=None, derived_from: 'IDCoercible | None'=None, descendant_of: 'DescendantOfInput | None'=None, segmentation: 'SegmentationKind | None'=None, labelled_by: 'AnnotationKind | None'=None, not_derived: 'bool | None'=None, source_file: 'IDCoercible | None'=None, source_series_identifier: 'str | None'=None, has_source_file: 'bool | None'=None, acquired_after: 'datetime | None'=None, acquired_before: 'datetime | None'=None, has_derivation_conflicts: 'bool | None'=None, has_default_scene: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AtlasFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    id: ID | None = None
    reference: 'StrFilterLookup | None' = None
    key: 'StrFilterLookup | None' = None
    and_: 'AtlasFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'AtlasFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'AtlasFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple['DescriptorConstraintInput', ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    frame: ID | None = Field(default=None, description='Only atlases over this frame')
    species: ID | None = Field(default=None, description='Only atlases of this species (an entity kind)')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, id: 'IDCoercible | None'=None, reference: 'StrFilterLookup | None'=None, key: 'StrFilterLookup | None'=None, and_: 'AtlasFilter | None'=None, or_: 'AtlasFilter | None'=None, not_: 'AtlasFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, search: 'str | None'=None, frame: 'IDCoercible | None'=None, species: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AttributeConditionInput(BaseModel):
    """An attribute the picked entities hold: this value"""
    attribute: str
    equals: Any
    model_config = ConfigDict(frozen=True, extra='forbid')

class AutoVisualizeInput(BaseModel):
    """Show a coordinate system, or one lens, without choosing how. A space with exactly one metric, unit-carrying axis becomes a chart; a space of two enumerating axes (genes against cells, objects against channels) a grid; any other space with a time or space axis a scene; a table lens whose rows have no place a chart of its measurements' values. Over a `coordinateSystem`, either is bootstrapped from what already resides in the space; over a `lens`, it shows that lens' selection and nothing else of its container, in the space `world` names or the one its axes call for (its own, or one it is registered into, see `visualizationOptions`). Both use that kind's default policy and register nothing into any space. Provide exactly one of the two. For a say in the kind or the policy, use `createChartFromCoordinateSystem`, `createSceneFromCoordinateSystem` or `createSceneFromLens`"""
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None)
    lens: ID | None = None
    world: ID | None = None
    name: str | None = None

    @_signature_only
    def __init__(self, *, coordinate_system: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, world: 'IDCoercible | None'=None, name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AxisAnchorInput(BaseModel):
    """Input type for an axis anchor, which pins one axis to one discrete position"""
    axis: str
    value: int
    model_config = ConfigDict(frozen=True, extra='forbid')

class AxisConstraintInput(BaseModel):
    """An axis a dataset must have (of its intrinsic system): its type or name, how many positions it has, and how many such axes"""
    type: AxisType | None = Field(default=None, description='Its type: SPACE, TIME, CHANNEL...')
    name: str | None = Field(default=None, description="Its name, ignoring case: 'z', 'c'")
    size: 'IntRangeInput | None' = Field(default=None, description='How many positions it has at full resolution: {gte: 512} for at least 512 pixels, {gt: 1} for more than one plane')
    count: 'IntRangeInput | None' = Field(default=None, description='How many of its axes match; left out, at least one. {gte: 3} for three such, {exact: 0} for none')
    model_config = ConfigDict(frozen=True, extra='forbid')

class AxisInput(AxisInputTrait, BaseModel):
    """Input type for one structural axis of a dataset's pixel grid: its name and its semantic kind. Units and spacings do not belong here -- they belong to a physical space, a separate coordinate system plus one edge"""
    name: str
    type: AxisType
    metric_group: str | None = Field(validation_alias=AliasChoices('metric_group', 'metricGroup'), serialization_alias='metricGroup', default=None)
    long_name: str | None = Field(validation_alias=AliasChoices('long_name', 'longName'), serialization_alias='longName', default=None)
    description: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
AxisValueInput = Annotated[ConstantValueInput | LinearValueInput | ListValueInput | LookupValueInput | PiecesValueInput | SumValueInput, Field(discriminator='kind'), BeforeValidator(axis_value)]

class BarcodedInput(BaseModel):
    """How the code on each one's label is drawn"""
    symbology: Annotated[BarcodeSymbology | None, GraphQLDefault('DATA_MATRIX')] = Field(default=None, description='DATA_MATRIX (the smallest: tubes) or QR')
    'DATA_MATRIX (the smallest: tubes) or QR\nDefault: DATA_MATRIX'
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputFluoresces(BaseModel):
    """'fluoresces' variant of the @oneOf input 'BehaviourInput'"""
    fluoresces: 'FluorescesInput'
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputStains(BaseModel):
    """It absorbs light: hematoxylin, eosin, DAB"""
    stains: 'StainsInput' = Field(description='It absorbs light: hematoxylin, eosin, DAB')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputBinds(BaseModel):
    """A kind it binds by affinity: MAP2 for a primary, MouseIgG for an anti-mouse secondary, DNA for DAPI"""
    binds: ID = Field(description='A kind it binds by affinity: MAP2 for a primary, MouseIgG for an anti-mouse secondary, DNA for DAPI')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputBears(BaseModel):
    """A kind it bears covalently: a conjugate's dye, the IgG of the species an antibody was raised in"""
    bears: ID = Field(description="A kind it bears covalently: a conjugate's dye, the IgG of the species an antibody was raised in")
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputExpires(BaseModel):
    """The day every one of its entities expires"""
    expires: date = Field(description='The day every one of its entities expires')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputRelates(BaseModel):
    """Every one relates to a kind, by a curated relation type"""
    relates: 'RelatesInput' = Field(description='Every one relates to a kind, by a curated relation type')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputStorable(BaseModel):
    """Every one is stored, kept like this (-20 °C, protected from light); where each one is, is its placement"""
    storable: 'StorableInput' = Field(description='Every one is stored, kept like this (-20 °C, protected from light); where each one is, is its placement')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputOrderable(BaseModel):
    """It can be ordered: one vendor's offer (a kind may have several)"""
    orderable: 'OrderableInput' = Field(description="It can be ordered: one vendor's offer (a kind may have several)")
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputEach(BaseModel):
    """Different for each of its entities: a reporter mouse bears its own YFP, each lot expires on its own day, each cell synapses onto cells of its own"""
    each: 'EachOwnInput' = Field(description='Different for each of its entities: a reporter mouse bears its own YFP, each lot expires on its own day, each cell synapses onto cells of its own')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputIdentifiable(BaseModel):
    """Each one is a person (a specimen kind, before its first entity): the server names it by this template"""
    identifiable: 'IdentifiableInput' = Field(description='Each one is a person (a specimen kind, before its first entity): the server names it by this template')
    model_config = ConfigDict(frozen=True, extra='forbid')

class BehaviourInputBarcoded(BaseModel):
    """Each one carries a code on its label: a new one gets its own, unless made with a `reference`"""
    barcoded: BarcodedInput = Field(description='Each one carries a code on its label: a new one gets its own, unless made with a `reference`')
    model_config = ConfigDict(frozen=True, extra='forbid')
BehaviourInput = BehaviourInputFluoresces | BehaviourInputStains | BehaviourInputBinds | BehaviourInputBears | BehaviourInputExpires | BehaviourInputRelates | BehaviourInputStorable | BehaviourInputOrderable | BehaviourInputEach | BehaviourInputIdentifiable | BehaviourInputBarcoded

class BindSetupFrameInput(BaseModel):
    """Make a space a setup's own frame: its stage, its bore"""
    setup: ID
    frame: ID = Field(description='The coordinate system')

    @_signature_only
    def __init__(self, *, setup: 'IDCoercible', frame: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BindSpecimenFrameInput(BaseModel):
    """Bind a frame to a specimen: the specimen at that event, in 3D. Its first frame becomes its main one"""
    entity: ID
    frame: ID = Field(description='The coordinate system')
    event: ID | None = Field(default=None, description='When: the session it was measured at')
    main: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None, description='Make it the main frame its other frames align to')
    'Make it the main frame its other frames align to\nDefault: False'

    @_signature_only
    def __init__(self, *, entity: 'IDCoercible', frame: 'IDCoercible', event: 'IDCoercible | None'=None, main: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BlindAttributesInput(BaseModel):
    """Attributes of a kind blinded users are kept from, on the members and their parts"""
    kind: ID = Field(description='The kind (its id)')
    attributes: tuple[str, ...]

    @_signature_only
    def __init__(self, *, kind: 'IDCoercible', attributes: 'Iterable[str]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BlindToInput(BaseModel):
    """A protocol blinded users are kept from: USED hides its values and what was applied (and `roles`), ALL its events"""
    protocol: ID
    hide: Annotated[BlindHide | None, GraphQLDefault('USED')] = None
    'Default: USED'
    roles: tuple[str, ...] | None = Field(default=None, description='Roles withheld besides the IN ones (USED)')

    @_signature_only
    def __init__(self, *, protocol: 'IDCoercible', hide: 'BlindHide | None'=None, roles: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BoundingBoxInput(RangeInputTrait, BaseModel):
    """An axis-aligned box as a min and a max corner, in the coordinate order of the frame it is asked in"""
    min: tuple[float, ...]
    max: tuple[float, ...]

    @_signature_only
    def __init__(self, *, min: 'Iterable[float]', max: 'Iterable[float]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CameraNominalInput(BaseModel):
    """What CCD is sold as. Published for codegen; the wire type is the flat NominalInput"""
    pixel_size: Length | None = Field(validation_alias=AliasChoices('pixel_size', 'pixelSize'), serialization_alias='pixelSize', default=None, description="A camera's physical pixel, unbinned")
    width: int | None = Field(default=None, description='Pixels across')
    height: int | None = Field(default=None, description='Pixels down')
    modes: tuple[DetectorMode, ...] | None = Field(default=None, description='The modes a detector or camera can work in. One: it can only ever work in that')

    @_signature_only
    def __init__(self, *, pixel_size: 'LengthCoercible | None'=None, width: 'int | None'=None, height: 'int | None'=None, modes: 'Iterable[DetectorMode] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CameraStateInput(BaseModel):
    """Where a viewer's camera is in a scene, and how it is looking at it. Give the flat view, the volumetric view, or both -- one pose serves either, and `Scene.preferredView` picks which a viewer opens. Every number is read against the scene's world coordinate system, whose axes carry the units, so they are bare numbers here"""
    position: Any = Field(description="Where the camera is centred, keyed by the world's axis names. Keyed rather than a positional list because the world's axes are named and a tour through a timelapse moves in t as much as in z -- a list would silently depend on axis order. Axes the pose does not name are left wherever the viewer already had them.")
    cross_section_orientation: tuple[float, ...] | None = Field(validation_alias=AliasChoices('cross_section_orientation', 'crossSectionOrientation'), serialization_alias='crossSectionOrientation', default=None, description="The flat view's orientation, as a quaternion. Null to leave it to the viewer.")
    cross_section_scale: float | None = Field(validation_alias=AliasChoices('cross_section_scale', 'crossSectionScale'), serialization_alias='crossSectionScale', default=None, description="The flat view's zoom, in world units per screen pixel. Null to leave it to the viewer.")
    projection_orientation: tuple[float, ...] | None = Field(validation_alias=AliasChoices('projection_orientation', 'projectionOrientation'), serialization_alias='projectionOrientation', default=None, description="The volumetric view's orientation, as a quaternion. Null to leave it to the viewer.")
    projection_scale: float | None = Field(validation_alias=AliasChoices('projection_scale', 'projectionScale'), serialization_alias='projectionScale', default=None, description="The volumetric view's zoom, in world units per screen pixel. Null to leave it to the viewer.")

    @_signature_only
    def __init__(self, *, position: 'Any', cross_section_orientation: 'Iterable[float] | None'=None, cross_section_scale: 'float | None'=None, projection_orientation: 'Iterable[float] | None'=None, projection_scale: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChangeFolderInput(BaseModel):
    """Input for changing an existing folder's name or parent"""
    name: str = Field(description='The name of the folder')
    parent: ID | None = Field(default=None, description='The ID of the parent folder to nest this folder under')
    id: ID = Field(description='The ID of the folder to change')

    @_signature_only
    def __init__(self, *, name: 'str', parent: 'IDCoercible | None'=None, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChangerSlotInput(BaseModel):
    """One slot of a turret, wheel or slider"""
    name: str = Field(description='What the machine calls it')
    holds: 'LightPathElementInput | None' = Field(default=None, description='What is in it. Leave it out for an empty slot')
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChannelInput(BaseModel):
    """What a channel shows or detects: kinds (their ids), on one channel"""
    shows: ID | None = Field(default=None, description='A kind it shows: MAP2, the nuclei')
    fluorophore: ID | None = Field(default=None, description='A fluorophore or stain it detects: AF488, hematoxylin')
    evidence: tuple[ChannelEvidence, ...] | None = Field(default=None, description='Only facts from these: DERIVED from the records, ASSERTED, NAME, SPECTRUM')

    @_signature_only
    def __init__(self, *, shows: 'IDCoercible | None'=None, fluorophore: 'IDCoercible | None'=None, evidence: 'Iterable[ChannelEvidence] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChannelSpectrumInput(BaseModel):
    """What one channel excited and detected, written on its `{c: i}` anchor"""
    excitation: Length | None = None
    emission: Length | None = None
    detection: 'SpectrumInput | None' = None

    @_signature_only
    def __init__(self, *, excitation: 'LengthCoercible | None'=None, emission: 'LengthCoercible | None'=None, detection: 'SpectrumInput | LengthRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChartFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'ChartFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'ChartFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'ChartFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None, description='Filter to the charts laid out over this coordinate system')
    requires: tuple['DescriptorConstraintInput', ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'ChartFilter | None'=None, or_: 'ChartFilter | None'=None, not_: 'ChartFilter | None'=None, distinct: 'bool | None'=None, search: 'str | None'=None, coordinate_system: 'IDCoercible | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChartLayerFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    id: ID | None = None
    kind: ChartLayerKindChoices | None = None
    and_: 'ChartLayerFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'ChartLayerFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'ChartLayerFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    chart: ID | None = Field(default=None, description='Filter by the chart this layer is drawn in')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, id: 'IDCoercible | None'=None, kind: 'ChartLayerKindChoices | None'=None, and_: 'ChartLayerFilter | None'=None, or_: 'ChartLayerFilter | None'=None, not_: 'ChartLayerFilter | None'=None, distinct: 'bool | None'=None, chart: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChartPolicyInput(BaseModel):
    """How a chart is drawn from what is already placed in a space"""
    nchildren: Annotated[int | None, GraphQLDefault('32')] = None
    'Default: 32'
    model_config = ConfigDict(frozen=True, extra='forbid')

class ChoiceInput(BaseModel):
    """One choice of a CHOICE: its value is what is stored, its label what is shown"""
    value: str
    label: str | None = None
    description: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class ClaimAtlasStructureInput(BaseModel):
    """State that a dataset lies within a structure, before any pixel alignment. Re-claiming replaces the dataset's claim in that atlas"""
    dataset: ID
    atlas: ID
    index: int = Field(description="The structure: a row of the atlas's structure table")
    name: str | None = Field(default=None, description='What to call the claim edge (the acronym); default the index')

    @_signature_only
    def __init__(self, *, dataset: 'IDCoercible', atlas: 'IDCoercible', index: 'int', name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ClaimInput(BaseModel):
    """Something the machine states about its own doing that is no part's setting: a dose, the angle its light met the sample at, what it calls its sequence"""
    kind: ClaimKind = Field(description='What it claims')
    value: AxisValueInput = Field(description='What it says it was')
    part: ID | None = Field(default=None, description='The id in `recordedWith` of the part it is about, if it is about one')
    name: str | None = Field(default=None, description='(OTHER) What the maker calls it')
    of: str | None = Field(default=None, description="What it is of, where the machine states several: 'whole body' and 'head', '32 cm phantom'")

    @_signature_only
    def __init__(self, *, kind: 'ClaimKind', value: 'AxisValueInput | PlainValue', part: 'IDCoercible | None'=None, name: 'str | None'=None, of: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ClassMentionFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    id: ID | None = None
    and_: 'ClassMentionFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'ClassMentionFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'ClassMentionFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    verb: ClassVerb | None = Field(default=None, description='Only mentions saying this')
    kind: ID | None = Field(default=None, description='Only mentions of this kind (its id)')
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None, description='Only mentions of this kind (its key)')
    feature: str | None = Field(default=None, description='Only links to this feature of the kind (`general`, `soma`)')
    dataset: ID | None = Field(default=None, description='Only mentions from this array dataset: its anchors and its mask labels')
    annotation_collection: ID | None = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection', default=None, description='Only mentions from shapes of this annotation collection')
    annotation: ID | None = Field(default=None, description='Only mentions from this shape')
    anchor: ID | None = Field(default=None, description='Only mentions from this anchor')
    table_dataset: ID | None = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset', default=None, description='Only mentions from anchors of this table dataset')
    sparse_dataset: ID | None = Field(validation_alias=AliasChoices('sparse_dataset', 'sparseDataset'), serialization_alias='sparseDataset', default=None, description='Only mentions from anchors of this sparse dataset')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, id: 'IDCoercible | None'=None, and_: 'ClassMentionFilter | None'=None, or_: 'ClassMentionFilter | None'=None, not_: 'ClassMentionFilter | None'=None, distinct: 'bool | None'=None, verb: 'ClassVerb | None'=None, kind: 'IDCoercible | None'=None, kind_key: 'str | None'=None, feature: 'str | None'=None, dataset: 'IDCoercible | None'=None, annotation_collection: 'IDCoercible | None'=None, annotation: 'IDCoercible | None'=None, anchor: 'IDCoercible | None'=None, table_dataset: 'IDCoercible | None'=None, sparse_dataset: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ClearCoordinateSystemInput(BaseModel):
    """Input for clearing a shared coordinate system: delete every registration INTO it in one call, keeping the space, its scenes, and its own claims into wider spaces"""
    id: ID = Field(description='The ID of the shared coordinate system to clear')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ClearSceneInput(BaseModel):
    """Input for clearing a scene: delete every layer, keep the scene and everything it composes over"""
    id: ID = Field(description='The ID of the scene to clear')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CollaborationObjectInput(BaseModel):
    """An object to put in, or take out of, a collaboration"""
    collaboration: ID = Field(description="The collaboration's key (lok's)")
    identifier: str = Field(description='The structure the object is known by: @mikro/scene')
    object: ID = Field(description="The object's id")
    name: str | None = Field(default=None, description="The collaboration's name, kept here when this is the first thing put in")

    @_signature_only
    def __init__(self, *, collaboration: 'IDCoercible', identifier: 'str', object: 'IDCoercible', name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CollaborationObjectRef(BaseModel):
    """An object, by its structure and id"""
    identifier: str = Field(description='The structure the object is known by: @mikro/scene')
    object: ID = Field(description="The object's id")

    @_signature_only
    def __init__(self, *, identifier: 'str', object: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ColorStopInput(BaseModel):
    """One stop of a colour gradient: a position on the normalized 0..1 the colormap is indexed with, and the RGBA colour there"""
    position: float
    color: tuple[int, ...]

    @_signature_only
    def __init__(self, *, position: 'float', color: 'Iterable[int]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ColumnBoundsInput(BaseModel):
    """Which side of the row's box a BOUND column holds, along which axis of the mask keying the table"""
    axis: str
    side: BoundSide
    model_config = ConfigDict(frozen=True, extra='forbid')

class ColumnInput(BaseModel):
    """One column of the table -- THE one declaration a column gets. **Every column of the Parquet is declared, and the declaration is checked against the file** -- same names, same order, same types -- so a declaration that has drifted from the data is refused rather than stored. That check is the whole reason `name` is here: it is a fact about the file, and stating it is how a caller says which file they think they are describing. `dtype` is **optional** -- the server read every column's type off the Parquet when the upload finished, so it is checked when given and taken from the file when not. Given, it is a **DuckDB** type name (`BIGINT`, `DOUBLE`, `VARCHAR`), not a pandas one where a float64 is a `double`. A non-null `axisType` makes the column an axis of the table's own space; **the axis-typed columns, in this list's (= the file's) order, ARE the space** -- a table has no byte order, its axes are named columns, and an edge wanting a different order states its own `inputAxes`/`outputAxes`. `identifiedBy` says what the values are, for an axis and a data column alike"""
    name: str
    dtype: str | None = None
    role: ColumnRole | None = None
    axis_type: AxisType | None = Field(validation_alias=AliasChoices('axis_type', 'axisType'), serialization_alias='axisType', default=None)
    unit: Unit | None = None
    long_name: str | None = Field(validation_alias=AliasChoices('long_name', 'longName'), serialization_alias='longName', default=None)
    description: str | None = None
    identified_by: Annotated[tuple['IdentificationInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('identified_by', 'identifiedBy'), serialization_alias='identifiedBy', default=None)
    'Default: []'
    varies_over: tuple[str, ...] | None = Field(validation_alias=AliasChoices('varies_over', 'variesOver'), serialization_alias='variesOver', default=None)
    bounds: ColumnBoundsInput | None = None

    @_signature_only
    def __init__(self, *, name: 'str', dtype: 'str | None'=None, role: 'ColumnRole | None'=None, axis_type: 'AxisType | None'=None, unit: 'Unit | None'=None, long_name: 'str | None'=None, description: 'str | None'=None, identified_by: 'Iterable[IdentificationInput] | None'=None, varies_over: 'Iterable[str] | None'=None, bounds: 'ColumnBoundsInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ColumnOptionFilter(BaseModel):
    """No documentation"""
    search: str | None = Field(default=None, description="Case-insensitive substring, matched against the column's name, its `longName` and the name of the table it lives in. The same `icontains` the list queries' `search` uses")
    controls: tuple[ColumnControl, ...] | None = Field(default=None, description='Keep only the options admitting these controls: MEASURE for the ones taking a colormap and a range, CATEGORICAL for the ones taking a value set')
    roles: tuple[ColumnRole, ...] | None = Field(default=None, description='Keep only the options whose column declares one of these roles. Finer than `controls`, which groups the roles into the two the pickers actually branch on')
    table: ID | None = Field(default=None, description='Keep only the options whose value is **read from** this table -- the terminal one, not a table the `joinPath` passes through on the way. An option hopping from A into B is kept by `table: B` and dropped by `table: A`')
    direct_only: bool | None = Field(validation_alias=AliasChoices('direct_only', 'directOnly'), serialization_alias='directOnly', default=None, description="Keep only the options whose `joinPath` is empty -- the columns of the tables the collection's ids key directly, with no `references` hop")

    @_signature_only
    def __init__(self, *, search: 'str | None'=None, controls: 'Iterable[ColumnControl] | None'=None, roles: 'Iterable[ColumnRole] | None'=None, table: 'IDCoercible | None'=None, direct_only: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ColumnSummaryInput(BaseModel):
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

class CommitImportInput(BaseModel):
    """A signed bundle to take in, and the bytes uploaded for it"""
    envelope: Any = Field(description="The bundle's DSSE envelope (its `lineage.dsse.json`)")
    stores: Annotated[tuple['ImportStoreInput', ...] | None, GraphQLDefault('[]')] = Field(default=None, description='The stores holding the bytes of the nodes to make. A node whose bytes are not supplied is skipped')
    'The stores holding the bytes of the nodes to make. A node whose bytes are not supplied is skipped\nDefault: []'

    @_signature_only
    def __init__(self, *, envelope: 'Any', stores: 'Iterable[ImportStoreInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CoordinateAnchorFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    dataset: 'IDFilterLookup | None' = None
    table: 'IDFilterLookup | None' = None
    sparse: 'IDFilterLookup | None' = None
    and_: 'CoordinateAnchorFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'CoordinateAnchorFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'CoordinateAnchorFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple['DescriptorConstraintInput', ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    spokes: tuple[AnchorSpoke, ...] | None = Field(default=None, description='Only anchors carrying at least one of these spokes, e.g. those that say how the data was acquired')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, dataset: 'IDFilterLookup | None'=None, table: 'IDFilterLookup | None'=None, sparse: 'IDFilterLookup | None'=None, and_: 'CoordinateAnchorFilter | None'=None, or_: 'CoordinateAnchorFilter | None'=None, not_: 'CoordinateAnchorFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, spokes: 'Iterable[AnchorSpoke] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CoordinateAnchorInput(CoordinateAnchorInputTrait, BaseModel):
    """Input type for a coordinate anchor, which specifies a list of dimension anchors to anchor to"""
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

class CoordinateInput(BaseModel):
    """A discrete coordinate an annotation is pinned to, e.g. a timepoint or a channel"""
    name: str
    value: int
    model_config = ConfigDict(frozen=True, extra='forbid')

class CoordinateSystemFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'CoordinateSystemFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'CoordinateSystemFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'CoordinateSystemFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple['DescriptorConstraintInput', ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    reference: str | None = Field(default=None, description="Filter to the space holding this reference, in the scope it resolves to: a URI (`nifti:mni152`) finds the organization's one space for that frame, a plain key (`stage`) finds the calling app's own -- never another app's space under the same key")
    uninhabited: bool | None = Field(default=None, description='Filter to the spaces nothing lives in: pure reference frames, the worlds and atlases sources are registered into. False finds the spaces some data actually occupies')
    dataset: ID | None = Field(default=None, description="Filter to the spaces this dataset's data lives in: its own grid, and the grids of its pyramid levels and lenses")
    scene: ID | None = Field(default=None, description='Filter by a scene composing over this system as its world')
    physical: bool | None = Field(default=None, description='Filter to the physical spaces -- every axis carries a unit: a calibration, a stage frame, a world -- or, with false, to the unitless index spaces: pixel grids, pyramid levels, lens grids. `a.u.` counts as a unit. A space with no axes is not physical')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, search: 'str | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'CoordinateSystemFilter | None'=None, or_: 'CoordinateSystemFilter | None'=None, not_: 'CoordinateSystemFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, reference: 'str | None'=None, uninhabited: 'bool | None'=None, dataset: 'IDCoercible | None'=None, scene: 'IDCoercible | None'=None, physical: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateAnimationInput(BaseModel):
    """Input for creating a named camera tour of a scene. The waypoints are given in tour order and that order is what is stored -- a tour is authored as a whole, never a stop at a time"""
    scene: ID = Field(description='The ID of the scene this tour flies through')
    name: str = Field(description='The name of the tour')
    description: str | None = Field(default=None, description='What the tour shows')
    waypoints: tuple[AnimationWaypointInput, ...] = Field(description='The poses the viewer pans through, in tour order')

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', name: 'str', description: 'str | None'=None, waypoints: 'Iterable[AnimationWaypointInput]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateAnnotationChartLayerInput(BaseModel):
    """Input for drawing an annotation collection's marks in a chart. Name an existing collection that is registered into the chart's world, or omit it to have a new drawing surface made for the chart: a collection whose space has the chart's axis and a VALUE axis, registered into the chart's world along the chart's axis. Marks are then drawn into it with `createAnnotation(collection:)`, at a position along the axis and a height along `value`"""
    chart: ID
    lens: ID | None = None
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None

    @_signature_only
    def __init__(self, *, chart: 'IDCoercible', lens: 'IDCoercible | None'=None, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateAnnotationCollectionInput(BaseModel):
    """Input for creating an annotation collection. The collection gets a coordinate system of its own, and an edge relates it to the space the shapes are drawn over"""
    name: str
    description: str | None = None
    axes: tuple[AxisInput, ...]
    folder: ID | None = None
    source_files: tuple['SourceFileInput', ...] | None = Field(validation_alias=AliasChoices('source_files', 'sourceFiles'), serialization_alias='sourceFiles', default=None)

    @_signature_only
    def __init__(self, *, name: 'str', description: 'str | None'=None, axes: 'Iterable[AxisInput | AxisName]', folder: 'IDCoercible | None'=None, source_files: 'Iterable[SourceFileInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateAnnotationInput(BaseModel):
    """Input for drawing an annotation. Provide exactly one of `collection` (append to it) or `scene` (draw on the scene: its annotation collection is found, or minted on first use together with its coordinate system, its registration into the world, and its layer; a layer removed since is added back)"""
    kind: AnnotationKind
    vectors: tuple[ThreeDVector, ...]
    stroke_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('stroke_color', 'strokeColor'), serialization_alias='strokeColor', default=None)
    fill_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('fill_color', 'fillColor'), serialization_alias='fillColor', default=None)
    collection: ID | None = None
    scene: ID | None = None
    name: str | None = None
    description: str | None = None
    coordinates: tuple[CoordinateInput, ...] | None = None
    stroke_width: float | None = Field(validation_alias=AliasChoices('stroke_width', 'strokeWidth'), serialization_alias='strokeWidth', default=None)
    filled: bool | None = None
    derived_from: tuple[AnnotationSourceInput, ...] | None = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    judged_from: tuple[AnnotationSourceInput, ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    index: int | None = None

    @_signature_only
    def __init__(self, *, kind: 'AnnotationKind', vectors: 'Iterable[ThreeDVector]', stroke_color: 'Iterable[int] | None'=None, fill_color: 'Iterable[int] | None'=None, collection: 'IDCoercible | None'=None, scene: 'IDCoercible | None'=None, name: 'str | None'=None, description: 'str | None'=None, coordinates: 'Iterable[CoordinateInput] | None'=None, stroke_width: 'float | None'=None, filled: 'bool | None'=None, derived_from: 'Iterable[AnnotationSourceInput] | None'=None, judged_from: 'Iterable[AnnotationSourceInput] | None'=None, index: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateAnnotationLayerInput(BaseModel):
    """Create a layer that renders an annotation collection's drawn shapes in a scene. The collection's own coordinate system is the layer's space, so it must already have a path to the scene's world"""
    scene: ID
    lens: ID
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None
    color_bys: tuple['LabelColorByInput', ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None)
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None)

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', lens: 'IDCoercible', blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, color_bys: 'Iterable[LabelColorByInput] | None'=None, active_color_by: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateAnnotationLensInput(BaseModel):
    """Input for the lens making a selection over an annotation collection, by windows in its drawing space"""
    annotation_collection: ID | None = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection', default=None, description='The annotation collection to select over. Exactly one of this and `lens`')
    lens: ID | None = Field(default=None, description="A lens over the annotation collection to select within, in place of the container: the windows then intersect with its own, and the result is the annotation collection's lens for what that keeps")
    windows: tuple['WindowInput', ...] | None = Field(default=None, description="Windows, one per axis to restrict, each keeping the positions whose value lies between its min and its max (an omitted side is open). Omit for everything: the annotation collection's whole lens, or the lens cut from")

    @_signature_only
    def __init__(self, *, annotation_collection: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, windows: 'Iterable[WindowInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateAnnotationsInput(BaseModel):
    """Input for drawing many annotations in one call. Provide exactly one of `collection` or `scene` (same semantics as createAnnotation); the transform chain and version resolve once for the whole batch"""
    collection: ID | None = None
    scene: ID | None = None
    annotations: tuple[AnnotationSpecInput, ...]

    @_signature_only
    def __init__(self, *, collection: 'IDCoercible | None'=None, scene: 'IDCoercible | None'=None, annotations: 'Iterable[AnnotationSpecInput]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateArrayDatasetInput(CreateADatasetTrait, BaseModel):
    """Input type for creating a root array dataset: an acquisition or an import. Data computed from other data is created with `createDerivedArrayDataset`. Its axes are structural (name and kind); physical units, if known, arrive afterwards through createCoordinateSystem with a registrations entry naming the dataset"""
    recorded_with: 'RecordedWithInput | None' = Field(validation_alias=AliasChoices('recorded_with', 'recordedWith'), serialization_alias='recordedWith', default=None)
    recording: 'RecordingBlockInput | None' = None
    started_at: datetime | None = Field(validation_alias=AliasChoices('started_at', 'startedAt'), serialization_alias='startedAt', default=None)
    ended_at: datetime | None = Field(validation_alias=AliasChoices('ended_at', 'endedAt'), serialization_alias='endedAt', default=None)
    stated: tuple[ClaimInput, ...] | None = None
    data: ArrayLike
    scales: Annotated[tuple['ScaleInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    name: str
    axes: tuple[AxisInput, ...]
    folder: ID | None = None
    anchors: tuple[CoordinateAnchorInput, ...] | None = None
    source_files: tuple['SourceFileInput', ...] | None = Field(validation_alias=AliasChoices('source_files', 'sourceFiles'), serialization_alias='sourceFiles', default=None)
    source_compression: SourceCompression | None = Field(validation_alias=AliasChoices('source_compression', 'sourceCompression'), serialization_alias='sourceCompression', default=None)

    @_signature_only
    def __init__(self, *, recorded_with: 'RecordedWithInput | None'=None, recording: 'RecordingBlockInput | None'=None, started_at: 'datetime | None'=None, ended_at: 'datetime | None'=None, stated: 'Iterable[ClaimInput] | None'=None, data: 'ArrayCoercible', scales: 'Iterable[ScaleInput] | None'=None, name: 'str', axes: 'Iterable[AxisInput | AxisName]', folder: 'IDCoercible | None'=None, anchors: 'Iterable[CoordinateAnchorInput] | None'=None, source_files: 'Iterable[SourceFileInput] | None'=None, source_compression: 'SourceCompression | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateAtlasInput(BaseModel):
    """An atlas over a shared frame; its structures are the rows of its structure table. With a `reference`, returns the atlas already holding it"""
    name: str
    frame: ID = Field(description='The shared coordinate system its volumes are registered into')
    structure_table: ID | None = Field(validation_alias=AliasChoices('structure_table', 'structureTable'), serialization_alias='structureTable', default=None, description='A table dataset whose one coordinate is an INDEX column: the structure index. A PARENT column makes it a tree. None: a template (MNI152), no structures')
    version: str | None = None
    description: str | None = None
    source: str | None = None
    reference: str | None = None
    species: ID | None = Field(default=None, description='The kind of specimen it maps (Mouse); an entity finds its atlas up its part_of chain')
    key: str | None = Field(default=None, description='Which atlas it is, the same in every deployment (`allen_mouse`): `@mikro/atlas`. Default: the name a URI reference carries (`brainglobe:allen_mouse/v1.2`: `allen_mouse`)')

    @_signature_only
    def __init__(self, *, name: 'str', frame: 'IDCoercible', structure_table: 'IDCoercible | None'=None, version: 'str | None'=None, description: 'str | None'=None, source: 'str | None'=None, reference: 'str | None'=None, species: 'IDCoercible | None'=None, key: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateCellsGridLayerInput(BaseModel):
    """Input for drawing a table's rows in a grid: each row a cell at its position along the grid's axes -- the table's frame -- coloured by the value of `valueColumn`"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    colormap: ColorMap | None = None
    min: float | None = None
    max: float | None = None
    grid: ID
    lens: ID
    value_column: str | None = Field(validation_alias=AliasChoices('value_column', 'valueColumn'), serialization_alias='valueColumn', default=None)

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, colormap: 'ColorMap | None'=None, min: 'float | None'=None, max: 'float | None'=None, grid: 'IDCoercible', lens: 'IDCoercible', value_column: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateChartFromCoordinateSystemInput(BaseModel):
    """Bootstrap a chart over an existing coordinate system, drawing what is already laid along its axis: each array placed in it that is a trace, each table that is a series, each annotation collection. Authors no edges -- what places each layer is the registration already in the graph -- and leaves out anything placed in the space that no layer kind reads. Rerunning makes another chart over the same space"""
    coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem')
    name: str | None = None
    policy: Annotated[ChartPolicyInput | None, GraphQLDefault("{'nchildren': 32}")] = None
    "Default: {'nchildren': 32}"

    @_signature_only
    def __init__(self, *, coordinate_system: 'IDCoercible', name: 'str | None'=None, policy: 'ChartPolicyInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateChartInput(BaseModel):
    """Input type for creating a chart over a world: an existing coordinate system adopted as it is, or one created from `axis`. The world is the domain the layers live in. TRACE, SERIES and ANNOTATION layers are laid along its one measured axis by the graph (intensity against `t`), so they need a world of exactly one; POINTS and DISTRIBUTION layers have their rows placed in it -- a table's space -- and are drawn at the values of the columns they name (`area` against `volume`). One chart may hold both. It starts with no layers"""
    name: str
    description: str | None = None
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None)
    axis: 'PhysicalAxisInput | None' = None
    layout: Annotated[ChartLayout | None, GraphQLDefault('SHARED')] = None
    'Default: SHARED'

    @_signature_only
    def __init__(self, *, name: 'str', description: 'str | None'=None, coordinate_system: 'IDCoercible | None'=None, axis: 'PhysicalAxisInput | None'=None, layout: 'ChartLayout | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateClassMentionInput(BaseModel):
    """Data showing a kind (LABELS: an anchor) or one of it (CLASSIFIES: a shape or a semantic-mask label)"""
    verb: ClassVerb
    source: 'MentionSourceInput'
    kind: ID | None = None
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None)
    feature: Annotated[str | None, GraphQLDefault('general')] = Field(default=None, description='Which feature: `general` (the whole thing), or one the kind declares (`soma`, `ais.start`)')
    'Which feature: `general` (the whole thing), or one the kind declares (`soma`, `ais.start`)\nDefault: general'

    @_signature_only
    def __init__(self, *, verb: 'ClassVerb', source: 'MentionSourceInput', kind: 'IDCoercible | None'=None, kind_key: 'str | None'=None, feature: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateCommentInput(BaseModel):
    """A comment on an object, or a reply to one on it"""
    identifier: str = Field(description='The structure of the object: @mikro/entity')
    object: ID = Field(description="The object's id")
    descendants: Descendants = Field(description='The body: paragraphs and quotes of text, links and mentions')
    parent: ID | None = Field(default=None, description='The comment it answers, on the same object')

    @_signature_only
    def __init__(self, *, identifier: 'str', object: 'IDCoercible', descendants: 'DescendantsCoercible', parent: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateCoordinateAnchorInput(BaseModel):
    """Attach metadata spokes to an array, table or sparse dataset after ingest. Exactly one of `dataset`, `table` and `sparse` names the container; `anchor` carries the coordinates and the spokes. Get-or-create on (container, coordinates): a second call at the same coordinates adds its spokes to the one anchor, and a spoke stated twice is replaced"""
    dataset: ID | None = None
    table: ID | None = None
    sparse: ID | None = None
    anchor: CoordinateAnchorInput

    @_signature_only
    def __init__(self, *, dataset: 'IDCoercible | None'=None, table: 'IDCoercible | None'=None, sparse: 'IDCoercible | None'=None, anchor: 'CoordinateAnchorInput') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateCoordinateSystemInput(BaseModel):
    """Create a SHARED coordinate system -- a reference space with no owner, e.g. a world or an atlas -- and, in the same call, author the edges registering any number of sources (datasets, table datasets, mesh collections, coordinate systems) into it. Every other system is owned by a container and created with it, so a shared space is the only system created directly. createSceneFromCoordinateSystem later builds a scene over it and materializes those sources as layers"""
    name: str
    axes: tuple['PhysicalAxisInput', ...]
    epoch: datetime | None = None
    reference: str | None = None
    registrations: Annotated[tuple['RegistrationPathInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, name: 'str', axes: 'Iterable[PhysicalAxisInput]', epoch: 'datetime | None'=None, reference: 'str | None'=None, registrations: 'Iterable[RegistrationPathInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDerivedAnnotationCollectionInput(BaseModel):
    """Input for creating an annotation collection computed from other data: named `<primary source> › <key>` and filed with its primary source. Otherwise as `CreateAnnotationCollectionInput`"""
    derived_from: Annotated[tuple['DerivedFromInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    'Default: []'
    judged_from: tuple['DerivedFromInput', ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    key: DerivationKey
    description: str | None = None
    axes: tuple[AxisInput, ...]

    @_signature_only
    def __init__(self, *, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None, key: 'DerivationKey', description: 'str | None'=None, axes: 'Iterable[AxisInput | AxisName]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDerivedArrayDatasetInput(BaseModel):
    """Input type for creating an array dataset computed from other data. It has no name of its own -- it is named `<primary source> › <key>` and filed with its primary source -- and says what its app calls it through `key`"""
    derived_from: Annotated[tuple['DerivedFromInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    'Default: []'
    judged_from: tuple['DerivedFromInput', ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    data: ArrayLike
    scales: Annotated[tuple['ScaleInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    key: DerivationKey
    axes: tuple[AxisInput, ...]
    anchors: tuple[CoordinateAnchorInput, ...] | None = None

    @_signature_only
    def __init__(self, *, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None, data: 'ArrayCoercible', scales: 'Iterable[ScaleInput] | None'=None, key: 'DerivationKey', axes: 'Iterable[AxisInput | AxisName]', anchors: 'Iterable[CoordinateAnchorInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDerivedFixtureInput(BaseModel):
    """Input for creating a fixture computed from other data: named `<primary source> › <key>` and filed with its primary source. Otherwise as `CreateFixtureInput`"""
    derived_from: Annotated[tuple['DerivedFromInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    'Default: []'
    judged_from: tuple['DerivedFromInput', ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    key: DerivationKey
    store: KulisseLike
    axes: tuple['PhysicalAxisInput', ...]
    provenance_metadata: Any | None = Field(validation_alias=AliasChoices('provenance_metadata', 'provenanceMetadata'), serialization_alias='provenanceMetadata', default=None)

    @_signature_only
    def __init__(self, *, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None, key: 'DerivationKey', store: 'KulisseCoercible', axes: 'Iterable[PhysicalAxisInput]', provenance_metadata: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDerivedMeshCollectionInput(BaseModel):
    """Input for creating a mesh collection computed from other data: named `<primary source> › <key>` and filed with its primary source. Otherwise as `CreateMeshCollectionInput`"""
    derived_from: Annotated[tuple['DerivedFromInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    'Default: []'
    judged_from: tuple['DerivedFromInput', ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    key: DerivationKey
    store: FabriksLike
    axes: tuple[AxisInput, ...]
    provenance_metadata: Any | None = Field(validation_alias=AliasChoices('provenance_metadata', 'provenanceMetadata'), serialization_alias='provenanceMetadata', default=None)

    @_signature_only
    def __init__(self, *, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None, key: 'DerivationKey', store: 'FabriksCoercible', axes: 'Iterable[AxisInput | AxisName]', provenance_metadata: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDerivedNetworkCollectionInput(BaseModel):
    """Input for creating a network collection computed from other data: named `<primary source> › <key>` and filed with its primary source. Otherwise as `CreateNetworkCollectionInput`"""
    derived_from: Annotated[tuple['DerivedFromInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    'Default: []'
    judged_from: tuple['DerivedFromInput', ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    key: DerivationKey
    store: KonnektionLike
    axes: tuple[AxisInput, ...]
    provenance_metadata: Any | None = Field(validation_alias=AliasChoices('provenance_metadata', 'provenanceMetadata'), serialization_alias='provenanceMetadata', default=None)

    @_signature_only
    def __init__(self, *, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None, key: 'DerivationKey', store: 'KonnektionCoercible', axes: 'Iterable[AxisInput | AxisName]', provenance_metadata: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDerivedSparseDatasetInput(BaseModel):
    """Input for creating a sparse dataset computed from other data: named `<primary source> › <key>` and filed with its primary source. Otherwise as `CreateSparseDatasetInput`"""
    derived_from: Annotated[tuple['DerivedFromInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    'Default: []'
    judged_from: tuple['DerivedFromInput', ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    key: DerivationKey
    store: SporadikLike
    axes: Annotated[tuple['SparseAxisInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    description: str | None = None
    anchors: tuple[CoordinateAnchorInput, ...] | None = None

    @_signature_only
    def __init__(self, *, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None, key: 'DerivationKey', store: 'SporadikCoercible', axes: 'Iterable[SparseAxisInput] | None'=None, description: 'str | None'=None, anchors: 'Iterable[CoordinateAnchorInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDerivedTableDatasetInput(BaseModel):
    """Input for creating a table dataset computed from other data: named `<primary source> › <key>` and filed with its primary source. Otherwise as `CreateTableDatasetInput`"""
    derived_from: Annotated[tuple['DerivedFromInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    'Default: []'
    judged_from: tuple['DerivedFromInput', ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    key: DerivationKey
    data: ParquetLike
    columns: Annotated[tuple[ColumnInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    description: str | None = None
    anchors: tuple[CoordinateAnchorInput, ...] | None = None

    @_signature_only
    def __init__(self, *, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None, key: 'DerivationKey', data: 'ParquetCoercible', columns: 'Iterable[ColumnInput] | None'=None, description: 'str | None'=None, anchors: 'Iterable[CoordinateAnchorInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDistributionChartLayerInput(BaseModel):
    """Input for summarising the values of one column of a table's rows in a chart: a HISTOGRAM or a BOX, over every row or once per value of `groupColumn` -- the `area` of nuclei, one histogram per `condition`. The rows are placed in the chart's world (whose rows). Writes no edge"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    color: tuple[float, ...] | None = None
    mark: ChartMark | None = None
    chart: ID
    lens: ID
    value_column: str = Field(validation_alias=AliasChoices('value_column', 'valueColumn'), serialization_alias='valueColumn')
    group_column: str | None = Field(validation_alias=AliasChoices('group_column', 'groupColumn'), serialization_alias='groupColumn', default=None)
    bins: int | None = None

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, chart: 'IDCoercible', lens: 'IDCoercible', value_column: 'str', group_column: 'str | None'=None, bins: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateEntityInput(BaseModel):
    """An entity; with a `reference`, the one already holding it is returned"""
    name: str | None = Field(default=None, description="Its name; none: the kind's next (`Sample 13`). An IDENTIFIABLE kind's are the server's pseudonyms, never given")
    kind: ID | None = Field(default=None, description='Its kind, by id')
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None, description='Its kind, by key (a new one made as `kindCategory`)')
    kind_category: KindCategory | None = Field(validation_alias=AliasChoices('kind_category', 'kindCategory'), serialization_alias='kindCategory', default=None, description='What a kind new by `kindKey` is made as')
    part_of: ID | None = Field(validation_alias=AliasChoices('part_of', 'partOf'), serialization_alias='partOf', default=None, description='The one thing it is part of')
    frame: ID | None = Field(default=None, description='Its own coordinate system, if it has one')
    reference: str | None = Field(default=None, description="Get-or-create identity: a URI (`mgi:animal/4411`) is global per organization, a plain key your app's. None, of a BARCODED kind: a code of its own")
    attributes: Any | None = Field(default=None, description="Its values of what its kind declares: `{genotype: 'KO'}`")

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, kind: 'IDCoercible | None'=None, kind_key: 'str | None'=None, kind_category: 'KindCategory | None'=None, part_of: 'IDCoercible | None'=None, frame: 'IDCoercible | None'=None, reference: 'str | None'=None, attributes: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateFixtureInput(BaseModel):
    """Input for registering a fixture: one binary glTF, in a unit-carrying coordinate system of its own"""
    name: str | None = None
    store: KulisseLike
    axes: tuple['PhysicalAxisInput', ...]
    folder: ID | None = None
    provenance_metadata: Any | None = Field(validation_alias=AliasChoices('provenance_metadata', 'provenanceMetadata'), serialization_alias='provenanceMetadata', default=None)

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, store: 'KulisseCoercible', axes: 'Iterable[PhysicalAxisInput]', folder: 'IDCoercible | None'=None, provenance_metadata: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateFixtureLayerInput(BaseModel):
    """Create a layer that renders a fixture in a scene. The model's own coordinate system is the layer's space, so it must already have a path to the scene's world"""
    scene: ID
    lens: ID
    material_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('material_color', 'materialColor'), serialization_alias='materialColor', default=None)
    wireframe: bool | None = None
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None
    name: str | None = None

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', lens: 'IDCoercible', material_color: 'Iterable[int] | None'=None, wireframe: 'bool | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateFixtureLensInput(BaseModel):
    """Input for the lens making a selection over a fixture, by windows in its own space: a clip box"""
    fixture: ID | None = Field(default=None, description='The fixture to select over. Exactly one of this and `lens`')
    lens: ID | None = Field(default=None, description="A lens over the fixture to select within, in place of the container: the windows then intersect with its own, and the result is the model's lens for what that keeps")
    windows: tuple['WindowInput', ...] | None = Field(default=None, description="Windows, one per axis to restrict, in the model's own axes and unit: a clip box. Omit for everything: the model's whole lens, or the lens cut from")

    @_signature_only
    def __init__(self, *, fixture: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, windows: 'Iterable[WindowInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateFolderInput(BaseModel):
    """Input for creating a new folder to organize images and files"""
    name: str = Field(description='The name of the folder')
    parent: ID | None = Field(default=None, description='The ID of the parent folder to nest this folder under')

    @_signature_only
    def __init__(self, *, name: 'str', parent: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateGridFromCoordinateSystemInput(BaseModel):
    """Bootstrap a grid over an existing space, drawing what already covers its axes: each sparse matrix and array as a heatmap, each table as cells coloured by its one numeric column. Authors no edges, and leaves out whatever its kind refuses"""
    coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem')
    name: str | None = None
    policy: Annotated['GridPolicyInput | None', GraphQLDefault("{'nchildren': 32}")] = None
    "Default: {'nchildren': 32}"

    @_signature_only
    def __init__(self, *, coordinate_system: 'IDCoercible', name: 'str | None'=None, policy: 'GridPolicyInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateGridInput(BaseModel):
    """Input for creating a grid over an existing space whose one or two enumerating axes (INDEX, CHANNEL, CATEGORY) are its rows and columns -- a sparse dataset's own space, a long-form table's. Adopted as it is, never minted. It starts with no layers"""
    name: str
    coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem')
    description: str | None = None

    @_signature_only
    def __init__(self, *, name: 'str', coordinate_system: 'IDCoercible', description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateHeatmapGridLayerInput(BaseModel):
    """Input for drawing an array or a sparse matrix in a grid: its lens leaves free exactly the grid's axes, placed in its world, and each position is a cell coloured by the value there"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    colormap: ColorMap | None = None
    min: float | None = None
    max: float | None = None
    grid: ID
    lens: ID

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, colormap: 'ColorMap | None'=None, min: 'float | None'=None, max: 'float | None'=None, grid: 'IDCoercible', lens: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateInstanceMentionInput(BaseModel):
    """Acquired data of a SPECIMEN (MEASURES: an anchor or a scalar), or where a thing is (MARKS: a shape or an instance-mask label). The thing is `entity`, or one made with it from `newEntity`"""
    verb: InstanceVerb
    source: 'MentionSourceInput'
    entity: ID | None = Field(default=None, description='The thing; or `newEntity`')
    new_entity: 'NewEntityInput | None' = Field(validation_alias=AliasChoices('new_entity', 'newEntity'), serialization_alias='newEntity', default=None, description='A new thing, made with this mention; or `entity`')
    measurement: ID | None = Field(default=None, description="(MEASURES) The measurement that acquired the data (default: its other data's, else a new one over its acquisition window)")
    feature: Annotated[str | None, GraphQLDefault('general')] = Field(default=None, description='Which feature: `general` (the whole thing), or one the kind declares (`soma`, `ais.start`)')
    'Which feature: `general` (the whole thing), or one the kind declares (`soma`, `ais.start`)\nDefault: general'
    place: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None, description='(MARKS) A structure part of nothing yet is placed in the sample the data under the source measures (the nearest, most specific; several are refused). One already placed stays')
    '(MARKS) A structure part of nothing yet is placed in the sample the data under the source measures (the nearest, most specific; several are refused). One already placed stays\nDefault: False'

    @_signature_only
    def __init__(self, *, verb: 'InstanceVerb', source: 'MentionSourceInput', entity: 'IDCoercible | None'=None, new_entity: 'NewEntityInput | None'=None, measurement: 'IDCoercible | None'=None, feature: 'str | None'=None, place: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateIntensityLayerInput(BaseModel):
    """Create a single-channel intensity layer rendered through a colormap (e.g. a fluorescence channel)"""
    lens: ID
    scene: ID
    colormap: ColorMap | None = None
    color: tuple[int, ...] | None = None
    clim_min: float | None = Field(validation_alias=AliasChoices('clim_min', 'climMin'), serialization_alias='climMin', default=None)
    clim_max: float | None = Field(validation_alias=AliasChoices('clim_max', 'climMax'), serialization_alias='climMax', default=None)
    gamma: float | None = None
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', scene: 'IDCoercible', colormap: 'ColorMap | None'=None, color: 'Iterable[int] | None'=None, clim_min: 'float | None'=None, clim_max: 'float | None'=None, gamma: 'float | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateLabelLayerInput(BaseModel):
    """Create a label layer that renders an instance / segmentation map: an array whose values are discrete object ids"""
    lens: ID
    scene: ID
    render: 'LabelRenderInput | None' = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', scene: 'IDCoercible', render: 'LabelRenderInput | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateLayerInput(BaseModel):
    """Input for creating an image layer: an array lens drawn through a composable render graph"""
    lens: ID
    scene: ID
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None
    render_graph: 'LayerRenderGraphInput' = Field(validation_alias=AliasChoices('render_graph', 'renderGraph'), serialization_alias='renderGraph')

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', scene: 'IDCoercible', blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, render_graph: 'LayerRenderGraphInput') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateLensInput(BaseModel):
    """Input for the lens making a selection over an array dataset -- or within one of its lenses -- by slices"""
    dataset: ID | None = Field(default=None, description='The array dataset to select over. Exactly one of this and `lens`')
    lens: ID | None = Field(default=None, description="An array lens to cut from, in place of `dataset`: a crop of a crop. The slices are stated in this lens' own index space and composed through it; the result is the dataset's lens for the voxels that keeps")
    slices: tuple['SliceInput', ...] | None = Field(default=None, description="Slices selecting a window of the dataset (or of the lens), one per axis to restrict. Omit, or pass an empty list, for everything: the dataset's whole lens, or the lens cut from. The same selection, however spelled, is the same lens")
    box: 'LensBoxInput | None' = Field(default=None, description='In place of `slices`: a box in any coordinate system the dataset reaches, cut to the voxels whose cells it meets. With `dataset` only: a box names its own frame, it is not relative to a crop')
    annotation: ID | None = Field(default=None, description='In place of `slices`: an annotation, cut to the voxels under its stored box (crop to the ROI). With `dataset`, of the whole dataset; with `lens`, what that lens selects under the box. The cut is recorded: the annotation lists the lens as one of its `derivedLenses`')

    @_signature_only
    def __init__(self, *, dataset: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, slices: 'Iterable[SliceInput] | None'=None, box: 'LensBoxInput | None'=None, annotation: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateMeshCollectionInput(BaseModel):
    """Input for registering an immutable mesh collection. The collection gets a coordinate system of its own, and an edge relates it to the space the meshes were extracted from"""
    name: str | None = None
    store: FabriksLike
    axes: tuple[AxisInput, ...]
    folder: ID | None = None
    source_files: tuple['SourceFileInput', ...] | None = Field(validation_alias=AliasChoices('source_files', 'sourceFiles'), serialization_alias='sourceFiles', default=None)
    provenance_metadata: Any | None = Field(validation_alias=AliasChoices('provenance_metadata', 'provenanceMetadata'), serialization_alias='provenanceMetadata', default=None)

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, store: 'FabriksCoercible', axes: 'Iterable[AxisInput | AxisName]', folder: 'IDCoercible | None'=None, source_files: 'Iterable[SourceFileInput] | None'=None, provenance_metadata: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateMeshLayerInput(BaseModel):
    """Create a layer that renders a mesh collection (surface reconstructions / isosurfaces) in a scene. The collection's own coordinate system is the layer's space, so it must already have a path to the scene's world"""
    scene: ID
    lens: ID
    material_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('material_color', 'materialColor'), serialization_alias='materialColor', default=None)
    wireframe: bool | None = None
    shading: MeshShading | None = None
    max_level: int | None = Field(validation_alias=AliasChoices('max_level', 'maxLevel'), serialization_alias='maxLevel', default=None)
    color_bys: tuple['MeshColorByInput', ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None)
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None)
    filter_bys: tuple['MeshFilterByInput', ...] | None = Field(validation_alias=AliasChoices('filter_bys', 'filterBys'), serialization_alias='filterBys', default=None)
    active_filter_bys: tuple[int, ...] | None = Field(validation_alias=AliasChoices('active_filter_bys', 'activeFilterBys'), serialization_alias='activeFilterBys', default=None)
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', lens: 'IDCoercible', material_color: 'Iterable[int] | None'=None, wireframe: 'bool | None'=None, shading: 'MeshShading | None'=None, max_level: 'int | None'=None, color_bys: 'Iterable[MeshColorByInput] | None'=None, active_color_by: 'int | None'=None, filter_bys: 'Iterable[MeshFilterByInput] | None'=None, active_filter_bys: 'Iterable[int] | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateMeshLensInput(BaseModel):
    """Input for the lens making a selection over a mesh collection, by windows in its own space"""
    mesh_collection: ID | None = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection', default=None, description='The mesh collection to select over. Exactly one of this and `lens`')
    lens: ID | None = Field(default=None, description="A lens over the mesh collection to select within, in place of the container: the windows then intersect with its own, and the result is the mesh collection's lens for what that keeps")
    windows: tuple['WindowInput', ...] | None = Field(default=None, description="Windows, one per axis to restrict, each keeping the positions whose value lies between its min and its max (an omitted side is open). Omit for everything: the mesh collection's whole lens, or the lens cut from")

    @_signature_only
    def __init__(self, *, mesh_collection: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, windows: 'Iterable[WindowInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateNetworkCollectionInput(BaseModel):
    """Input for registering an immutable network collection. The collection gets a coordinate system of its own, and an edge relates it to the space the network was traced in"""
    name: str | None = None
    store: KonnektionLike
    axes: tuple[AxisInput, ...]
    folder: ID | None = None
    source_files: tuple['SourceFileInput', ...] | None = Field(validation_alias=AliasChoices('source_files', 'sourceFiles'), serialization_alias='sourceFiles', default=None)
    provenance_metadata: Any | None = Field(validation_alias=AliasChoices('provenance_metadata', 'provenanceMetadata'), serialization_alias='provenanceMetadata', default=None)

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, store: 'KonnektionCoercible', axes: 'Iterable[AxisInput | AxisName]', folder: 'IDCoercible | None'=None, source_files: 'Iterable[SourceFileInput] | None'=None, provenance_metadata: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateNetworkLayerInput(BaseModel):
    """Input for drawing a network collection -- a traced arbor, a vessel tree, a connectome -- in a scene. Its segments are drawn as camera-facing quads rather than GL lines, which is what makes a width in scene units meaningful at all"""
    scene: ID
    lens: ID
    material_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('material_color', 'materialColor'), serialization_alias='materialColor', default=None)
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    node_size_column: str | None = Field(validation_alias=AliasChoices('node_size_column', 'nodeSizeColumn'), serialization_alias='nodeSizeColumn', default=None)
    edge_width_column: str | None = Field(validation_alias=AliasChoices('edge_width_column', 'edgeWidthColumn'), serialization_alias='edgeWidthColumn', default=None)
    directed: bool | None = None
    show_nodes: bool | None = Field(validation_alias=AliasChoices('show_nodes', 'showNodes'), serialization_alias='showNodes', default=None)
    max_level: int | None = Field(validation_alias=AliasChoices('max_level', 'maxLevel'), serialization_alias='maxLevel', default=None)
    color_bys: tuple['NetworkColorByInput', ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None)
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None)
    filter_bys: tuple['NetworkFilterByInput', ...] | None = Field(validation_alias=AliasChoices('filter_bys', 'filterBys'), serialization_alias='filterBys', default=None)
    active_filter_bys: tuple[int, ...] | None = Field(validation_alias=AliasChoices('active_filter_bys', 'activeFilterBys'), serialization_alias='activeFilterBys', default=None)
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', lens: 'IDCoercible', material_color: 'Iterable[int] | None'=None, line_width: 'float | None'=None, node_size_column: 'str | None'=None, edge_width_column: 'str | None'=None, directed: 'bool | None'=None, show_nodes: 'bool | None'=None, max_level: 'int | None'=None, color_bys: 'Iterable[NetworkColorByInput] | None'=None, active_color_by: 'int | None'=None, filter_bys: 'Iterable[NetworkFilterByInput] | None'=None, active_filter_bys: 'Iterable[int] | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateNetworkLensInput(BaseModel):
    """Input for the lens making a selection over a network collection, by windows in its own space"""
    network_collection: ID | None = Field(validation_alias=AliasChoices('network_collection', 'networkCollection'), serialization_alias='networkCollection', default=None, description='The network collection to select over. Exactly one of this and `lens`')
    lens: ID | None = Field(default=None, description="A lens over the network collection to select within, in place of the container: the windows then intersect with its own, and the result is the network collection's lens for what that keeps")
    windows: tuple['WindowInput', ...] | None = Field(default=None, description="Windows, one per axis to restrict, each keeping the positions whose value lies between its min and its max (an omitted side is open). Omit for everything: the network collection's whole lens, or the lens cut from")

    @_signature_only
    def __init__(self, *, network_collection: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, windows: 'Iterable[WindowInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreatePhasorCalibrationInput(AxisAnchorsInputTrait, BaseModel):
    """Attach an instrument-response correction to a dataset, taking a raw phasor to a calibrated one. Measured once per detector from a reference acquisition. Its absence is legitimate: an uncalibrated phasor still renders, its hue is just not traceable to an absolute lifetime"""
    axis: str = Field(description='The axis the correction applies to')
    harmonic: int | None = Field(default=None, description='The harmonic the correction applies at')
    phase_offset: float | None = Field(validation_alias=AliasChoices('phase_offset', 'phaseOffset'), serialization_alias='phaseOffset', default=None, description='The phase correction in radians')
    modulation_factor: float | None = Field(validation_alias=AliasChoices('modulation_factor', 'modulationFactor'), serialization_alias='modulationFactor', default=None, description='The modulation correction')
    reference: str | None = Field(default=None, description='What the correction was measured against')
    dataset: ID = Field(description='The ID of the dataset the correction applies to')
    axis_anchors: tuple[AxisAnchorInput, ...] | None = Field(validation_alias=AliasChoices('axis_anchors', 'axisAnchors'), serialization_alias='axisAnchors', default=None, description='The coordinates the correction is pinned to')

    @_signature_only
    def __init__(self, *, axis: 'str', harmonic: 'int | None'=None, phase_offset: 'float | None'=None, modulation_factor: 'float | None'=None, reference: 'str | None'=None, dataset: 'IDCoercible', axis_anchors: 'Iterable[AxisAnchorInput] | None | AxisPositions'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreatePhasorHistogramInput(AxisAnchorsInputTrait, BaseModel):
    """Attach a phasor distribution to a dataset: the 2D (g, s) density of a phasor taken over one axis at one harmonic. Computed after ingest by a task that reads the cube; recomputing at the same harmonic replaces it, while a second harmonic lands beside the first"""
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
    dataset: ID = Field(description='The ID of the dataset the phasor was computed from')
    axis_anchors: tuple[AxisAnchorInput, ...] | None = Field(validation_alias=AliasChoices('axis_anchors', 'axisAnchors'), serialization_alias='axisAnchors', default=None, description='The coordinates the distribution is pinned to')

    @_signature_only
    def __init__(self, *, axis: 'str', counts: 'Iterable[float]', harmonic: 'int | None'=None, bins: 'int | None'=None, g_min: 'float | None'=None, g_max: 'float | None'=None, s_min: 'float | None'=None, s_max: 'float | None'=None, total: 'int | None'=None, calibrated: 'bool | None'=None, profile: 'Iterable[float] | None'=None, dataset: 'IDCoercible', axis_anchors: 'Iterable[AxisAnchorInput] | None | AxisPositions'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreatePhasorLayerInput(BaseModel):
    """Create a layer that reduces one axis of a lens to a phasor and colors each pixel by it -- a lifetime overlay over a FLIM cube, or a spectral one over a hyperspectral cube"""
    lens: ID
    scene: ID
    phasor_axis: str | None = Field(validation_alias=AliasChoices('phasor_axis', 'phasorAxis'), serialization_alias='phasorAxis', default=None)
    harmonic: int | None = None
    transfer: 'PhasorTransferInput | None' = None
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', scene: 'IDCoercible', phasor_axis: 'str | None'=None, harmonic: 'int | None'=None, transfer: 'PhasorTransferInput | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreatePlannedEventInput(BaseModel):
    """Plan an event: when (`start`, or `afterPlan` / `afterEvent` + `offsetDays`), what, on which setup, by whom. `everyDays` + `count` plans a repeat"""
    category: Annotated[EventCategory | None, GraphQLDefault('PROCEDURE')] = None
    'Default: PROCEDURE'
    protocol: ID | None = Field(default=None, description="A procedure's: the recipe it will follow")
    name: str | None = None
    start: datetime | None = None
    end: datetime | None = None
    parameters: Any | None = None
    setup: ID | None = None
    assignee: ID | None = None
    project: ID | None = None
    note: str | None = None
    participants: tuple['PlannedParticipantInput', ...] | None = None
    after_plan: ID | None = Field(validation_alias=AliasChoices('after_plan', 'afterPlan'), serialization_alias='afterPlan', default=None)
    after_event: ID | None = Field(validation_alias=AliasChoices('after_event', 'afterEvent'), serialization_alias='afterEvent', default=None)
    offset_days: float | None = Field(validation_alias=AliasChoices('offset_days', 'offsetDays'), serialization_alias='offsetDays', default=None, description='Days after what it follows: P60 is 60 after the birth')
    every_days: float | None = Field(validation_alias=AliasChoices('every_days', 'everyDays'), serialization_alias='everyDays', default=None, description='A repeat: days between its plans')
    count: Annotated[int | None, GraphQLDefault('1')] = Field(default=None, description='A repeat: how many plans')
    'A repeat: how many plans\nDefault: 1'

    @_signature_only
    def __init__(self, *, category: 'EventCategory | None'=None, protocol: 'IDCoercible | None'=None, name: 'str | None'=None, start: 'datetime | None'=None, end: 'datetime | None'=None, parameters: 'Any | None'=None, setup: 'IDCoercible | None'=None, assignee: 'IDCoercible | None'=None, project: 'IDCoercible | None'=None, note: 'str | None'=None, participants: 'Iterable[PlannedParticipantInput] | None'=None, after_plan: 'IDCoercible | None'=None, after_event: 'IDCoercible | None'=None, offset_days: 'float | None'=None, every_days: 'float | None'=None, count: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreatePointLayerInput(BaseModel):
    """Create a layer that renders a point cloud (e.g. SMLM localisations, centroids) from a table dataset"""
    scene: ID
    lens: ID
    color_bys: tuple['LabelColorByInput', ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None)
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None)
    filter_bys: tuple['LabelFilterByInput', ...] | None = Field(validation_alias=AliasChoices('filter_bys', 'filterBys'), serialization_alias='filterBys', default=None)
    active_filter_bys: tuple[int, ...] | None = Field(validation_alias=AliasChoices('active_filter_bys', 'activeFilterBys'), serialization_alias='activeFilterBys', default=None)
    size_column: str | None = Field(validation_alias=AliasChoices('size_column', 'sizeColumn'), serialization_alias='sizeColumn', default=None)
    point_size: float | None = Field(validation_alias=AliasChoices('point_size', 'pointSize'), serialization_alias='pointSize', default=None)
    colormap: ColorMap | None = None
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', lens: 'IDCoercible', color_bys: 'Iterable[LabelColorByInput] | None'=None, active_color_by: 'int | None'=None, filter_bys: 'Iterable[LabelFilterByInput] | None'=None, active_filter_bys: 'Iterable[int] | None'=None, size_column: 'str | None'=None, point_size: 'float | None'=None, colormap: 'ColorMap | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreatePointsChartLayerInput(BaseModel):
    """Input for drawing a table's rows as points in a chart: each row at the values of `xColumn` and `yColumn` (and `zColumn` for depth) -- nuclei at their `area` and `volume`. The rows are placed in the chart's world (whose rows); the columns' units are its drawn axes, and a second layer's must convert to them. Writes no edge"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    color: tuple[float, ...] | None = None
    mark: ChartMark | None = None
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    marker_size: float | None = Field(validation_alias=AliasChoices('marker_size', 'markerSize'), serialization_alias='markerSize', default=None)
    marker_shape: ChartMarkerShape | None = Field(validation_alias=AliasChoices('marker_shape', 'markerShape'), serialization_alias='markerShape', default=None)
    value_min: float | None = Field(validation_alias=AliasChoices('value_min', 'valueMin'), serialization_alias='valueMin', default=None)
    value_max: float | None = Field(validation_alias=AliasChoices('value_max', 'valueMax'), serialization_alias='valueMax', default=None)
    chart: ID
    lens: ID
    x_column: str = Field(validation_alias=AliasChoices('x_column', 'xColumn'), serialization_alias='xColumn')
    y_column: str = Field(validation_alias=AliasChoices('y_column', 'yColumn'), serialization_alias='yColumn')
    z_column: str | None = Field(validation_alias=AliasChoices('z_column', 'zColumn'), serialization_alias='zColumn', default=None)

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, marker_size: 'float | None'=None, marker_shape: 'ChartMarkerShape | None'=None, value_min: 'float | None'=None, value_max: 'float | None'=None, chart: 'IDCoercible', lens: 'IDCoercible', x_column: 'str', y_column: 'str', z_column: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateProjectInput(BaseModel):
    """A project, with the entities it starts with"""
    name: str
    description: str | None = None
    entities: tuple[ID, ...] | None = None

    @_signature_only
    def __init__(self, *, name: 'str', description: 'str | None'=None, entities: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateProtocolInput(BaseModel):
    """A procedure; change it later with `updateProtocol`"""
    name: str
    description: str | None = None
    document: Descendants | None = None
    roles: tuple['RoleInput', ...] | None = None
    parameters: tuple['ParameterInput', ...] | None = None
    action: str | None = None
    symbol: str | None = None
    setup_need: 'SetupNeedInput | None' = Field(validation_alias=AliasChoices('setup_need', 'setupNeed'), serialization_alias='setupNeed', default=None)
    duration_minutes: float | None = Field(validation_alias=AliasChoices('duration_minutes', 'durationMinutes'), serialization_alias='durationMinutes', default=None)
    thing_slots: tuple['ThingSlotInput', ...] | None = Field(validation_alias=AliasChoices('thing_slots', 'thingSlots'), serialization_alias='thingSlots', default=None)

    @_signature_only
    def __init__(self, *, name: 'str', description: 'str | None'=None, document: 'DescendantsCoercible | None'=None, roles: 'Iterable[RoleInput] | None'=None, parameters: 'Iterable[ParameterInput] | None'=None, action: 'str | None'=None, symbol: 'str | None'=None, setup_need: 'SetupNeedInput | None'=None, duration_minutes: 'float | None'=None, thing_slots: 'Iterable[ThingSlotInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateRgbLayerInput(BaseModel):
    """Create a layer that composites three single-channel lenses, each a crop of `lens`, as the red, green and blue components of one picture"""
    lens: ID
    scene: ID
    red_lens: ID = Field(validation_alias=AliasChoices('red_lens', 'redLens'), serialization_alias='redLens')
    green_lens: ID = Field(validation_alias=AliasChoices('green_lens', 'greenLens'), serialization_alias='greenLens')
    blue_lens: ID = Field(validation_alias=AliasChoices('blue_lens', 'blueLens'), serialization_alias='blueLens')
    clim_min: float | None = Field(validation_alias=AliasChoices('clim_min', 'climMin'), serialization_alias='climMin', default=None)
    clim_max: float | None = Field(validation_alias=AliasChoices('clim_max', 'climMax'), serialization_alias='climMax', default=None)
    white_balance: tuple[float, ...] | None = Field(validation_alias=AliasChoices('white_balance', 'whiteBalance'), serialization_alias='whiteBalance', default=None)
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', scene: 'IDCoercible', red_lens: 'IDCoercible', green_lens: 'IDCoercible', blue_lens: 'IDCoercible', clim_min: 'float | None'=None, clim_max: 'float | None'=None, white_balance: 'Iterable[float] | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateScalarDatasetsInput(BaseModel):
    """Many scalars in one transaction, at most 1000"""
    scalars: tuple['ScalarInput', ...]

    @_signature_only
    def __init__(self, *, scalars: 'Iterable[ScalarInput]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSceneFromCoordinateSystemInput(BaseModel):
    """Bootstrap a renderable scene over an existing coordinate system. Over an ownerless SHARED space the sources already registered into it become layers, up to the policy's nchildren sources -- each source's path to world is the one registration createCoordinateSystem authored. Over an owned system (a dataset's intrinsic pixels, a physical space, a collection's space) the container's own data becomes the layer: it is in its own space by construction, so no edge exists or is authored. A multi-channel image becomes one layer per channel, each with its own hue, order and visibility, so a viewer can control the channels separately; an RGB photograph stays one layer. Rerunning makes another scene over the same space, which outlives them all"""
    coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem')
    name: str | None = None
    policy: Annotated['ScenePolicyInput | None', GraphQLDefault("{'nchildren': 8, 'transformTables': False, 'includeMeshes': True, 'includeNetworks': True, 'skipUnplaceable': False, 'kind': None}")] = None
    "Default: {'nchildren': 8, 'transformTables': False, 'includeMeshes': True, 'includeNetworks': True, 'skipUnplaceable': False, 'kind': None}"
    default_for: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('default_for', 'defaultFor'), serialization_alias='defaultFor', default=None)

    @_signature_only
    def __init__(self, *, coordinate_system: 'IDCoercible', name: 'str | None'=None, policy: 'ScenePolicyInput | None'=None, default_for: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSceneFromLensInput(BaseModel):
    """Bootstrap a renderable scene showing one lens: its selection and nothing else of its dataset, one layer per channel exactly as createSceneFromCoordinateSystem draws a whole dataset. This is how a crop is staged -- staging a sliced lens' *space* draws its whole dataset again, because which lens the layers read is not a fact of the space"""
    lens: ID
    name: str | None = None
    kind: BootstrapLayerKind | None = None
    world: ID | None = None
    nominate: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', name: 'str | None'=None, kind: 'BootstrapLayerKind | None'=None, world: 'IDCoercible | None'=None, nominate: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSceneInput(BaseModel):
    """Input type for creating a scene over a world coordinate system: an adopted existing system (a shared space, a dataset's intrinsic grid, a physical space), or one created for it"""
    name: str
    blending: Blending | None = None
    preferred_view: PreferredView | None = Field(validation_alias=AliasChoices('preferred_view', 'preferredView'), serialization_alias='preferredView', default=None)
    background_color: tuple[float, ...] | None = Field(validation_alias=AliasChoices('background_color', 'backgroundColor'), serialization_alias='backgroundColor', default=None)
    axes: tuple['PhysicalAxisInput', ...] | None = None
    epoch: datetime | None = None
    reference: str | None = None
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None)
    default_for: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('default_for', 'defaultFor'), serialization_alias='defaultFor', default=None)

    @_signature_only
    def __init__(self, *, name: 'str', blending: 'Blending | None'=None, preferred_view: 'PreferredView | None'=None, background_color: 'Iterable[float] | None'=None, axes: 'Iterable[PhysicalAxisInput] | None'=None, epoch: 'datetime | None'=None, reference: 'str | None'=None, coordinate_system: 'IDCoercible | None'=None, default_for: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateScheduleTemplateInput(BaseModel):
    """A reusable experiment timeline: perfuse at P60, section a day later, image two days after"""
    name: str
    description: str | None = None
    steps: tuple['ScheduleStepInput', ...]

    @_signature_only
    def __init__(self, *, name: 'str', description: 'str | None'=None, steps: 'Iterable[ScheduleStepInput]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSeriesChartLayerInput(BaseModel):
    """Input for drawing a table as a series in a chart: one numeric column read as the value against the coordinate column the graph lays along the chart's axis. The coordinate column is not named here -- it is whichever of the table's coordinate columns its registration maps onto the chart's axis. The table must already be registered into the chart's world: this writes no edge"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    color: tuple[float, ...] | None = None
    mark: ChartMark | None = None
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    marker_size: float | None = Field(validation_alias=AliasChoices('marker_size', 'markerSize'), serialization_alias='markerSize', default=None)
    marker_shape: ChartMarkerShape | None = Field(validation_alias=AliasChoices('marker_shape', 'markerShape'), serialization_alias='markerShape', default=None)
    value_min: float | None = Field(validation_alias=AliasChoices('value_min', 'valueMin'), serialization_alias='valueMin', default=None)
    value_max: float | None = Field(validation_alias=AliasChoices('value_max', 'valueMax'), serialization_alias='valueMax', default=None)
    chart: ID
    lens: ID
    value_column: str | None = Field(validation_alias=AliasChoices('value_column', 'valueColumn'), serialization_alias='valueColumn', default=None)

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, marker_size: 'float | None'=None, marker_shape: 'ChartMarkerShape | None'=None, value_min: 'float | None'=None, value_max: 'float | None'=None, chart: 'IDCoercible', lens: 'IDCoercible', value_column: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSetupInput(BaseModel):
    """Input for a setup: a name, and the instruments that are its revisions"""
    name: str
    category: str | None = None
    description: str | None = None
    instruments: Annotated[tuple[ID, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    thing: ID | None = None

    @_signature_only
    def __init__(self, *, name: 'str', category: 'str | None'=None, description: 'str | None'=None, instruments: 'Iterable[IDCoercible] | None'=None, thing: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSparseDatasetInput(CreateSparseDatasetTrait, BaseModel):
    """Create a sparse dataset from one uploaded sparse store, which holds the matrix in one or more layouts. A sparse matrix is a grid of numbers with no row labels and no column labels, so **every axis says what its positions are** through its own `identifiedBy` -- a source whose contents are the ids, or the table whose rows they are. Carried on the axis, identified-exactly-once is a property of this input rather than a rule the server enforces. Nothing about the matrix itself is declared: the spec, shape, each layout's encoding and its chunking were read from the store when its upload was finished, and are checked against these axes rather than taken from them"""
    name: str
    store: SporadikLike
    axes: Annotated[tuple['SparseAxisInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    description: str | None = None
    folder: ID | None = None
    source_files: tuple['SourceFileInput', ...] | None = Field(validation_alias=AliasChoices('source_files', 'sourceFiles'), serialization_alias='sourceFiles', default=None)
    anchors: tuple[CoordinateAnchorInput, ...] | None = None

    @_signature_only
    def __init__(self, *, name: 'str', store: 'SporadikCoercible', axes: 'Iterable[SparseAxisInput] | None'=None, description: 'str | None'=None, folder: 'IDCoercible | None'=None, source_files: 'Iterable[SourceFileInput] | None'=None, anchors: 'Iterable[CoordinateAnchorInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSparseLensInput(BaseModel):
    """Input for the lens making a selection over a sparse dataset, by windows on its axes"""
    sparse_dataset: ID | None = Field(validation_alias=AliasChoices('sparse_dataset', 'sparseDataset'), serialization_alias='sparseDataset', default=None, description='The sparse dataset to select over. Exactly one of this and `lens`')
    lens: ID | None = Field(default=None, description="A lens over the sparse dataset to select within, in place of the container: the windows then intersect with its own, and the result is the sparse dataset's lens for what that keeps")
    windows: tuple['WindowInput', ...] | None = Field(default=None, description="Windows, one per axis to restrict, each keeping the positions whose value lies between its min and its max (an omitted side is open). Omit for everything: the sparse dataset's whole lens, or the lens cut from")

    @_signature_only
    def __init__(self, *, sparse_dataset: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, windows: 'Iterable[WindowInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateTableDatasetInput(CreateTableDatasetTrait, BaseModel):
    """Input for creating a table dataset from a Parquet store. A column is declared ONCE, in `columns`: a non-null `axisType` makes it an axis of the coordinate system the table owns, and the axis-typed columns, in list (= file) order, are the space -- there is no separate axes list, because a table's axes are named columns and every consumer addresses them by name. Declare no axis-typed columns for a pure measurement table (its rows enumerate objects, its space is a synthetic `object` axis, and its lineage edge is UNMAPPABLE)"""
    name: str
    data: ParquetLike
    columns: Annotated[tuple[ColumnInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    description: str | None = None
    folder: ID | None = None
    source_files: tuple['SourceFileInput', ...] | None = Field(validation_alias=AliasChoices('source_files', 'sourceFiles'), serialization_alias='sourceFiles', default=None)
    anchors: tuple[CoordinateAnchorInput, ...] | None = None

    @_signature_only
    def __init__(self, *, name: 'str', data: 'ParquetCoercible', columns: 'Iterable[ColumnInput] | None'=None, description: 'str | None'=None, folder: 'IDCoercible | None'=None, source_files: 'Iterable[SourceFileInput] | None'=None, anchors: 'Iterable[CoordinateAnchorInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateTableLensInput(BaseModel):
    """Input for the lens making a selection over a table dataset, by windows on its columns: a coordinate column bounds a region of space, a numeric measurement column is a gate (`area >= 50`) -- the rows whose value lies in the window"""
    table_dataset: ID | None = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset', default=None, description='The table dataset to select over. Exactly one of this and `lens`')
    lens: ID | None = Field(default=None, description="A lens over the table dataset to select within, in place of the container: the windows then intersect with its own, and the result is the table dataset's lens for what that keeps")
    windows: tuple['WindowInput', ...] | None = Field(default=None, description="Windows, one per axis to restrict, each keeping the positions whose value lies between its min and its max (an omitted side is open). Omit for everything: the table dataset's whole lens, or the lens cut from")

    @_signature_only
    def __init__(self, *, table_dataset: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, windows: 'Iterable[WindowInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateTablePlotInput(BaseModel):
    """Input for plotting a table's columns in one call: a chart over the table's space (whose rows) and one POINTS or DISTRIBUTION layer through the table's whole lens or a window of it, in one transaction, so a refused layer makes nothing. `area` against `volume` is `{kind: POINTS, xColumn: "area", yColumn: "volume"}`; a histogram of `area` per `condition` is `{kind: DISTRIBUTION, xColumn: "area", groupColumn: "condition"}`"""
    table: ID
    lens: ID | None = None
    kind: ChartLayerKind
    x_column: str = Field(validation_alias=AliasChoices('x_column', 'xColumn'), serialization_alias='xColumn')
    y_column: str | None = Field(validation_alias=AliasChoices('y_column', 'yColumn'), serialization_alias='yColumn', default=None)
    z_column: str | None = Field(validation_alias=AliasChoices('z_column', 'zColumn'), serialization_alias='zColumn', default=None)
    mark: ChartMark | None = None
    group_column: str | None = Field(validation_alias=AliasChoices('group_column', 'groupColumn'), serialization_alias='groupColumn', default=None)
    bins: int | None = None
    name: str | None = None

    @_signature_only
    def __init__(self, *, table: 'IDCoercible', lens: 'IDCoercible | None'=None, kind: 'ChartLayerKind', x_column: 'str', y_column: 'str | None'=None, z_column: 'str | None'=None, mark: 'ChartMark | None'=None, group_column: 'str | None'=None, bins: 'int | None'=None, name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateTraceChartLayerInput(BaseModel):
    """Input for drawing an array as a trace in a chart. The lens must leave one metric axis free -- the one the graph lays along the chart's axis -- and may leave one CHANNEL or INDEX axis free beside it, drawn as one line per position; every other axis must be sliced to a single position. The lens' data must already be registered into the chart's world: this writes no edge"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    color: tuple[float, ...] | None = None
    mark: ChartMark | None = None
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    marker_size: float | None = Field(validation_alias=AliasChoices('marker_size', 'markerSize'), serialization_alias='markerSize', default=None)
    marker_shape: ChartMarkerShape | None = Field(validation_alias=AliasChoices('marker_shape', 'markerShape'), serialization_alias='markerShape', default=None)
    value_min: float | None = Field(validation_alias=AliasChoices('value_min', 'valueMin'), serialization_alias='valueMin', default=None)
    value_max: float | None = Field(validation_alias=AliasChoices('value_max', 'valueMax'), serialization_alias='valueMax', default=None)
    chart: ID
    lens: ID

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, marker_size: 'float | None'=None, marker_shape: 'ChartMarkerShape | None'=None, value_min: 'float | None'=None, value_max: 'float | None'=None, chart: 'IDCoercible', lens: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateTrackLayerInput(BaseModel):
    """Create a layer that renders trajectories (e.g. particle/cell tracks) from a table dataset, grouped by its TRACK_ID column"""
    scene: ID
    lens: ID
    color_by_column: str | None = Field(validation_alias=AliasChoices('color_by_column', 'colorByColumn'), serialization_alias='colorByColumn', default=None)
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    colormap: ColorMap | None = None
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', lens: 'IDCoercible', color_by_column: 'str | None'=None, line_width: 'float | None'=None, colormap: 'ColorMap | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateTransformationInput(BaseModel):
    """Input for creating one edge of the coordinate graph, mapping an input coordinate system to an output one"""
    input: ID
    output: ID
    transform: 'TransformInput'
    name: str | None = None
    validity: PlacementValidity | None = None
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)
    selector: 'SelectorInput | None' = None
    region: 'RegionInput | None' = None

    @_signature_only
    def __init__(self, *, input: 'IDCoercible', output: 'IDCoercible', transform: 'TransformInput', name: 'str | None'=None, validity: 'PlacementValidity | None'=None, value_relation: 'ValueRelation | None'=None, selector: 'SelectorInput | None'=None, region: 'RegionInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateVolumeLayerInput(BaseModel):
    """Create a single-channel layer rendered as a 3D volume projection (MIP / attenuated-MIP / volume / isosurface) over its z-axis"""
    lens: ID
    scene: ID
    mode: ProjectionMode | None = None
    colormap: ColorMap | None = None
    color: tuple[int, ...] | None = None
    clim_min: float | None = Field(validation_alias=AliasChoices('clim_min', 'climMin'), serialization_alias='climMin', default=None)
    clim_max: float | None = Field(validation_alias=AliasChoices('clim_max', 'climMax'), serialization_alias='climMax', default=None)
    gamma: float | None = None
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', scene: 'IDCoercible', mode: 'ProjectionMode | None'=None, colormap: 'ColorMap | None'=None, color: 'Iterable[int] | None'=None, clim_min: 'float | None'=None, clim_max: 'float | None'=None, gamma: 'float | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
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
    contrast_agent: str | None = Field(validation_alias=AliasChoices('contrast_agent', 'contrastAgent'), serialization_alias='contrastAgent', default=None)
    model_config = ConfigDict(frozen=True, extra='forbid')

class CtStateInput(BaseModel):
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

class CustomConfigInput(BaseModel):
    """What CUSTOM was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    settings: tuple['SettingInput', ...] | None = Field(default=None, description='Named settings of a CUSTOM element')

    @_signature_only
    def __init__(self, *, settings: 'Iterable[SettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DataArrayFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    id: ID | None = None
    level: 'IntFilterLookup | None' = None
    and_: 'DataArrayFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'DataArrayFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'DataArrayFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    dataset: ID | None = Field(default=None, description='Filter by the dataset this array belongs to')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, id: 'IDCoercible | None'=None, level: 'IntFilterLookup | None'=None, and_: 'DataArrayFilter | None'=None, or_: 'DataArrayFilter | None'=None, not_: 'DataArrayFilter | None'=None, distinct: 'bool | None'=None, dataset: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DefaultDisplayInput(BaseModel):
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

class DeleteAnimationInput(BaseModel):
    """Input for deleting a camera tour by ID"""
    id: ID = Field(description='The ID of the tour to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteAnnotationCollectionInput(BaseModel):
    """Input for deleting an annotation collection by ID"""
    id: ID = Field(description='The ID of the annotation collection to delete')
    cascade: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None, description='Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what')
    'Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what\nDefault: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteAnnotationInput(BaseModel):
    """Input for deleting an annotation by ID"""
    id: ID
    cascade: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None, description='Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what')
    'Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what\nDefault: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteArrayDatasetInput(BaseModel):
    """Input for deleting an array dataset by ID"""
    id: ID = Field(description='The ID of the array dataset to delete')
    cascade: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None, description='Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what')
    'Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what\nDefault: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteAtlasInput(BaseModel):
    """Delete an atlas. Its frame, structure table and datasets stay"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteChartInput(BaseModel):
    """Input for deleting a chart by ID. Deletes its layers and nothing they drew: the data, and the chart's world, are untouched"""
    id: ID = Field(description='The ID of the chart to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteChartLayerInput(BaseModel):
    """Input for deleting a chart layer by ID. Deletes the layer and nothing it drew"""
    id: ID = Field(description='The ID of the chart layer to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteCoordinateSystemInput(BaseModel):
    """Input for deleting a shared coordinate system by ID"""
    id: ID = Field(description='The ID of the shared coordinate system to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteEntityInput(BaseModel):
    """Trash by id; `cascade` takes its parts, mentions, participations and relations into the same trash"""
    id: ID
    cascade: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteEntityKindInput(BaseModel):
    """Trash a kind; `cascade` takes its things (with their parts) and the class mentions of it into the same trash"""
    id: ID
    cascade: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteEventInput(BaseModel):
    """Delete an event, its participations and the mentions filing data under it; its history keeps it"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteFixtureInput(BaseModel):
    """Input for deleting a fixture by ID"""
    id: ID = Field(description='The ID of the fixture to delete')
    cascade: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None, description='Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what')
    'Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what\nDefault: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteGridInput(BaseModel):
    """Input for deleting a grid by ID. Deletes its layers and nothing they drew: the data, and the grid's world, are untouched"""
    id: ID = Field(description='The ID of the grid to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteGridLayerInput(BaseModel):
    """Input for deleting a grid layer by ID. Deletes the layer and nothing it drew"""
    id: ID = Field(description='The ID of the grid layer to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteLayerInput(BaseModel):
    """Input for deleting a layer by ID"""
    id: ID = Field(description='The ID of the layer to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteLensInput(BaseModel):
    """Input for deleting a lens by ID"""
    id: ID = Field(description='The ID of the lens to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteMentionInput(BaseModel):
    """Delete a mention by id"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteMeshCollectionInput(BaseModel):
    """Input for deleting a mesh collection by ID"""
    id: ID = Field(description='The ID of the mesh collection to delete')
    cascade: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None, description='Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what')
    'Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what\nDefault: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteNetworkCollectionInput(BaseModel):
    """Input for deleting a network collection by ID"""
    id: ID = Field(description='The ID of the network collection to delete')
    cascade: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None, description='Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what')
    'Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what\nDefault: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeletePlannedEventInput(BaseModel):
    """Delete a plan; the plans after it keep their times and follow nothing"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteProjectInput(BaseModel):
    """Delete a project; its entities stay"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteProtocolInput(BaseModel):
    """Delete a protocol no event cites"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteRegistrationInput(BaseModel):
    """Input for un-registering a source from a shared space by naming the source and the space, not the edge. Provide exactly one source -- the same selector registering it took"""
    dataset: ID | None = None
    table_dataset: ID | None = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset', default=None)
    mesh_collection: ID | None = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection', default=None)
    annotation_collection: ID | None = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection', default=None)
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None)
    world: ID = Field(description='The shared space the registration goes into')

    @_signature_only
    def __init__(self, *, dataset: 'IDCoercible | None'=None, table_dataset: 'IDCoercible | None'=None, mesh_collection: 'IDCoercible | None'=None, annotation_collection: 'IDCoercible | None'=None, coordinate_system: 'IDCoercible | None'=None, world: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteScalarDatasetInput(BaseModel):
    """The scalar to delete"""
    id: ID
    cascade: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteSceneInput(BaseModel):
    """Input for deleting a scene by ID"""
    id: ID = Field(description='The ID of the scene to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteSceneSnapshotInput(BaseModel):
    """Input for deleting a lens snapshot by ID"""
    id: ID = Field(description='The ID of the snapshot to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteScheduleTemplateInput(BaseModel):
    """Delete a schedule; plans made from it stay"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteSparseDatasetInput(BaseModel):
    """Input for deleting a sparse dataset by ID"""
    id: ID = Field(description='The ID of the sparse dataset to delete')
    cascade: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None, description='Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what')
    'Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what\nDefault: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteStockCheckInput(BaseModel):
    """Delete a stock check: the estimate falls back"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteTableDatasetInput(BaseModel):
    """Input for deleting a table dataset by ID"""
    id: ID = Field(description='The ID of the table dataset to delete')
    cascade: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None, description='Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what')
    'Also delete everything made from it -- the closure `preflightDelete<Model>` lists: derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset. Without it, a delete of something anything was made from is refused, naming what\nDefault: False'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', cascade: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteTransformationInput(BaseModel):
    """Input for deleting a transformation by ID"""
    id: ID = Field(description='The ID of the transformation to delete')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
DerivedFromInput = Annotated[AnnotationCollectionDerivedFromInput | AnnotationDerivedFromInput | CoordinateSystemDerivedFromInput | DatasetDerivedFromInput | LensDerivedFromInput | MeshCollectionDerivedFromInput | MeshObjectDerivedFromInput | TableDatasetDerivedFromInput, Field(discriminator='kind')]

class DescendantOfInput(BaseModel):
    """Where a lineage walk down starts: a dataset, or a lens' dataset"""
    dataset: ID | None = None
    lens: ID | None = None
    depth: Annotated[int | None, GraphQLDefault('5')] = None
    'Default: 5'

    @_signature_only
    def __init__(self, *, dataset: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, depth: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DescriptorConstraintInput(BaseModel):
    """One constraint on an object's descriptors, in the shape a rekuest port states its `requires` in -- so a picker hands a port's constraints on unchanged. `key` is one of the keys the structure declares (e.g. `@mikro/n_space_axes`); a key it does not declare is refused."""
    key: str = Field(description='The descriptor key, e.g. `@mikro/n_space_axes`')
    operator: DescriptorOperator = Field(description="How the object's value is compared with `value`. MATCHES is equality, as EQUALS is")
    value: Any | None = Field(default=None, description='The value compared against: a number for GTE and LTE, a list for IN and NOT_IN, true or false for EXISTS, the member looked for with CONTAINS')
    model_config = ConfigDict(frozen=True, extra='forbid')

class DesignProjectInput(BaseModel):
    """A project's design: unset fields keep what it has; `id` unset makes a new project"""
    id: ID | None = None
    name: str | None = None
    description: str | None = None
    layout: tuple['ProjectSlotInput', ...] | None = None
    groups: tuple['ProjectGroupInput', ...] | None = None
    blind_to: tuple[BlindToInput, ...] | None = Field(validation_alias=AliasChoices('blind_to', 'blindTo'), serialization_alias='blindTo', default=None, description='What blinded users are kept from')
    blind_attributes: tuple[BlindAttributesInput, ...] | None = Field(validation_alias=AliasChoices('blind_attributes', 'blindAttributes'), serialization_alias='blindAttributes', default=None, description='Attributes blinded users are kept from')
    code_names: bool | None = Field(validation_alias=AliasChoices('code_names', 'codeNames'), serialization_alias='codeNames', default=None, description='Whether blinded users see members by code')
    entities: tuple[ID, ...] | None = Field(default=None, description='Members to add; each must fit a slot with room')
    blind: tuple[ID, ...] | None = Field(default=None, description='Lok subs of users to keep blind to its groups')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible | None'=None, name: 'str | None'=None, description: 'str | None'=None, layout: 'Iterable[ProjectSlotInput] | None'=None, groups: 'Iterable[ProjectGroupInput] | None'=None, blind_to: 'Iterable[BlindToInput] | None'=None, blind_attributes: 'Iterable[BlindAttributesInput] | None'=None, code_names: 'bool | None'=None, entities: 'Iterable[IDCoercible] | None'=None, blind: 'Iterable[IDCoercible] | None'=None) -> None:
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

class DetectorGateInput(BaseModel):
    """When a detector counted, within each laser period"""
    delay: Duration | None = Field(default=None, description='When it opens')
    width: Duration | None = Field(default=None, description='How long it stays open')

    @_signature_only
    def __init__(self, *, delay: 'DurationCoercible | None'=None, width: 'DurationCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DetectorNominalInput(BaseModel):
    """What DETECTOR is sold as. Published for codegen; the wire type is the flat NominalInput"""
    elements: int | None = Field(default=None, description='How many detectors are read as this one: 32 for an Airyscan')
    modes: tuple[DetectorMode, ...] | None = Field(default=None, description='The modes a detector or camera can work in. One: it can only ever work in that')

    @_signature_only
    def __init__(self, *, elements: 'int | None'=None, modes: 'Iterable[DetectorMode] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeviceComponentGroupInput(BaseModel):
    """Components of which at most one is engaged at a time"""
    name: str
    components: tuple[ID, ...]

    @_signature_only
    def __init__(self, *, name: 'str', components: 'Iterable[IDCoercible]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeviceComponentInput(BaseModel):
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

class DeviceComponentStateInput(BaseModel):
    """How one component of the instrument was set"""
    component: ID
    engaged: bool | None = None
    settings: Annotated[tuple['SettingInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, component: 'IDCoercible', engaged: 'bool | None'=None, settings: 'Iterable[SettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeviceConnectionInput(BaseModel):
    """A wire between two components, e.g. headstage to amplifier channel 1"""
    id: Annotated[ID | None, GraphQLDefault('')] = None
    'Default: '
    source: ID
    target: ID
    source_port: str | None = Field(validation_alias=AliasChoices('source_port', 'sourcePort'), serialization_alias='sourcePort', default=None)
    target_port: str | None = Field(validation_alias=AliasChoices('target_port', 'targetPort'), serialization_alias='targetPort', default=None)

    @_signature_only
    def __init__(self, *, id: 'IDCoercible | None'=None, source: 'IDCoercible', target: 'IDCoercible', source_port: 'str | None'=None, target_port: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeviceGraphInput(BaseModel):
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

class DeviceStateInput(BaseModel):
    """One hardware device's recorded state: its identity in the setup plus its settings at this coordinate"""
    label: str = Field(description="The device's identity in the setup, e.g. 'filter-wheel-1'")
    kind: str | None = Field(default=None, description="A free-form device kind, e.g. 'laser', 'amplifier', 'coil'")
    settings: Annotated[tuple['SettingInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, label: 'str', kind: 'str | None'=None, settings: 'Iterable[SettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DimensionPartInput(BaseModel):
    """One part of a BY_DIMENSION: its own input axes onto its own output axes, by one kind. Each kind reads only its own field beside the axes -- `scale`, `translation`, `affine` or `field` -- and refuses any other"""
    kind: PartKind
    input_axes: tuple[str, ...] = Field(validation_alias=AliasChoices('input_axes', 'inputAxes'), serialization_alias='inputAxes')
    output_axes: tuple[str, ...] = Field(validation_alias=AliasChoices('output_axes', 'outputAxes'), serialization_alias='outputAxes')
    scale: tuple[float, ...] | None = None
    translation: tuple[float, ...] | None = None
    affine: tuple[tuple[float, ...], ...] | None = None
    field: 'FieldInput | None' = None
    constant: tuple[int, ...] | None = None

    @_signature_only
    def __init__(self, *, kind: 'PartKind', input_axes: 'Iterable[str]', output_axes: 'Iterable[str]', scale: 'Iterable[float] | None'=None, translation: 'Iterable[float] | None'=None, affine: 'Iterable[Iterable[float]] | None'=None, field: 'FieldInput | None'=None, constant: 'Iterable[int] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DisperserNominalInput(BaseModel):
    """What DISPERSER is sold as. Published for codegen; the wire type is the flat NominalInput"""
    line_spacing: Length | None = Field(validation_alias=AliasChoices('line_spacing', 'lineSpacing'), serialization_alias='lineSpacing', default=None, description='From one line of a grating to the next')
    free_spectral_range: Frequency | None = Field(validation_alias=AliasChoices('free_spectral_range', 'freeSpectralRange'), serialization_alias='freeSpectralRange', default=None, description="After how much an etalon's spectrum repeats")

    @_signature_only
    def __init__(self, *, line_spacing: 'LengthCoercible | None'=None, free_spectral_range: 'FrequencyCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EachOwnInput(BaseModel):
    """Something each of a kind's entities does differently: the column holding each one's own value; RELATES: each one's relations of a type"""
    type: BehaviourType
    attribute: str | None = Field(default=None, description='The column it marks: PEAKS for FLUORESCES, STAIN for STAINS, KINDS for BINDS and BEARS, DATE for EXPIRES, FLOAT for QUANTIFIED. Omitted: `peaks`, `stain`, `binds`, `bears`, `expires_on` or `amount`, declared if the kind has none. Not for RELATES')
    unit: str | None = Field(default=None, description='QUANTIFIED: what it is counted in (µl, mg, count), when its column has no unit yet')
    relation: ID | None = Field(default=None, description='RELATES: the relation type each of its entities relates by, to entities of their own')

    @_signature_only
    def __init__(self, *, type: 'BehaviourType', attribute: 'str | None'=None, unit: 'str | None'=None, relation: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EdgeBeamInput(BaseModel):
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

class ElementConfigInput(BaseModel):
    """How an element was set. Only the fields its kind has: LASER and LAMP wavelength/power/intensity/repetitionRate/pulseWidth/pulseDelay; FILTER band/transmission; DETECTOR and CCD mode/exposure/gain/offset/voltage/binning/gate/deadTime/timeResolution; SCANNER zoom/dwellTime/averaging/bidirectional; OBJECTIVE focus/correctionCollar/iris; PINHOLE and APERTURE diameter/innerDiameter; POLARIZER and WAVEPLATE angle; MODULATOR period/angle/phase/frequency; STAGE position; SAMPLE temperature/humidity/co2; CUSTOM settings"""
    wavelength: Length | None = Field(default=None, description='The wavelength emitted')
    power: Power | None = Field(default=None, description="Output power, e.g. '20 mW'")
    intensity: float | None = Field(default=None, description='Relative intensity, 0-1')
    repetition_rate: Frequency | None = Field(validation_alias=AliasChoices('repetition_rate', 'repetitionRate'), serialization_alias='repetitionRate', default=None, description='Pulse repetition rate')
    pulse_width: Duration | None = Field(validation_alias=AliasChoices('pulse_width', 'pulseWidth'), serialization_alias='pulseWidth', default=None, description="How long each pulse is, e.g. '100 ps'")
    pulse_delay: Duration | None = Field(validation_alias=AliasChoices('pulse_delay', 'pulseDelay'), serialization_alias='pulseDelay', default=None, description="When it fires, on the clock a detector's gate counts from")
    band: 'SpectrumInput | None' = Field(default=None, description='What a tunable filter let through')
    transmission: float | None = Field(default=None, description='Fraction let through, 0-1')
    mode: DetectorMode | None = Field(default=None, description='The mode a detector worked in, of those it has')
    exposure: Duration | None = Field(default=None, description='Exposure')
    gain: float | None = Field(default=None, description='Gain')
    offset: float | None = Field(default=None, description='Offset')
    voltage: ElectricPotential | None = Field(default=None, description='Detector voltage')
    binning: int | None = Field(default=None, description='Binning')
    gate: DetectorGateInput | None = Field(default=None, description='When it counted, within each laser period')
    dead_time: Duration | None = Field(validation_alias=AliasChoices('dead_time', 'deadTime'), serialization_alias='deadTime', default=None, description='How long it is blind after a photon')
    time_resolution: Duration | None = Field(validation_alias=AliasChoices('time_resolution', 'timeResolution'), serialization_alias='timeResolution', default=None, description="How finely a photon's arrival was timed (FLIM)")
    zoom: float | None = Field(default=None, description='Scan zoom')
    dwell_time: Duration | None = Field(validation_alias=AliasChoices('dwell_time', 'dwellTime'), serialization_alias='dwellTime', default=None, description='Pixel dwell time')
    averaging: int | None = Field(default=None, description='Averages per line or frame')
    bidirectional: bool | None = Field(default=None, description='Scanned both ways')
    focus: Length | None = Field(default=None, description='The focus drive, when the objective moves. When the stage does, its `position.z`')
    correction_collar: Length | None = Field(validation_alias=AliasChoices('correction_collar', 'correctionCollar'), serialization_alias='correctionCollar', default=None, description='Correction collar, as the coverslip thickness')
    iris: Length | None = Field(default=None, description='Objective iris diameter')
    diameter: Length | None = Field(default=None, description='Pinhole or aperture diameter')
    inner_diameter: Length | None = Field(validation_alias=AliasChoices('inner_diameter', 'innerDiameter'), serialization_alias='innerDiameter', default=None, description='Up to where a ring stop blocks the light: dark field, phase contrast')
    angle: Angle | None = Field(default=None, description="Rotation of a polarizer or waveplate, or of a modulator's stripes")
    period: Length | None = Field(default=None, description='From one stripe of a modulator to the next, at the sample')
    phase: Angle | None = Field(default=None, description="How far a modulator's stripes are shifted; 360 deg is one period")
    frequency: Frequency | None = Field(default=None, description='How fast a modulator switches the beam')
    position: 'StageStateInput | None' = Field(default=None, description='Where the stage was, as it reads')
    temperature: Temperature | None = Field(default=None, description="Around the sample, e.g. '37 degC'")
    humidity: float | None = Field(default=None, description='Relative humidity, 0-1')
    co2: float | None = Field(default=None, description='CO2 fraction, 0-1')
    settings: tuple['SettingInput', ...] | None = Field(default=None, description='Named settings of a CUSTOM element')

    @_signature_only
    def __init__(self, *, wavelength: 'LengthCoercible | None'=None, power: 'PowerCoercible | None'=None, intensity: 'float | None'=None, repetition_rate: 'FrequencyCoercible | None'=None, pulse_width: 'DurationCoercible | None'=None, pulse_delay: 'DurationCoercible | None'=None, band: 'SpectrumInput | LengthRange | None'=None, transmission: 'float | None'=None, mode: 'DetectorMode | None'=None, exposure: 'DurationCoercible | None'=None, gain: 'float | None'=None, offset: 'float | None'=None, voltage: 'ElectricPotentialCoercible | None'=None, binning: 'int | None'=None, gate: 'DetectorGateInput | None'=None, dead_time: 'DurationCoercible | None'=None, time_resolution: 'DurationCoercible | None'=None, zoom: 'float | None'=None, dwell_time: 'DurationCoercible | None'=None, averaging: 'int | None'=None, bidirectional: 'bool | None'=None, focus: 'LengthCoercible | None'=None, correction_collar: 'LengthCoercible | None'=None, iris: 'LengthCoercible | None'=None, diameter: 'LengthCoercible | None'=None, inner_diameter: 'LengthCoercible | None'=None, angle: 'AngleCoercible | None'=None, period: 'LengthCoercible | None'=None, phase: 'AngleCoercible | None'=None, frequency: 'FrequencyCoercible | None'=None, position: 'StageStateInput | None'=None, temperature: 'TemperatureCoercible | None'=None, humidity: 'float | None'=None, co2: 'float | None'=None, settings: 'Iterable[SettingInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ElementGroupInput(BaseModel):
    """Elements of which at most one is engaged at a time: a turret, a filter wheel, a slider."""
    name: str
    elements: tuple[ID, ...]

    @_signature_only
    def __init__(self, *, name: 'str', elements: 'Iterable[IDCoercible]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ElementStateInput(BaseModel):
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
EmComponentInput = Annotated[EmApertureInput | EmCorrectorInput | EmCustomComponentInput | EmDetectorInput | EmEnergyFilterInput | EmIonColumnInput | EmLensInput | EmMicroscopeInput | EmMonochromatorInput | EmPhasePlateInput | EmSourceInput | EmStageInput, Field(discriminator='kind')]

class EmDetectionInput(BaseModel):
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

class EmEnergyWindowInput(BaseModel):
    """The energy loss an energy filter let through"""
    component: str | None = None
    loss: GenericQuantity | None = None
    width: GenericQuantity | None = None

    @_signature_only
    def __init__(self, *, component: 'str | None'=None, loss: 'GenericQuantityCoercible | None'=None, width: 'GenericQuantityCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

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

class EmRecordingInput(BaseModel):
    """The electron microscope a dataset was recorded with. How it was set -- voltage, defocus, tilt, which aperture was in -- is in the `recording`"""
    hardware: EmHardwareInput
    mode: EmMode | None = None
    specimen: 'EmSpecimenInput | None' = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmRemovalInput(BaseModel):
    """What was taken off between one section of a volume and the next"""
    method: EmRemovalMethod
    thickness: Length | None = None
    component: str | None = None

    @_signature_only
    def __init__(self, *, method: 'EmRemovalMethod', thickness: 'LengthCoercible | None'=None, component: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmSpecimenInput(BaseModel):
    """What was imaged. Its dose, temperature and section thickness are EM_SPECIMEN settings, in the `recording`"""
    id: ID
    label: str | None = None
    sectioning: EmRemovalMethod | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', label: 'str | None'=None, sectioning: 'EmRemovalMethod | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EmStagePoseInput(BaseModel):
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

class EmStateInput(BaseModel):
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

class EnsureEntityKindInput(BaseModel):
    """A kind, made on first ask"""
    key: str = Field(description='One word, unique per organization: `Cell`, `PyramidalCell`, `MAP2`')
    label: str | None = None
    description: str | None = None
    category: KindCategory = Field(description='What its entities are; an existing kind of another is refused')
    behaviours: tuple[BehaviourInput, ...] | None = Field(default=None, description='What it does (fluoresces, stains, binds, bears, expires, carries); added to what it does')
    smiles: str | None = Field(default=None, description="Its structure as SMILES, for a small molecule: DAPI is 'C1=CC(=CC=C1C2=CC3=C(N2)C=C(C=C3)C(=N)N)C(=N)N'")
    identifiers: tuple['KindIdentifierInput', ...] | None = Field(default=None, description='Its entries in public databases (PubChem, UniProt, FPbase, Antibody Registry); added to what it has')
    attributes: tuple['ParameterInput', ...] | None = Field(default=None, description='What its entities record (genotype, sex); set if it declares none yet')
    tags: tuple[str, ...] | None = Field(default=None, description='Words it is filed under (`antibody`); added to what it has')

    @_signature_only
    def __init__(self, *, key: 'str', label: 'str | None'=None, description: 'str | None'=None, category: 'KindCategory', behaviours: 'Iterable[BehaviourInput] | None'=None, smiles: 'str | None'=None, identifiers: 'Iterable[KindIdentifierInput] | None'=None, attributes: 'Iterable[ParameterInput] | None'=None, tags: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EntityFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    reference: 'StrFilterLookup | None' = None
    and_: 'EntityFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'EntityFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'EntityFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    identity: 'IdentitySearchInput | None' = Field(default=None, description='Only people by who they are (a custodian, where identities are stored; logged)')
    admitted_by: AdmittedByInput | None = Field(validation_alias=AliasChoices('admitted_by', 'admittedBy'), serialization_alias='admittedBy', default=None, description='Only entities a role admitting this can take: what recording an event offers for it')
    stored_in: 'StoredInInput | None' = Field(validation_alias=AliasChoices('stored_in', 'storedIn'), serialization_alias='storedIn', default=None, description='Only entities in this storage now; with `deep`, also those in the storages below it')
    stored: bool | None = Field(default=None, description='True: only entities stored somewhere now. False: only those nobody has put away')
    measured: bool | None = Field(default=None, description='True: only entities measured, themselves or a part of them (a mouse whose slice was imaged). False: only those never measured')
    measured_after: datetime | None = Field(validation_alias=AliasChoices('measured_after', 'measuredAfter'), serialization_alias='measuredAfter', default=None, description='Only entities measured (themselves or a part) by a measurement that started at or after this; with `measuredBefore`, inside both')
    measured_before: datetime | None = Field(validation_alias=AliasChoices('measured_before', 'measuredBefore'), serialization_alias='measuredBefore', default=None, description='Only entities measured (themselves or a part) by a measurement that started at or before this')
    used: bool | None = Field(default=None, description='True: only entities that took part in an event (any role; a lot applied, a mouse perfused). False: only those that never did')
    used_after: datetime | None = Field(validation_alias=AliasChoices('used_after', 'usedAfter'), serialization_alias='usedAfter', default=None, description='Only entities that took part in an event started at or after this (active lots: the last 90 days); with `usedBefore`, inside both')
    used_before: datetime | None = Field(validation_alias=AliasChoices('used_before', 'usedBefore'), serialization_alias='usedBefore', default=None, description='Only entities that took part in an event started at or before this')
    in_group: 'InGroupInput | None' = Field(validation_alias=AliasChoices('in_group', 'inGroup'), serialization_alias='inGroup', default=None, description="Only the subjects a project's group sorted in")
    has: tuple['HasAttributeInput', ...] | None = Field(default=None, description='Only entities holding each of these attribute values')
    expires_before: date | None = Field(validation_alias=AliasChoices('expires_before', 'expiresBefore'), serialization_alias='expiresBefore', default=None, description='Only entities expiring on or before this date (their kind EXPIRES, on one day or each its own): the lots to use up or reorder')
    bears: ID | None = Field(default=None, description='Only entities bearing this kind (its id), as their kind does or each its own: the mice with a YFP reporter')
    carries: ID | None = Field(default=None, description='Only entities carrying this kind (its id): of it, or bearing it through any chain of BEARS, as their kind does or each its own -- the lots that put Alexa 488 on a slice. A column you are blind to counts for nothing')
    kind: ID | None = Field(default=None, description='Only entities of this kind (its id)')
    kinds: tuple[ID, ...] | None = Field(default=None, description='Only entities of one of these kinds (their ids); empty, any')
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None, description='Only entities of this kind (its key)')
    within_kinds: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('within_kinds', 'withinKinds'), serialization_alias='withinKinds', default=None, description="Only entities of one of these kinds (their ids), or part of one that is, transitively: a cell of a brain slice counts as the slice's, the slice as its mouse's. Empty, any")
    within_entities: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('within_entities', 'withinEntities'), serialization_alias='withinEntities', default=None, description='Only these entities (their ids) or their parts, transitively: a mouse and its slices and their cells. Empty, any')
    category: tuple[KindCategory, ...] | None = Field(default=None, description='Only entities whose kind is of these categories')
    descended_from: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('descended_from', 'descendedFrom'), serialization_alias='descendedFrom', default=None, description="Only what was made from these entities (their ids), event after event: the slices of a mouse's brain, the slides they went onto, a pair's grandchildren. Not the entities themselves")
    ancestors_of: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('ancestors_of', 'ancestorsOf'), serialization_alias='ancestorsOf', default=None, description="Only what these entities (their ids) were made from, event after event: a slide's sections, their brains, the mice. Not the entities themselves")
    part_of: 'PartOfInput | None' = Field(validation_alias=AliasChoices('part_of', 'partOf'), serialization_alias='partOf', default=None, description='Only the parts of this entity, transitively (not the entity itself)')
    in_sample: bool | None = Field(validation_alias=AliasChoices('in_sample', 'inSample'), serialization_alias='inSample', default=None, description='True: only entities part of a SPECIMEN, at any depth; false: only those part of none (with `category: [STRUCTURE]`, the structures nobody said a sample of)')
    project: 'InProjectInput | None' = Field(default=None, description='Only the entities of a project')
    underwent: 'UnderwentInput | None' = Field(default=None, description='Only entities that underwent a protocol')
    measured_in: ID | None = Field(validation_alias=AliasChoices('measured_in', 'measuredIn'), serialization_alias='measuredIn', default=None, description='Only entities measured by data of this array dataset (any of its anchors)')
    marked_in: ID | None = Field(validation_alias=AliasChoices('marked_in', 'markedIn'), serialization_alias='markedIn', default=None, description='Only entities marked by a shape of this annotation collection')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, reference: 'StrFilterLookup | None'=None, and_: 'EntityFilter | None'=None, or_: 'EntityFilter | None'=None, not_: 'EntityFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, search: 'str | None'=None, identity: 'IdentitySearchInput | None'=None, admitted_by: 'AdmittedByInput | None'=None, stored_in: 'StoredInInput | None'=None, stored: 'bool | None'=None, measured: 'bool | None'=None, measured_after: 'datetime | None'=None, measured_before: 'datetime | None'=None, used: 'bool | None'=None, used_after: 'datetime | None'=None, used_before: 'datetime | None'=None, in_group: 'InGroupInput | None'=None, has: 'Iterable[HasAttributeInput] | None'=None, expires_before: 'date | None'=None, bears: 'IDCoercible | None'=None, carries: 'IDCoercible | None'=None, kind: 'IDCoercible | None'=None, kinds: 'Iterable[IDCoercible] | None'=None, kind_key: 'str | None'=None, within_kinds: 'Iterable[IDCoercible] | None'=None, within_entities: 'Iterable[IDCoercible] | None'=None, category: 'Iterable[KindCategory] | None'=None, descended_from: 'Iterable[IDCoercible] | None'=None, ancestors_of: 'Iterable[IDCoercible] | None'=None, part_of: 'PartOfInput | None'=None, in_sample: 'bool | None'=None, project: 'InProjectInput | None'=None, underwent: 'UnderwentInput | None'=None, measured_in: 'IDCoercible | None'=None, marked_in: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EntityGraphEventFilter(BaseModel):
    """Which events a walk goes through: participations, MADE_FROM and mentions of other events are left out"""
    categories: tuple[EventCategory, ...] | None = None
    from_: datetime | None = Field(validation_alias=AliasChoices('from_', 'from'), serialization_alias='from', default=None, description='Only events from then on (an event without a start, by when it was recorded)')
    to: datetime | None = Field(default=None, description='Only events before then')

    @_signature_only
    def __init__(self, *, categories: 'Iterable[EventCategory] | None'=None, from_: 'datetime | None'=None, to: 'datetime | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EntityGraphPartnerFilter(BaseModel):
    """Which partners a walk reaches: the participants an event leads to, and the other end of a MADE_FROM. Every set field must hold"""
    roles: tuple[str, ...] | None = Field(default=None, description='Only in these roles: `primary`, `slice`')
    directions: tuple[RoleDirection, ...] | None = Field(default=None, description='Only so: THROUGH and OUT leave out the reagents put in')
    categories: tuple[KindCategory, ...] | None = Field(default=None, description='Only entities of kinds of these categories')
    kinds: tuple[ID, ...] | None = Field(default=None, description='Only entities of these kinds')

    @_signature_only
    def __init__(self, *, roles: 'Iterable[str] | None'=None, directions: 'Iterable[RoleDirection] | None'=None, categories: 'Iterable[KindCategory] | None'=None, kinds: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EntityGraphRootInput(BaseModel):
    """What an entity graph starts from"""
    kind: EntityGraphRootKind
    id: ID = Field(description='Its ID; a project starts from its members')

    @_signature_only
    def __init__(self, *, kind: 'EntityGraphRootKind', id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EntityKindFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    pinned: bool | None = Field(default=None, description='Filter by whether the current user has pinned the item')
    id: ID | None = None
    key: 'StrFilterLookup | None' = None
    and_: 'EntityKindFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'EntityKindFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'EntityKindFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    having: EntityFilter | None = Field(default=None, description='Only kinds with at least one entity this entity filter admits: kinds measured last month are `{measuredAfter: ...}`')
    measured: bool | None = Field(default=None, description='true: only kinds with an entity measured, itself or through a part; false: only kinds never measured. A window is `having: {measuredAfter, measuredBefore}`')
    search: str | None = Field(default=None, description='Search key and label (case-insensitive substring)')
    category: tuple[KindCategory, ...] | None = Field(default=None, description='Only kinds of these categories')
    carries: ID | None = Field(default=None, description='Only kinds carrying this kind (its id): it, or bearing it through any chain of BEARS -- every conjugate with Alexa 488 on it')
    tags: tuple[str, ...] | None = Field(default=None, description='Only kinds carrying one of these tags')
    fluorophore: bool | None = Field(default=None, description='Only kinds that fluoresce (or, false, that do not): what a channel can detect')
    stain: bool | None = Field(default=None, description='Only kinds that stain (or, false, that do not): what transmitted light shows')
    orderable: bool | None = Field(default=None, description="Only kinds that can be ordered (or, false, that cannot): what has a vendor's offer")
    identifier: 'KindIdentifierInput | None' = Field(default=None, description='Only kinds naming this database entry (PubChem CID, UniProt accession, ...)')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, pinned: 'bool | None'=None, id: 'IDCoercible | None'=None, key: 'StrFilterLookup | None'=None, and_: 'EntityKindFilter | None'=None, or_: 'EntityKindFilter | None'=None, not_: 'EntityKindFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, having: 'EntityFilter | None'=None, measured: 'bool | None'=None, search: 'str | None'=None, category: 'Iterable[KindCategory] | None'=None, carries: 'IDCoercible | None'=None, tags: 'Iterable[str] | None'=None, fluorophore: 'bool | None'=None, stain: 'bool | None'=None, orderable: 'bool | None'=None, identifier: 'KindIdentifierInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EulerInput(BaseModel):
    """Euler angles representing rotation in 3D space."""
    rx: float | None = None
    ry: float | None = None
    rz: float | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class EventFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    id: ID | None = None
    and_: 'EventFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'EventFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'EventFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    category: tuple[EventCategory, ...] | None = Field(default=None, description='Only events of these categories')
    setups: tuple[ID, ...] | None = Field(default=None, description='Only events on one of these setups (their ids)')
    setup_category: str | None = Field(validation_alias=AliasChoices('setup_category', 'setupCategory'), serialization_alias='setupCategory', default=None, description="Only events on a setup of this category: 'vibratome', 'confocal'")
    search: str | None = Field(default=None, description="Search its name and its protocol's (case-insensitive substring)")
    after: datetime | None = Field(default=None, description='Only events that started at or after this')
    before: datetime | None = Field(default=None, description='Only events that started at or before this')
    kind: ID | None = Field(default=None, description="Only events an entity of this kind took part in, in any role (a kind's recent uses: with `ordering: [{start: DESC}]`)")
    protocol: ID | None = Field(default=None, description='Only events of this protocol, whichever version they followed')
    protocol_version: ID | None = Field(validation_alias=AliasChoices('protocol_version', 'protocolVersion'), serialization_alias='protocolVersion', default=None, description='Only events that followed this version (a `ProtocolVersion` id)')
    entity: ID | None = Field(default=None, description='Only events this entity took part in, and measurements of it or anything it is made of')
    project: ID | None = Field(default=None, description="Only events of a project's entities, their parts, and what its members are part of; and measurements of its entities and their parts")

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, and_: 'EventFilter | None'=None, or_: 'EventFilter | None'=None, not_: 'EventFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, category: 'Iterable[EventCategory] | None'=None, setups: 'Iterable[IDCoercible] | None'=None, setup_category: 'str | None'=None, search: 'str | None'=None, after: 'datetime | None'=None, before: 'datetime | None'=None, kind: 'IDCoercible | None'=None, protocol: 'IDCoercible | None'=None, protocol_version: 'IDCoercible | None'=None, entity: 'IDCoercible | None'=None, project: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class EventRuleInput(BaseModel):
    """Whom: who took part in a protocol's events (in a role, with values, alongside a kind or an entity, in a time window), and who holds `has`; a protocol, `has`, or both"""
    protocol: ID | None = None
    role: str | None = None
    where: tuple['RuleConditionInput', ...] | None = None
    has: tuple[AttributeConditionInput, ...] | None = Field(default=None, description='Attributes they hold: genotype = KO')
    with_kind: ID | None = Field(validation_alias=AliasChoices('with_kind', 'withKind'), serialization_alias='withKind', default=None, description="Another participant is of this kind (its id): a reagent's")
    with_entity: ID | None = Field(validation_alias=AliasChoices('with_entity', 'withEntity'), serialization_alias='withEntity', default=None, description='Another participant is this entity (a lot)')
    after: datetime | None = None
    before: datetime | None = None

    @_signature_only
    def __init__(self, *, protocol: 'IDCoercible | None'=None, role: 'str | None'=None, where: 'Iterable[RuleConditionInput] | None'=None, has: 'Iterable[AttributeConditionInput] | None'=None, with_kind: 'IDCoercible | None'=None, with_entity: 'IDCoercible | None'=None, after: 'datetime | None'=None, before: 'datetime | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ExportLineageInput(BaseModel):
    """What to sign: the lineage of some roots"""
    roots: tuple['LineageRootInput', ...] = Field(description='The nodes to export, with everything they were made from')
    down: Annotated[int | None, GraphQLDefault('10')] = Field(default=None, description='How many hops of what was made from them to include')
    'How many hops of what was made from them to include\nDefault: 10'
    up: int | None = Field(default=None, description='Ancestors more than this many hops above a root go out as stubs: named by digest, not disclosed. Null discloses all')

    @_signature_only
    def __init__(self, *, roots: 'Iterable[LineageRootInput]', down: 'int | None'=None, up: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
ExportOfInput = Annotated[AnnotationCollectionExportOfInput | DatasetExportOfInput | MeshCollectionExportOfInput | TableDatasetExportOfInput, Field(discriminator='kind')]

class FeatureConditionInput(BaseModel):
    """One condition: the thing underwent the protocol (any version), or is part of one that did, in an event applying one of the kinds"""
    protocol: ID | None = Field(default=None, description='The protocol; left out, any procedure')
    applied_kinds: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('applied_kinds', 'appliedKinds'), serialization_alias='appliedKinds', default=None, description='Reagent kinds the event applied, any of them (anti-AnkG, anti-βIV-spectrin); left out, any')

    @_signature_only
    def __init__(self, *, protocol: 'IDCoercible | None'=None, applied_kinds: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FeatureLinkableInput(BaseModel):
    """What may be a feature: a structure identifier and, for one of mikro's own, what its descriptors must say"""
    identifier: str = Field(description="`@mikro/annotation`, `@mikro/masklabel`, `@mikro/arraydataset`, or another service's (`@elektro/trace`)")
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description="What its descriptors must say, as a port's `requires`: `@mikro/annotation_kind` IN [POINT]. Only mikro's own structures take any")

    @_signature_only
    def __init__(self, *, identifier: 'str', requires: 'Iterable[DescriptorConstraintInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FeatureWhenInput(BaseModel):
    """When a feature is offered: its conditions, OR'd, as a suggestion or a rule"""
    conditions: tuple[FeatureConditionInput, ...]
    mode: Annotated[RuleMode | None, GraphQLDefault('SUGGESTION')] = Field(default=None, description='SUGGESTION: offered first where it holds. RULE: offered only there, and marking it elsewhere is refused')
    'SUGGESTION: offered first where it holds. RULE: offered only there, and marking it elsewhere is refused\nDefault: SUGGESTION'

    @_signature_only
    def __init__(self, *, conditions: 'Iterable[FeatureConditionInput]', mode: 'RuleMode | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FieldInput(BaseModel):
    """The array a FIELD part reads: a times array, a warp field, a label mask whose pixels are the ids of a table's rows. The array is read at a fractional position by linear interpolation of its sample centres, so a pyramid level's fractional index is still a position"""
    system: ID
    unit: str | None = None
    min: float | None = None
    max: float | None = None

    @_signature_only
    def __init__(self, *, system: 'IDCoercible', unit: 'str | None'=None, min: 'float | None'=None, max: 'float | None'=None) -> None:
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
    bands: tuple['SpectrumInput', ...] | None = Field(default=None, description='What a filter lets through')

    @_signature_only
    def __init__(self, *, bands: 'Iterable[SpectrumInput | LengthRange] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishBigFileUploadInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishFabriksUploadInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishKonnektionUploadInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishKulisseUploadInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishMediaUploadInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishParquetUploadInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishSparseUploadInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'
    model_config = ConfigDict(frozen=True, extra='forbid')

class FinishZarrUploadInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    valid: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'
    model_config = ConfigDict(frozen=True, extra='forbid')

class FitsConstraintInput(BaseModel):
    """What one implementation can handle, as the rekuest server compiled its `Fits`: objects satisfying it are ones that implementation's agent can take. `path` comes from `Implementation.fits.compiledPath`, and only comparisons of numbers over declared descriptors and `$agent` are accepted."""
    path: str = Field(description='The formula as a PostgreSQL jsonpath.')
    agent: Any | None = Field(default=None, description="The agent's hardware the path reads as `$agent`: numbers by name.")
    model_config = ConfigDict(frozen=True, extra='forbid')

class FixtureFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    key: DerivationKey | None = Field(default=None, description='Only what its app called this output (`mask`): the `key` it was created with. Roots carry `root`')
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'FixtureFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'FixtureFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'FixtureFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    search: str | None = Field(default=None, description="Search by the model's label: its name, or its file's original name (case-insensitive substring)")
    folder: ID | None = Field(default=None, description='Filter by the folder this fixture is filed in')
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None, description="Filter by the coordinate system the model's vertices are expressed in (the model's own)")

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, key: 'DerivationKey | None'=None, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'FixtureFilter | None'=None, or_: 'FixtureFilter | None'=None, not_: 'FixtureFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, search: 'str | None'=None, folder: 'IDCoercible | None'=None, coordinate_system: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FluorescesInput(BaseModel):
    """Its peaks: a channel whose wavelengths agree detects it"""
    excitation: Length | None = Field(default=None, description="Its excitation peak, e.g. '495 nm'")
    emission: Length = Field(description="Its emission peak, e.g. '519 nm'")

    @_signature_only
    def __init__(self, *, excitation: 'LengthCoercible | None'=None, emission: 'LengthCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class FromFileLike(BaseModel):
    """Input for creating a file record from an uploaded big-file store"""
    file: FileLike = Field(description='The uploaded big-file store to create the file from')
    file_name: str = Field(validation_alias=AliasChoices('file_name', 'fileName'), serialization_alias='fileName', description='The name of the file')
    folder: ID | None = Field(default=None, description='The ID of the folder to put the file in (defaults to the current default folder)')
    export_of: tuple[ExportOfInput, ...] | None = Field(validation_alias=AliasChoices('export_of', 'exportOf'), serialization_alias='exportOf', default=None, description='The containers this file was written from')

    @_signature_only
    def __init__(self, *, file: 'ImageFileCoercible', file_name: 'str', folder: 'IDCoercible | None'=None, export_of: 'Iterable[ExportOfInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GridFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'GridFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'GridFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'GridFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None, description='Filter to the grids laid out over this coordinate system')
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'GridFilter | None'=None, or_: 'GridFilter | None'=None, not_: 'GridFilter | None'=None, distinct: 'bool | None'=None, search: 'str | None'=None, coordinate_system: 'IDCoercible | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GridPolicyInput(BaseModel):
    """How a grid is drawn from what is already placed in a space"""
    nchildren: Annotated[int | None, GraphQLDefault('32')] = None
    'Default: 32'
    model_config = ConfigDict(frozen=True, extra='forbid')

class HasAttributeInput(BaseModel):
    """Entities holding this attribute value"""
    attribute: str
    equals: Any
    model_config = ConfigDict(frozen=True, extra='forbid')

class IDFilterLookup(BaseModel):
    """No documentation"""
    exact: ID | None = None
    i_exact: ID | None = Field(validation_alias=AliasChoices('i_exact', 'iExact'), serialization_alias='iExact', default=None)
    contains: ID | None = None
    i_contains: ID | None = Field(validation_alias=AliasChoices('i_contains', 'iContains'), serialization_alias='iContains', default=None)
    in_list: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('in_list', 'inList'), serialization_alias='inList', default=None)
    gt: ID | None = None
    gte: ID | None = None
    lt: ID | None = None
    lte: ID | None = None
    starts_with: ID | None = Field(validation_alias=AliasChoices('starts_with', 'startsWith'), serialization_alias='startsWith', default=None)
    i_starts_with: ID | None = Field(validation_alias=AliasChoices('i_starts_with', 'iStartsWith'), serialization_alias='iStartsWith', default=None)
    ends_with: ID | None = Field(validation_alias=AliasChoices('ends_with', 'endsWith'), serialization_alias='endsWith', default=None)
    i_ends_with: ID | None = Field(validation_alias=AliasChoices('i_ends_with', 'iEndsWith'), serialization_alias='iEndsWith', default=None)
    range: tuple[ID, ...] | None = None
    is_null: bool | None = Field(validation_alias=AliasChoices('is_null', 'isNull'), serialization_alias='isNull', default=None)
    regex: str | None = None
    i_regex: str | None = Field(validation_alias=AliasChoices('i_regex', 'iRegex'), serialization_alias='iRegex', default=None)

    @_signature_only
    def __init__(self, *, exact: 'IDCoercible | None'=None, i_exact: 'IDCoercible | None'=None, contains: 'IDCoercible | None'=None, i_contains: 'IDCoercible | None'=None, in_list: 'Iterable[IDCoercible] | None'=None, gt: 'IDCoercible | None'=None, gte: 'IDCoercible | None'=None, lt: 'IDCoercible | None'=None, lte: 'IDCoercible | None'=None, starts_with: 'IDCoercible | None'=None, i_starts_with: 'IDCoercible | None'=None, ends_with: 'IDCoercible | None'=None, i_ends_with: 'IDCoercible | None'=None, range: 'Iterable[IDCoercible] | None'=None, is_null: 'bool | None'=None, regex: 'str | None'=None, i_regex: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class IdentifiableInput(BaseModel):
    """How the server names a person: its pseudonym template"""
    template: str | None = Field(default=None, description='`sub-{n:03}` (a counter that never repeats), `{codename}` (`quiet heron`) or `{reference}` (its code without the scheme: `epigliom:EPI-017` → `EPI-017`), around any text; default `<kind key>-{n:04}`')
    model_config = ConfigDict(frozen=True, extra='forbid')
IdentificationInput = Annotated[AnnotationCollectionIdentifiesInput | DatasetIdentifiesInput | MeshCollectionIdentifiesInput | NetworkCollectionIdentifiesInput | NetworkCollectionNodesIdentifiesInput | TableIdentifiesInput, Field(discriminator='kind')]

class IdentitySearchInput(BaseModel):
    """Find people by who they are: a custodian's search, logged"""
    name: str | None = Field(default=None, description='Every word must be a whole word of the stored name')
    identifier: 'PersonIdentifierInput | None' = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class ImportStoreInput(BaseModel):
    """Bytes uploaded for a bundle: which store holds which payload"""
    payload: str = Field(description='A byte digest a node of the bundle names (`<algorithm>:<hex>`)')
    store: ID = Field(description='The store uploaded for it. Its own digest must be this one')

    @_signature_only
    def __init__(self, *, payload: 'str', store: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class InGroupInput(BaseModel):
    """The subjects one group of a project sorted in"""
    project: ID
    group: str

    @_signature_only
    def __init__(self, *, project: 'IDCoercible', group: 'str') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class InProjectInput(BaseModel):
    """The entities of a project"""
    project: ID
    inherited: Annotated[bool | None, GraphQLDefault('True')] = Field(default=None, description="Count what its members are made of: a mouse's slices and cells")
    "Count what its members are made of: a mouse's slices and cells\nDefault: True"

    @_signature_only
    def __init__(self, *, project: 'IDCoercible', inherited: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class InstanceMentionFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    id: ID | None = None
    and_: 'InstanceMentionFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'InstanceMentionFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'InstanceMentionFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    verb: InstanceVerb | None = Field(default=None, description='Only mentions saying this')
    entity: ID | None = Field(default=None, description='Only mentions of this entity')
    feature: str | None = Field(default=None, description='Only links to this feature (`general`, `soma`, `ais.start`)')
    within: ID | None = Field(default=None, description='Only mentions of this entity or anything it is made of: all data of Mouse 7, its slices and cells')
    measurement: ID | None = Field(default=None, description='Only data acquired by this measurement')
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None, description='Only mentions of entities of this kind (its key)')
    dataset: ID | None = Field(default=None, description='Only mentions from this array dataset: its anchors and its mask labels')
    annotation_collection: ID | None = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection', default=None, description='Only mentions from shapes of this annotation collection')
    annotation: ID | None = Field(default=None, description='Only mentions from this shape')
    anchor: ID | None = Field(default=None, description='Only mentions from this anchor')
    table_dataset: ID | None = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset', default=None, description='Only mentions from anchors of this table dataset')
    sparse_dataset: ID | None = Field(validation_alias=AliasChoices('sparse_dataset', 'sparseDataset'), serialization_alias='sparseDataset', default=None, description='Only mentions from anchors of this sparse dataset')
    scalar: ID | None = Field(default=None, description='Only mentions from this scalar')
    project: ID | None = Field(default=None, description="Only mentions of a project's entities and their parts")
    underwent: 'UnderwentInput | None' = Field(default=None, description='Only mentions of entities that underwent a protocol')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, id: 'IDCoercible | None'=None, and_: 'InstanceMentionFilter | None'=None, or_: 'InstanceMentionFilter | None'=None, not_: 'InstanceMentionFilter | None'=None, distinct: 'bool | None'=None, verb: 'InstanceVerb | None'=None, entity: 'IDCoercible | None'=None, feature: 'str | None'=None, within: 'IDCoercible | None'=None, measurement: 'IDCoercible | None'=None, kind_key: 'str | None'=None, dataset: 'IDCoercible | None'=None, annotation_collection: 'IDCoercible | None'=None, annotation: 'IDCoercible | None'=None, anchor: 'IDCoercible | None'=None, table_dataset: 'IDCoercible | None'=None, sparse_dataset: 'IDCoercible | None'=None, scalar: 'IDCoercible | None'=None, project: 'IDCoercible | None'=None, underwent: 'UnderwentInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class InstrumentInput(BaseModel):
    """An instrument: every element it has, the edges light can take between their ports, and the groups of which one is engaged at a time. Stored once by its content; an optikit state names it and says how it was set."""
    elements: tuple['OpticalElementInput', ...]
    edges: tuple['LightEdgeInput', ...]
    groups: Annotated[tuple[ElementGroupInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, elements: 'Iterable[OpticalElementInput]', edges: 'Iterable[LightEdgeInput]', groups: 'Iterable[ElementGroupInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class IntFilterLookup(BaseModel):
    """No documentation"""
    exact: int | None = None
    i_exact: int | None = Field(validation_alias=AliasChoices('i_exact', 'iExact'), serialization_alias='iExact', default=None)
    contains: int | None = None
    i_contains: int | None = Field(validation_alias=AliasChoices('i_contains', 'iContains'), serialization_alias='iContains', default=None)
    in_list: tuple[int, ...] | None = Field(validation_alias=AliasChoices('in_list', 'inList'), serialization_alias='inList', default=None)
    gt: int | None = None
    gte: int | None = None
    lt: int | None = None
    lte: int | None = None
    starts_with: int | None = Field(validation_alias=AliasChoices('starts_with', 'startsWith'), serialization_alias='startsWith', default=None)
    i_starts_with: int | None = Field(validation_alias=AliasChoices('i_starts_with', 'iStartsWith'), serialization_alias='iStartsWith', default=None)
    ends_with: int | None = Field(validation_alias=AliasChoices('ends_with', 'endsWith'), serialization_alias='endsWith', default=None)
    i_ends_with: int | None = Field(validation_alias=AliasChoices('i_ends_with', 'iEndsWith'), serialization_alias='iEndsWith', default=None)
    range: tuple[int, ...] | None = None
    is_null: bool | None = Field(validation_alias=AliasChoices('is_null', 'isNull'), serialization_alias='isNull', default=None)
    regex: str | None = None
    i_regex: str | None = Field(validation_alias=AliasChoices('i_regex', 'iRegex'), serialization_alias='iRegex', default=None)

    @_signature_only
    def __init__(self, *, exact: 'int | None'=None, i_exact: 'int | None'=None, contains: 'int | None'=None, i_contains: 'int | None'=None, in_list: 'Iterable[int] | None'=None, gt: 'int | None'=None, gte: 'int | None'=None, lt: 'int | None'=None, lte: 'int | None'=None, starts_with: 'int | None'=None, i_starts_with: 'int | None'=None, ends_with: 'int | None'=None, i_ends_with: 'int | None'=None, range: 'Iterable[int] | None'=None, is_null: 'bool | None'=None, regex: 'str | None'=None, i_regex: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class IntRangeInput(BaseModel):
    """A range of whole numbers: every bound given holds"""
    exact: int | None = None
    gt: int | None = None
    gte: int | None = None
    lt: int | None = None
    lte: int | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class JoinStepInput(BaseModel):
    """One hop of a join path: the column whose values identify rows of the next table. The target is not named here -- the next step names it, and which of its columns holds row identity is already declared on it"""
    table: ID
    column: str

    @_signature_only
    def __init__(self, *, table: 'IDCoercible', column: 'str') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class JudgedAsInput(BaseModel):
    """A role a lens played for a shape, and optionally which lens and whose word"""
    role: str = Field(description='The role, as the app spells it: `traced_on`')
    lens: ID | None = Field(default=None, description='Only where this lens played it')
    app: str | None = Field(default=None, description="Only where this app said so (its identifier): two apps' same word need not mean the same")

    @_signature_only
    def __init__(self, *, role: 'str', lens: 'IDCoercible | None'=None, app: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class KindFeatureInput(BaseModel):
    """One feature a kind declares"""
    key: str = Field(description='A lowercase word, or dotted under a feature declared before it: `soma`, `ais.start`. `general` narrows the whole thing')
    label: str | None = None
    description: str | None = Field(default=None, description='What it is, shown to whoever links something to it: its definition')
    cardinality: Annotated[FeatureCardinality | None, GraphQLDefault('MANY')] = Field(default=None, description='ONE: at most one place is it per entity')
    'ONE: at most one place is it per entity\nDefault: MANY'
    linkables: tuple[FeatureLinkableInput, ...] | None = Field(default=None, description='What may be it; none takes anything')
    symbol: str | None = Field(default=None, description='What it is drawn as: a logo blok in BSX (`<Blok context="logo">`), as a kind\'s symbol. Left out, it has none')
    when: FeatureWhenInput | None = Field(default=None, description='Where it is offered (the AIS: on things immunostained for AnkG); left out, everywhere')

    @_signature_only
    def __init__(self, *, key: 'str', label: 'str | None'=None, description: 'str | None'=None, cardinality: 'FeatureCardinality | None'=None, linkables: 'Iterable[FeatureLinkableInput] | None'=None, symbol: 'str | None'=None, when: 'FeatureWhenInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class KindIdentifierInput(BaseModel):
    """A kind's entry in a public database"""
    source: KindSource
    accession: str = Field(description='The entry: a PubChem CID, a UniProt accession, an FPbase slug, an RRID number')
    model_config = ConfigDict(frozen=True, extra='forbid')

class LabelClassInput(BaseModel):
    """One mask value and the kind it classifies"""
    label: int
    kind_key: str = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey')
    model_config = ConfigDict(frozen=True, extra='forbid')
LabelColorByInput = Annotated[ColumnColorByInput | SparseColorByInput, Field(discriminator='kind')]

class LabelFilterByInput(BaseModel):
    """One entry of a label layer's filter picker: draw only the objects whose row in a table this mask's FIELD edge keys into satisfies this rule. Which half applies follows from the column's declared role -- bounds for a measure column, an explicit value set for a categorical one"""
    kind: Annotated[ColorSourceKind | None, GraphQLDefault('COLUMN')] = None
    'Default: COLUMN'
    table: ID | None = None
    column: str | None = None
    join_path: Annotated[tuple[JoinStepInput, ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('join_path', 'joinPath'), serialization_alias='joinPath', default=None)
    'Default: []'
    lens: ID | None = None
    min: float | None = None
    max: float | None = None
    values: tuple[str, ...] | None = None
    exclude: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'
    label: str | None = None

    @_signature_only
    def __init__(self, *, kind: 'ColorSourceKind | None'=None, table: 'IDCoercible | None'=None, column: 'str | None'=None, join_path: 'Iterable[JoinStepInput] | None'=None, lens: 'IDCoercible | None'=None, min: 'float | None'=None, max: 'float | None'=None, values: 'Iterable[str] | None'=None, exclude: 'bool | None'=None, label: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LabelInput(LabelInputTrait, BaseModel):
    """Input type for a label, which specifies a label to associate with a coordinate anchor or an image"""
    label: str
    model_config = ConfigDict(frozen=True, extra='forbid')

class LabelInstanceInput(BaseModel):
    """One mask value and the entity it marks"""
    label: int
    entity: ID

    @_signature_only
    def __init__(self, *, label: 'int', entity: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LabelRenderInput(BaseModel):
    """How a label layer's discrete object ids become color. OMITTED fields keep their current value on an update and take their default on a create; an explicit `null` CLEARS the ones whose null means something, which is what tells 'leave the colouring alone' apart from 'draw none of it'"""
    seed: int | None = Field(default=None, description='The seed of the hash mapping an id to its color. Changing it repaints every object, which is how two touching objects that happened to hash alike are separated (default 0)')
    background: int | None = Field(default=None, description="The id drawn fully transparent -- the 'not an object' value (default 0)")
    opacity: float | None = Field(default=None, description='Opacity applied to the colored ids within the layer, from 0 to 1 (default 1.0)')
    contour: bool | None = Field(default=None, description='Whether objects are drawn as outlines rather than filled, so the data underneath stays visible (default false)')
    contour_width: float | None = Field(validation_alias=AliasChoices('contour_width', 'contourWidth'), serialization_alias='contourWidth', default=None, description='The width of that outline, in pixels of the mask (default 1.0)')
    selected: tuple[int, ...] | None = Field(default=None, description='The ids singled out for emphasis. An empty list means nothing is selected, which is not the same as everything')
    selection_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('selection_color', 'selectionColor'), serialization_alias='selectionColor', default=None, description='The RGBA the selected ids take, overriding their hashed color: four components, each 0..255. Pass `null` to go back to the hashed colour; omit to leave it alone')
    show_unselected: bool | None = Field(validation_alias=AliasChoices('show_unselected', 'showUnselected'), serialization_alias='showUnselected', default=None, description='Whether ids outside the selection still render. False isolates the selection (default true)')
    select_descendants: bool | None = Field(validation_alias=AliasChoices('select_descendants', 'selectDescendants'), serialization_alias='selectDescendants', default=None, description="Whether each selected id also selects everything below it in the keyed table's PARENT column (default false)")
    color_bys: tuple[LabelColorByInput, ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None, description="The colourings this layer offers, in the order a picker should show them -- area through a continuous colormap, cell type through a qualitative one -- instead of hashing each id to a colour. Each names a table reachable from the layer's lens by a FIELD edge (author it with `createTableDataset(keyedBy:)`) and a column that table declares, because a colorBy naming an unrelated table is not a preference to hold onto until the edge shows up, it is a join nothing can execute. Which entry is drawn is `activeColorBy`; publishing a picker is not the same as choosing within it. Replaces the published picker wholesale -- its order is the display order, so there is nothing to merge on. Pass `[]` to remove every colouring and fall back to the hash")
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None, description='Which entry of `colorBys` is drawn, as an index into it. Null hashes each id to a colour -- what having no colouring has always meant. Re-checked against the picker being written, never the stored one: if a new `colorBys` no longer holds the entry that was active, the layer falls back to the hash -- name `activeColorBy` in the same call to point at another entry instead')
    filter_bys: tuple[LabelFilterByInput, ...] | None = Field(validation_alias=AliasChoices('filter_bys', 'filterBys'), serialization_alias='filterBys', default=None, description="The filters this layer offers, in the order a picker should show them -- 'large cells', 'not debris' -- each keeping or dropping objects by a column of a table this mask's FIELD edge keys into. Which half of the rule applies follows from the column's declared role: `min`/`max` bounds over a measure column, an explicit `values` set over a categorical one. Two entries may share a column, because two ranges over one measure are two different rules. Which of them are actually applied is `activeFilterBys`. Replaces the published filters wholesale, as `colorBys` does; pass `[]` to remove every rule and draw all objects")
    active_filter_bys: tuple[int, ...] | None = Field(validation_alias=AliasChoices('active_filter_bys', 'activeFilterBys'), serialization_alias='activeFilterBys', default=None, description='Which entries of `filterBys` are applied, as indices into it. Several at once is the normal case -- they combine with AND, and an object is drawn when every active rule keeps it. Empty applies none of them, so everything draws. Re-checked against the filters being written: a new `filterBys` that no longer holds an applied rule drops it from this set rather than leaving it dangling')

    @_signature_only
    def __init__(self, *, seed: 'int | None'=None, background: 'int | None'=None, opacity: 'float | None'=None, contour: 'bool | None'=None, contour_width: 'float | None'=None, selected: 'Iterable[int] | None'=None, selection_color: 'Iterable[int] | None'=None, show_unselected: 'bool | None'=None, select_descendants: 'bool | None'=None, color_bys: 'Iterable[LabelColorByInput] | None'=None, active_color_by: 'int | None'=None, filter_bys: 'Iterable[LabelFilterByInput] | None'=None, active_filter_bys: 'Iterable[int] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LayerFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    kind: LayerKindChoices | None = None
    blending: BlendingChoices | None = None
    and_: 'LayerFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'LayerFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'LayerFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    scene: ID | None = Field(default=None, description='Filter by the scene this layer is placed in')
    lens: ID | None = Field(default=None, description='Filter image layers by the lens they render')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, kind: 'LayerKindChoices | None'=None, blending: 'BlendingChoices | None'=None, and_: 'LayerFilter | None'=None, or_: 'LayerFilter | None'=None, not_: 'LayerFilter | None'=None, distinct: 'bool | None'=None, scene: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LayerNodeInput(BaseModel):
    """A node in a layer's internal render graph. A 'channel' node samples one single-channel lens through a transfer function; a 'phasor' node reduces an axis to a phasor and colors the pixel by it; a 'blend' node composites its children; a 'projection' node projects theirs over z."""
    kind: str
    label: str | None = None
    lens: ID | None = None
    visible: bool | None = None
    transfer: 'TransferFunctionInput | None' = None
    blending: Blending | None = None
    mode: ProjectionMode | None = None
    phasor_axis: str | None = Field(validation_alias=AliasChoices('phasor_axis', 'phasorAxis'), serialization_alias='phasorAxis', default=None)
    harmonic: int | None = None
    phasor_transfer: 'PhasorTransferInput | None' = Field(validation_alias=AliasChoices('phasor_transfer', 'phasorTransfer'), serialization_alias='phasorTransfer', default=None)
    children: tuple['LayerNodeInput', ...] | None = None

    @_signature_only
    def __init__(self, *, kind: 'str', label: 'str | None'=None, lens: 'IDCoercible | None'=None, visible: 'bool | None'=None, transfer: 'TransferFunctionInput | None'=None, blending: 'Blending | None'=None, mode: 'ProjectionMode | None'=None, phasor_axis: 'str | None'=None, harmonic: 'int | None'=None, phasor_transfer: 'PhasorTransferInput | None'=None, children: 'Iterable[LayerNodeInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LayerRenderGraphInput(BaseModel):
    """The composable render recipe inside a single layer, rooted at a blend node"""
    root: LayerNodeInput
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensBoxInput(BaseModel):
    """A box in any coordinate system an array dataset reaches -- micrometres in a physical space, a sibling dataset's grid through a shared world -- as the selection of a lens: the voxels whose cells the box meets, once the box is composed into the dataset's pixel grid"""
    coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', description="The coordinate system the windows are stated in. The dataset's pixel grid must reach it affinely, walking the transformation edges either way")
    windows: tuple['WindowInput', ...] = Field(description="The box, one window per axis it bounds. A side left open runs to the array's edge, an axis of the grid the box says nothing about is kept whole, and a window may be a plane (min equal to max)")

    @_signature_only
    def __init__(self, *, coordinate_system: 'IDCoercible', windows: 'Iterable[WindowInput]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    created_through_task: str | None = Field(validation_alias=AliasChoices('created_through_task', 'createdThroughTask'), serialization_alias='createdThroughTask', default=None, description='Filter by the rekuest task id the item was created through')
    created_through: ID | None = Field(validation_alias=AliasChoices('created_through', 'createdThrough'), serialization_alias='createdThrough', default=None, description='Filter by the database ID of the task the item was created through (the `createdThrough { id }` field)')
    assigned_by: ID | None = Field(validation_alias=AliasChoices('assigned_by', 'assignedBy'), serialization_alias='assignedBy', default=None, description='Filter by the sub of the user that assigned the creating task')
    created_through_by: ID | None = Field(validation_alias=AliasChoices('created_through_by', 'createdThroughBy'), serialization_alias='createdThroughBy', default=None, description='Filter by the database ID of the user that assigned the creating task (the `createdThroughBy { id }` field)')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    and_: 'LensFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'LensFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'LensFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the lenses satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every lens, restored when what they count changes (a derivation edge, a shape drawn). A key only some kinds declare holds of no lens of another kind. A key no lens declares is refused rather than ignored')
    fits: tuple[FitsConstraintInput, ...] | None = Field(default=None, description="Only objects at least one of these implementations can handle: their `Fits` as `Implementation.fits.compiledPath`, with their agent's hardware.")
    kind: LensKind | None = Field(default=None, description='Filter by the kind of container the lens selects over')
    cropped: bool | None = Field(default=None, description='Filter by whether the lens is a crop: false keeps the lenses over the whole field (a channel, a frame, the whole dataset) and drops those narrowing a SPACE axis; true keeps only the crops. Every lens that is not an array lens counts as uncropped')
    array_spec: tuple[ArrayDatasetSpec, ...] | None = Field(validation_alias=AliasChoices('array_spec', 'arraySpec'), serialization_alias='arraySpec', default=None, description="Filter to the array lenses whose selection satisfies every one of these specs, e.g. [IMAGE] for every plane, single-channel or not, or [PROFILE, TRACE] for what a chart draws as a trace. The spec is the selection's, not the dataset's: an axis counts only when the lens keeps more than one position along it, so one plane of a stack matches [IMAGE] and its dataset [VOLUME]")
    table_spec: tuple[TableDatasetSpec, ...] | None = Field(validation_alias=AliasChoices('table_spec', 'tableSpec'), serialization_alias='tableSpec', default=None, description="Filter to the table lenses whose selection satisfies every one of these specs, e.g. [POINTS_2D, TRACKED]. The spec is the selection's: a coordinate column a window pins to one value (min == max) does not count, so one frame of a tracking table does not match [TIMED]")
    sparse_spec: tuple[SparseDatasetSpec, ...] | None = Field(validation_alias=AliasChoices('sparse_spec', 'sparseSpec'), serialization_alias='sparseSpec', default=None, description='Filter to the sparse lenses whose selection satisfies every one of these specs, e.g. [SLICE] for the lenses a SPARSE colour or filter picker entry accepts. An axis a window pins to one position does not count')
    dataset: ID | None = Field(default=None, description='Filter to the array lenses over this dataset')
    measured_with: ID | None = Field(validation_alias=AliasChoices('measured_with', 'measuredWith'), serialization_alias='measuredWith', default=None, description="Filter to the array lenses over data that measured the same specimen in the same session (MEASUREMENT event) as this lens' dataset: the other contrasts of one MRI session. Nothing when that dataset measured nothing")
    table_dataset: ID | None = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset', default=None, description='Filter to the lenses over this table dataset')
    sparse_dataset: ID | None = Field(validation_alias=AliasChoices('sparse_dataset', 'sparseDataset'), serialization_alias='sparseDataset', default=None, description='Filter to the lenses over this sparse dataset')
    mesh_collection: ID | None = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection', default=None, description='Filter to the lenses over this mesh collection')
    network_collection: ID | None = Field(validation_alias=AliasChoices('network_collection', 'networkCollection'), serialization_alias='networkCollection', default=None, description='Filter to the lenses over this network collection')
    annotation_collection: ID | None = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection', default=None, description='Filter to the lenses over this annotation collection')
    fixture: ID | None = Field(default=None, description='Filter to the lenses over this fixture')
    sliced: bool | None = Field(default=None, description='Filter by whether the lens cuts anything out of its container. True keeps the crops, sub-volumes and windows; false the whole lenses, one per container -- a list meant for people usually wants true')
    not_derived: bool | None = Field(validation_alias=AliasChoices('not_derived', 'notDerived'), serialization_alias='notDerived', default=None, description='Filter array lenses by whether their dataset was acquired rather than computed: true keeps the lenses over the roots, false those over a derived dataset -- the same line `ArrayDatasetFilter.notDerived` draws. Only array lenses are judged: a lens over a table, sparse dataset, mesh, network or annotation collection passes true and fails false')
    search: str | None = Field(default=None, description="Search by the lens' own name or, since most lenses have none and are known by their container's, by its container's label: the name of a dataset, table, sparse dataset or annotation collection, the name or store key of a mesh or network collection (case-insensitive substring)")
    placeable_in: 'LensPlaceableFilter | None' = Field(validation_alias=AliasChoices('placeable_in', 'placeableIn'), serialization_alias='placeableIn', default=None, description='Filter to lenses placeable into a coordinate system: those whose space reaches it across steps that compose into one affine map, walking the transformation edges. Takes a *space*, not a scene -- pass `scene.worldCoordinateSystem.id` to ask it of a scene. `derivedOnly` and `asLayer` narrow the answer for a particular picker; with neither, this is the whole set layer creation would accept')
    judged: ID | None = Field(default=None, description='Filter to the lenses this annotation was judged on: what a person drew it over. A stored fact, not geometry; `relatedTo` asks where the shape lies')
    related_to: 'LensRelationInput | None' = Field(validation_alias=AliasChoices('related_to', 'relatedTo'), serialization_alias='relatedTo', default=None, description='Filter to the lenses related to an annotation by `relation`. The mirror of `AnnotationFilter.relatedTo`')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, created_through_task: 'str | None'=None, created_through: 'IDCoercible | None'=None, assigned_by: 'IDCoercible | None'=None, created_through_by: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, and_: 'LensFilter | None'=None, or_: 'LensFilter | None'=None, not_: 'LensFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, fits: 'Iterable[FitsConstraintInput] | None'=None, kind: 'LensKind | None'=None, cropped: 'bool | None'=None, array_spec: 'Iterable[ArrayDatasetSpec] | None'=None, table_spec: 'Iterable[TableDatasetSpec] | None'=None, sparse_spec: 'Iterable[SparseDatasetSpec] | None'=None, dataset: 'IDCoercible | None'=None, measured_with: 'IDCoercible | None'=None, table_dataset: 'IDCoercible | None'=None, sparse_dataset: 'IDCoercible | None'=None, mesh_collection: 'IDCoercible | None'=None, network_collection: 'IDCoercible | None'=None, annotation_collection: 'IDCoercible | None'=None, fixture: 'IDCoercible | None'=None, sliced: 'bool | None'=None, not_derived: 'bool | None'=None, search: 'str | None'=None, placeable_in: 'LensPlaceableFilter | None'=None, judged: 'IDCoercible | None'=None, related_to: 'LensRelationInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensNominalInput(BaseModel):
    """What LENS is sold as. Published for codegen; the wire type is the flat NominalInput"""
    focal_length: Length | None = Field(validation_alias=AliasChoices('focal_length', 'focalLength'), serialization_alias='focalLength', default=None, description="A lens' focal length")
    numerical_aperture: float | None = Field(validation_alias=AliasChoices('numerical_aperture', 'numericalAperture'), serialization_alias='numericalAperture', default=None, description='Numerical aperture')
    magnification: float | None = Field(default=None, description="An objective's engraved magnification, or a camera adapter's")

    @_signature_only
    def __init__(self, *, focal_length: 'LengthCoercible | None'=None, numerical_aperture: 'float | None'=None, magnification: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensPlaceableFilter(BaseModel):
    """What a lens picker is asking for: a destination space, and optionally which sort of candidate. Structured rather than a bare space id because `derivedOnly` and `asLayer` are qualifications *of* the placeability question -- a lens is not derived or label-shaped in the abstract, it is those things on the way into a particular space"""
    space: ID = Field(description='The space to be placed into. A *space*, not a scene: every scene over one world offers the same candidates, so a scene-shaped argument would ask for more than the answer depends on. Pass `scene.worldCoordinateSystem.id` to ask it of a scene')
    derived_only: bool | None = Field(validation_alias=AliasChoices('derived_only', 'derivedOnly'), serialization_alias='derivedOnly', default=None, description="Keep only the lenses that *needed* a lineage tree to get here: the segmentations, deconvolutions and projections placed by an ancestor's registration. What the space registers directly is dropped, even when it is itself a derived dataset -- it does not need its lineage to be placeable. A narrowing of the candidate list and nothing more: every lens it keeps is one `createLayer` accepts, and every lens it drops is too")
    as_layer: LayerKind | None = Field(validation_alias=AliasChoices('as_layer', 'asLayer'), serialization_alias='asLayer', default=None, description='Keep only the lenses that could source a layer of this kind, named as `LayerKind` names it. The six array kinds require the lens to be drawable at all -- an x and a y axis of more than one pixel, the gate layer creation applies -- and three ask something further: `LABEL` a primary derivation declaring CATEGORIZED, `RGB` a channel axis with at least three positions to cut the components from, and `PHASOR` a MICROTIME or SPECTRUM axis. `RGB` is capacity only -- whether those three channels *are* red, green and blue is not a question any axis can answer, which is why RGB is never inferred. The five container kinds keep the lenses over the container the kind draws: `POINT` and `TRACK` a table with coordinate columns, `MESH` a mesh collection, `NETWORK` a network collection, `ANNOTATION` an annotation collection; a sparse lens answers `placeableIn` without `asLayer` only, since nothing draws a matrix. Note that *omitting* this applies no renderability gate, so `IMAGE` is a real narrowing rather than a no-op: the unqualified filter answers what is placeable, which is a spatial question, not what is drawable')

    @_signature_only
    def __init__(self, *, space: 'IDCoercible', derived_only: 'bool | None'=None, as_layer: 'LayerKind | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensRelationInput(BaseModel):
    """The lenses related to an annotation"""
    annotation: ID | None = None
    relation: Annotated[AnnotationLensRelation | None, GraphQLDefault('OVERLAPS')] = None
    'Default: OVERLAPS'

    @_signature_only
    def __init__(self, *, annotation: 'IDCoercible | None'=None, relation: 'AnnotationLensRelation | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LightEdgeInput(BaseModel):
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

class LightPortInput(BaseModel):
    """Input definition for an optical port on an element."""
    id: ID | None = None
    name: str
    role: PortRole
    channel: Annotated[ChannelKind | None, GraphQLDefault('FREE_SPACE')] = None
    'Default: FREE_SPACE'
    spectrum: 'SpectrumInput | None' = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible | None'=None, name: 'str', role: 'PortRole', channel: 'ChannelKind | None'=None, spectrum: 'SpectrumInput | LengthRange | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LineageRootInput(BaseModel):
    """The node a lineage walk starts from"""
    kind: LineageNodeKind = Field(description='What the root is')
    id: ID = Field(description='Its ID')

    @_signature_only
    def __init__(self, *, kind: 'LineageNodeKind', id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LineageStepInput(BaseModel):
    """One step of a path down the lineage: what a node further down must be. Every field set must hold; none set matches anything"""
    app: str | None = Field(default=None, description="Made with this app (its identifier, e.g. 'openuc'): the app `lineage` names on a node, from its creation's provenance record")
    action: str | None = Field(default=None, description='Made under a task running this action, by its hash: what `lineage` names on the edge into it (`action.hash`). A node made without a task, or under a token from before rekuest named actions, never matches')
    kinds: tuple[LineageNodeKind, ...] | None = Field(default=None, description='Of one of these kinds')
    key: DerivationKey | None = Field(default=None, description='Created with this key: what its app called the output (`mask`). Roots carry `root`')
    origin: Origin | None = Field(default=None, description="Made from the step before it by a function (COMPUTED) or a person (JUDGED); a file's conversion is neither. A path asking for JUDGED anywhere also reaches the shapes judged on data, by their collection")
    direct: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None, description='The very next hop below the node the previous step matched (the root, for the first) rather than any number of hops below it, past nodes that match nothing')
    'The very next hop below the node the previous step matched (the root, for the first) rather than any number of hops below it, past nodes that match nothing\nDefault: False'

    @_signature_only
    def __init__(self, *, app: 'str | None'=None, action: 'str | None'=None, kinds: 'Iterable[LineageNodeKind] | None'=None, key: 'DerivationKey | None'=None, origin: 'Origin | None'=None, direct: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LookupStopInput(BaseModel):
    """One control point of an intensity transfer curve: a raw intensity, and the normalized value it maps to. The two sides are on different scales -- `position` in the data's units, `value` in the 0..1 the colormap is indexed with"""
    position: float
    value: float
    model_config = ConfigDict(frozen=True, extra='forbid')

class MeasuredArrayDatasetFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    key: DerivationKey | None = Field(default=None, description='Only what its app called this output (`mask`): the `key` it was created with. Roots carry `root`')
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring) or by the meaning of the query against name and description. Ranked: an exact match, then a prefix, then other textual matches by trigram similarity, then by meaning; an explicit `ordering` replaces that ranking')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    created_through_task: str | None = Field(validation_alias=AliasChoices('created_through_task', 'createdThroughTask'), serialization_alias='createdThroughTask', default=None, description='Filter by the rekuest task id the item was created through')
    created_through: ID | None = Field(validation_alias=AliasChoices('created_through', 'createdThrough'), serialization_alias='createdThrough', default=None, description='Filter by the database ID of the task the item was created through (the `createdThrough { id }` field)')
    assigned_by: ID | None = Field(validation_alias=AliasChoices('assigned_by', 'assignedBy'), serialization_alias='assignedBy', default=None, description='Filter by the sub of the user that assigned the creating task')
    created_through_by: ID | None = Field(validation_alias=AliasChoices('created_through_by', 'createdThroughBy'), serialization_alias='createdThroughBy', default=None, description='Filter by the database ID of the user that assigned the creating task (the `createdThroughBy { id }` field)')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    description: 'StrFilterLookup | None' = None
    and_: 'MeasuredArrayDatasetFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'MeasuredArrayDatasetFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'MeasuredArrayDatasetFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the datasets satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every dataset (`@mikro/value_kind` restored whenever a derivation edge leaving it is drawn). A key datasets do not declare is refused rather than ignored')
    instrument: ID | None = Field(default=None, description='Only the datasets acquired on this instrument: a state of its modality at one of their anchors names it')
    part: ID | None = Field(default=None, description='Only the datasets acquired on an instrument with this part (or a part merged into it): it was in the instrument, whether or not a channel used it')
    setup: ID | None = Field(default=None, description='Only the datasets acquired on any revision of this setup')
    fits: tuple[FitsConstraintInput, ...] | None = Field(default=None, description="Only objects at least one of these implementations can handle: their `Fits` as `Implementation.fits.compiledPath`, with their agent's hardware.")
    folder: ID | None = Field(default=None, description='Filter by the folder this dataset is filed in')
    folders: tuple[ID, ...] | None = Field(default=None, description='Filter by a list of folder IDs')
    spec: tuple[ArrayDatasetSpec, ...] | None = Field(default=None, description='Filter to datasets satisfying every one of these specs, e.g. [VOLUME, TIMESERIES] for 3D timelapses. Materialized at creation from the axes of the intrinsic coordinate system and the level-0 shape; an axis counts only when it has more than one position, so a stack of one plane is an IMAGE and a single frame is not a TIMESERIES (use `hasAxisTypes` to ask whether an axis is declared at all). A dataset carries one spatial spec (by how many such SPACE axes it has) plus a modifier per non-spatial axis type it has more than one position along (TIMESERIES, MULTICHANNEL, SPECTRAL, FLIM, DISPLACEMENT_FIELD, COORDINATE_FIELD, INDEXED), and TRACE when it is a curve along one measured axis -- `[TRACE]` finds what a chart can draw whole. Two spatial specs together match nothing')
    has_axis_types: tuple[AxisType, ...] | None = Field(validation_alias=AliasChoices('has_axis_types', 'hasAxisTypes'), serialization_alias='hasAxisTypes', default=None, description='Filter to datasets whose intrinsic coordinate system carries every one of these axis types, e.g. [TIME, CHANNEL]. The raw form of `spec`: it asks whether an axis is declared at all, where a spec counts it only when it has more than one position')
    axes: tuple[AxisConstraintInput, ...] | None = Field(default=None, description='Filter to datasets whose axes match every one of these: [{type: SPACE, size: {gte: 512}, count: {gte: 2}}] for at least two spatial axes of 512 or more pixels, [{type: TIME, count: {exact: 0}}] for none in time. Read off the intrinsic system and the full-resolution shape')
    source_compression: SourceCompression | None = Field(validation_alias=AliasChoices('source_compression', 'sourceCompression'), serialization_alias='sourceCompression', default=None, description='Only the datasets said to be this: what compression had done to their values before they came here. One nobody said anything of is neither')
    multiscale: bool | None = Field(default=None, description='Filter by whether the dataset carries a resolution pyramid: true for the multiscale ones, false for those with a single level')
    has_physical_space: bool | None = Field(validation_alias=AliasChoices('has_physical_space', 'hasPhysicalSpace'), serialization_alias='hasPhysicalSpace', default=None, description="Filter by whether the dataset has an edge into a space with real units. False finds the data that is still only pixels, with no pixel size or stage pose recorded. Unrelated to a phasor histogram's `calibrated`, which is about reference correction")
    scene: ID | None = Field(default=None, description="Filter to datasets rendered in this scene, through their lenses' layers. What is actually staged there -- for what merely could be, use `placeableIn`")
    placeable_in: ID | None = Field(validation_alias=AliasChoices('placeable_in', 'placeableIn'), serialization_alias='placeableIn', default=None, description='Filter to datasets placeable into this coordinate system: those with a lens whose space reaches it across steps that compose into one affine map, walking the transformation edges. A route crossing a FIELD is not one -- it relates the two spaces by the values of an array, which no renderer can draw with, so such a dataset is not offered and `createLayer` would refuse it. Takes a *space*, not a scene, because that is all the answer depends on -- every scene over one world offers the same candidates. Pass `scene.worldCoordinateSystem.id` to ask it of a scene. What could be staged there -- for what already is, use `scene`')
    derived_from: ID | None = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None, description='Filter to the datasets computed from this one -- the deconvolutions, segmentations and projections that named a space of it as their parent. Every child, not just the ones it places: a fusion that named it second is listed, and so is a child whose derivation is UNMAPPABLE, since it still came from here')
    descendant_of: DescendantOfInput | None = Field(validation_alias=AliasChoices('descendant_of', 'descendantOf'), serialization_alias='descendantOf', default=None, description="Filter to the datasets computed from a dataset (or a lens' dataset), transitively: its children, theirs, down to `depth`. `derivedFrom` is the one-hop case")
    segmentation: SegmentationKind | None = Field(default=None, description='Filter to the datasets with an anchor recording a segmentation of this kind: the instance or semantic label maps')
    labelled_by: AnnotationKind | None = Field(validation_alias=AliasChoices('labelled_by', 'labelledBy'), serialization_alias='labelledBy', default=None, description='Filter to the label maps whose values are shapes of this kind: a derivation edge of theirs names shapes with the label each became (`DerivedFromInput.labels`), e.g. PATH for an instance map with one id per traced path')
    not_derived: bool | None = Field(validation_alias=AliasChoices('not_derived', 'notDerived'), serialization_alias='notDerived', default=None, description="Filter for datasets that were acquired rather than computed: true for the roots, those with no derivation edge into another dataset's space")
    source_file: ID | None = Field(validation_alias=AliasChoices('source_file', 'sourceFile'), serialization_alias='sourceFile', default=None, description='Filter to the datasets converted from this file -- every series of it, unless `sourceSeriesIdentifier` narrows that. A file link, not a derivation: this asks which bytes the arrays were read out of, where `derivedFrom` asks which data they were computed from. A dataset can honestly answer both')
    source_series_identifier: str | None = Field(validation_alias=AliasChoices('source_series_identifier', 'sourceSeriesIdentifier'), serialization_alias='sourceSeriesIdentifier', default=None, description='Filter to the datasets converted from one series of a file. Pair it with `sourceFile`; alone it matches that series identifier in any file')
    has_source_file: bool | None = Field(validation_alias=AliasChoices('has_source_file', 'hasSourceFile'), serialization_alias='hasSourceFile', default=None, description='Filter by whether the dataset was converted out of a file: true for the series a converter read from an upload, false for data written straight in (by an app, an agent, a script). Pair `false` with `notDerived` for the acquired data that came without a file')
    acquired_after: datetime | None = Field(validation_alias=AliasChoices('acquired_after', 'acquiredAfter'), serialization_alias='acquiredAfter', default=None, description='Filter to datasets acquired, at least in part, after this moment: their `acquisitionEnd` is at or after it. With `acquiredBefore`, the datasets whose acquisition overlaps the window. A dataset with no stated acquisition time never matches')
    acquired_before: datetime | None = Field(validation_alias=AliasChoices('acquired_before', 'acquiredBefore'), serialization_alias='acquiredBefore', default=None, description='Filter to datasets acquired, at least in part, before this moment: their `acquisitionStart` is at or before it. With `acquiredAfter`, the datasets whose acquisition overlaps the window. A dataset with no stated acquisition time never matches')
    has_derivation_conflicts: bool | None = Field(validation_alias=AliasChoices('has_derivation_conflicts', 'hasDerivationConflicts'), serialization_alias='hasDerivationConflicts', default=None, description="Filter by whether the dataset's anchors contradict each other: true finds the nonsensical metadata (`derivationConflicts`), false the consistent")
    has_default_scene: bool | None = Field(validation_alias=AliasChoices('has_default_scene', 'hasDefaultScene'), serialization_alias='hasDefaultScene', default=None, description='Filter by whether the dataset nominates a scene to open (through its whole lens). False finds the ones with no thumbnail')
    about: EntityFilter | None = Field(default=None, description='Only datasets measuring (a MEASURES mention on any of their anchors) an entity matching this: what it was the image of')
    channel: ChannelInput | None = Field(default=None, description='Only datasets with a channel known to show `shows` and/or to detect `fluorophore` (both on one channel), with one of `evidence` if given. Read from the stored labelling; a fact resting on a column you are blind to is not shown')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, key: 'DerivationKey | None'=None, ids: 'Iterable[IDCoercible] | None'=None, search: 'str | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, created_through_task: 'str | None'=None, created_through: 'IDCoercible | None'=None, assigned_by: 'IDCoercible | None'=None, created_through_by: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, description: 'StrFilterLookup | None'=None, and_: 'MeasuredArrayDatasetFilter | None'=None, or_: 'MeasuredArrayDatasetFilter | None'=None, not_: 'MeasuredArrayDatasetFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, instrument: 'IDCoercible | None'=None, part: 'IDCoercible | None'=None, setup: 'IDCoercible | None'=None, fits: 'Iterable[FitsConstraintInput] | None'=None, folder: 'IDCoercible | None'=None, folders: 'Iterable[IDCoercible] | None'=None, spec: 'Iterable[ArrayDatasetSpec] | None'=None, has_axis_types: 'Iterable[AxisType] | None'=None, axes: 'Iterable[AxisConstraintInput] | None'=None, source_compression: 'SourceCompression | None'=None, multiscale: 'bool | None'=None, has_physical_space: 'bool | None'=None, scene: 'IDCoercible | None'=None, placeable_in: 'IDCoercible | None'=None, derived_from: 'IDCoercible | None'=None, descendant_of: 'DescendantOfInput | None'=None, segmentation: 'SegmentationKind | None'=None, labelled_by: 'AnnotationKind | None'=None, not_derived: 'bool | None'=None, source_file: 'IDCoercible | None'=None, source_series_identifier: 'str | None'=None, has_source_file: 'bool | None'=None, acquired_after: 'datetime | None'=None, acquired_before: 'datetime | None'=None, has_derivation_conflicts: 'bool | None'=None, has_default_scene: 'bool | None'=None, about: 'EntityFilter | None'=None, channel: 'ChannelInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MeasuredFromInput(BaseModel):
    """Data, and whether what was made from it counts too"""
    kind: LineageNodeKind = Field(description='What it is')
    id: ID = Field(description='Its ID')
    via_derived: Annotated[bool | None, GraphQLDefault('True')] = Field(validation_alias=AliasChoices('via_derived', 'viaDerived'), serialization_alias='viaDerived', default=None, description='Also what was measured from anything made from it: a deconvolution, a crop, a mask')
    'Also what was measured from anything made from it: a deconvolution, a crop, a mask\nDefault: True'

    @_signature_only
    def __init__(self, *, kind: 'LineageNodeKind', id: 'IDCoercible', via_derived: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MeasuredInput(BaseModel):
    """One piece of acquired data, and of what"""
    source: 'MentionSourceInput' = Field(description='The data: an anchor (a dataset, or a channel of it) or a scalar; acquired, never computed')
    entity: ID = Field(description='What it was taken of: a SPECIMEN')
    feature: Annotated[str | None, GraphQLDefault('general')] = Field(default=None, description='Which feature of it the data is about: `general` (the whole thing), `soma`')
    'Which feature of it the data is about: `general` (the whole thing), `soma`\nDefault: general'

    @_signature_only
    def __init__(self, *, source: 'MentionSourceInput', entity: 'IDCoercible', feature: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MeasuredRootFilter(BaseModel):
    """What narrows `measuredRoots`: `roots`' filter, and what the data is about. A field left out does not narrow"""
    owner: ID | None = Field(default=None, description='Only what this user created, by their subject ID. Kinds that record no creator drop out')
    collaboration: ID | None = Field(default=None, description='Only what is in this collaboration, by its key: put in, or part of what was -- what `inCollaboration` lists. A file counts when it, or a series converted out of it, is in it')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Only what was created at or after this moment')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Only what was created at or before this moment')
    acquired_after: datetime | None = Field(validation_alias=AliasChoices('acquired_after', 'acquiredAfter'), serialization_alias='acquiredAfter', default=None, description='Only what was acquired, at least in part, at or after this moment -- the same overlap as `ArrayDatasetFilter.acquiredAfter`. A file is judged by the series converted out of it; kinds with no acquisition time drop out')
    acquired_before: datetime | None = Field(validation_alias=AliasChoices('acquired_before', 'acquiredBefore'), serialization_alias='acquiredBefore', default=None, description='Only what was acquired, at least in part, at or before this moment -- the same overlap as `ArrayDatasetFilter.acquiredBefore`. A file is judged by the series converted out of it; kinds with no acquisition time drop out')
    search: str | None = Field(default=None, description='Only what is named with this text, anywhere in the name, ignoring case, or (array and table datasets) whose name and description mean something close to it. A file also matches by the name of a series converted out of it. An unnamed mesh or network collection never matches. Ranked instead of newest first: an exact match, then a prefix, then other textual matches by trigram similarity, then by meaning')
    app: str | None = Field(default=None, description="Only what was made with this app (its identifier, e.g. 'openuc'): through one of its clients, by a task or not, as the creation's provenance record names it -- the app `lineage` names on a node")
    derived: tuple[LineageStepInput, ...] | None = Field(default=None, description='Only roots something was made from along these steps, in order: what `derivedLineage` would find from the root, walked 8 hops deep. Each root is walked until its first match, so a selective path over many roots costs a walk per root')
    spec: tuple[ArrayDatasetSpec, ...] | None = Field(default=None, description='Only data satisfying every one of these specs, as `ArrayDatasetFilter.spec` reads them, e.g. [VOLUME, TIMESERIES]. A file is judged by the series converted out of it, and matches only when one series meets both this and the acquisition window; kinds that are not array data drop out')
    axes: tuple[AxisConstraintInput, ...] | None = Field(default=None, description='Only array data whose axes match every one of these, as `ArrayDatasetFilter.axes` reads them: [{type: SPACE, size: {gte: 512}, count: {gte: 2}}]. A file is judged by the series converted out of it, as for `spec`; kinds that are not array data drop out')
    about: EntityFilter | None = Field(default=None, description="Only data measuring an entity matching this, as `measuredArrayDatasets`' `about` reads it. A file is judged by the series converted out of it, and matches only when one series meets this with `spec` and the acquisition window; kinds that are not array data drop out")
    channel: ChannelInput | None = Field(default=None, description="Only data with a channel known to show `shows` and/or detect `fluorophore`, as `measuredArrayDatasets`' `channel` reads it. A file is judged by the series converted out of it, like `about`")

    @_signature_only
    def __init__(self, *, owner: 'IDCoercible | None'=None, collaboration: 'IDCoercible | None'=None, created_after: 'datetime | None'=None, created_before: 'datetime | None'=None, acquired_after: 'datetime | None'=None, acquired_before: 'datetime | None'=None, search: 'str | None'=None, app: 'str | None'=None, derived: 'Iterable[LineageStepInput] | None'=None, spec: 'Iterable[ArrayDatasetSpec] | None'=None, axes: 'Iterable[AxisConstraintInput] | None'=None, about: 'EntityFilter | None'=None, channel: 'ChannelInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MentionLabelsInput(BaseModel):
    """A whole mask's labels in one call"""
    segmentation: ID = Field(description="The anchor carrying the mask's Segmentation spoke")
    instances: tuple[LabelInstanceInput, ...] | None = None
    classes: tuple[LabelClassInput, ...] | None = None
    feature: Annotated[str | None, GraphQLDefault('general')] = Field(default=None, description='The feature every label is (`general`, `soma`): stated once for the whole mask')
    'The feature every label is (`general`, `soma`): stated once for the whole mask\nDefault: general'

    @_signature_only
    def __init__(self, *, segmentation: 'IDCoercible', instances: 'Iterable[LabelInstanceInput] | None'=None, classes: 'Iterable[LabelClassInput] | None'=None, feature: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MentionSourceInput(BaseModel):
    """What a mention points from: exactly one (`label` goes with `segmentation`)"""
    anchor: ID | None = Field(default=None, description='A coordinate anchor: a dataset, or a position in it')
    annotation: ID | None = Field(default=None, description='A shape')
    segmentation: ID | None = Field(default=None, description="The anchor carrying a mask's Segmentation spoke")
    label: int | None = Field(default=None, description='The mask value (positive)')
    scalar: ID | None = Field(default=None, description='A scalar dataset')

    @_signature_only
    def __init__(self, *, anchor: 'IDCoercible | None'=None, annotation: 'IDCoercible | None'=None, segmentation: 'IDCoercible | None'=None, label: 'int | None'=None, scalar: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MeshCollectionFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    key: DerivationKey | None = Field(default=None, description='Only what its app called this output (`mask`): the `key` it was created with. Roots carry `root`')
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'MeshCollectionFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'MeshCollectionFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'MeshCollectionFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    search: str | None = Field(default=None, description="Search by the collection's label: its name, or its store's key (case-insensitive substring)")
    folder: ID | None = Field(default=None, description='Filter by the folder this mesh collection is filed in')
    folders: tuple[ID, ...] | None = Field(default=None, description='Filter by a list of folder IDs')
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None, description="Filter by the coordinate system the mesh geometry is expressed in (the collection's own)")
    dataset: ID | None = Field(default=None, description='Filter by the dataset the meshes were extracted from, following the derivation edge')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, key: 'DerivationKey | None'=None, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'MeshCollectionFilter | None'=None, or_: 'MeshCollectionFilter | None'=None, not_: 'MeshCollectionFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, search: 'str | None'=None, folder: 'IDCoercible | None'=None, folders: 'Iterable[IDCoercible] | None'=None, coordinate_system: 'IDCoercible | None'=None, dataset: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
MeshColorByInput = Annotated[ColumnColorByInput | SparseColorByInput, Field(discriminator='kind')]

class MeshFilterByInput(BaseModel):
    """Draw only the objects whose row in a table this collection's FIELD edge keys into satisfies this rule. Which half applies follows from the column's declared role -- bounds for a measure column, an explicit value set for a categorical one"""
    kind: Annotated[ColorSourceKind | None, GraphQLDefault('COLUMN')] = None
    'Default: COLUMN'
    table: ID | None = None
    column: str | None = None
    join_path: Annotated[tuple[JoinStepInput, ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('join_path', 'joinPath'), serialization_alias='joinPath', default=None)
    'Default: []'
    lens: ID | None = None
    min: float | None = None
    max: float | None = None
    values: tuple[str, ...] | None = None
    exclude: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'
    label: str | None = None

    @_signature_only
    def __init__(self, *, kind: 'ColorSourceKind | None'=None, table: 'IDCoercible | None'=None, column: 'str | None'=None, join_path: 'Iterable[JoinStepInput] | None'=None, lens: 'IDCoercible | None'=None, min: 'float | None'=None, max: 'float | None'=None, values: 'Iterable[str] | None'=None, exclude: 'bool | None'=None, label: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ModulatorConfigInput(BaseModel):
    """What MODULATOR was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    period: Length | None = Field(default=None, description='From one stripe of a modulator to the next, at the sample')
    angle: Angle | None = Field(default=None, description="Rotation of a polarizer or waveplate, or of a modulator's stripes")
    phase: Angle | None = Field(default=None, description="How far a modulator's stripes are shifted; 360 deg is one period")
    frequency: Frequency | None = Field(default=None, description='How fast a modulator switches the beam')

    @_signature_only
    def __init__(self, *, period: 'LengthCoercible | None'=None, angle: 'AngleCoercible | None'=None, phase: 'AngleCoercible | None'=None, frequency: 'FrequencyCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MoveClassMentionInput(BaseModel):
    """Re-point a class mention: its id and who made it stay"""
    id: ID
    kind: ID | None = Field(default=None, description='The kind it now shows; left out, the same')
    feature: str | None = Field(default=None, description='The feature of it; left out, the same')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', kind: 'IDCoercible | None'=None, feature: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MoveInstanceMentionInput(BaseModel):
    """Re-point an instance mention: its id and who made it stay"""
    id: ID
    entity: ID | None = Field(default=None, description='The thing it now is or is about; left out, the same')
    feature: str | None = Field(default=None, description='The feature of it; left out, the same')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', entity: 'IDCoercible | None'=None, feature: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
MrComponentInput = Annotated[MrCoilInput | MrCustomComponentInput | MrGradientInput | MrMagnetInput | MrScannerInput | MrShimInput | MrTableInput, Field(discriminator='kind')]

class MrDiffusionInput(BaseModel):
    """The diffusion weighting of one volume"""
    b_value: GenericQuantity = Field(validation_alias=AliasChoices('b_value', 'bValue'), serialization_alias='bValue')
    direction: tuple[float, ...] | None = Field(default=None, description='Unit gradient direction (x, y, z) in scanner space')

    @_signature_only
    def __init__(self, *, b_value: 'GenericQuantityCoercible', direction: 'Iterable[float] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrEncodingAxisInput(BaseModel):
    """A dataset axis an encoding ran along, and the sense it was traversed in"""
    axis: str = Field(description="A dataset axis name, e.g. 'y'")
    reversed: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'
    model_config = ConfigDict(frozen=True, extra='forbid')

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

class MrPulseTrainInput(BaseModel):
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

class MrRecordingInput(BaseModel):
    """The MR scanner a dataset was recorded with. What it played is in the `recording`: a pulse is a HOLD of the transmit coil, an echo a READ of the receive coil, a repetition a LOOP, and a RECONSTRUCTION is around what the image was calculated from"""
    hardware: MrHardwareInput
    contrast_agent: str | None = Field(validation_alias=AliasChoices('contrast_agent', 'contrastAgent'), serialization_alias='contrastAgent', default=None)
    model_config = ConfigDict(frozen=True, extra='forbid')

class MrStateInput(BaseModel):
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

class NamedSettingInput(BaseModel):
    """A setting only the vendor has a name for"""
    name: str = Field(description='What the vendor calls it')
    value: AxisValueInput = Field(description='What it was')

    @_signature_only
    def __init__(self, *, name: 'str', value: 'AxisValueInput | PlainValue') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class NetworkCollectionFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    key: DerivationKey | None = Field(default=None, description='Only what its app called this output (`mask`): the `key` it was created with. Roots carry `root`')
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'NetworkCollectionFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'NetworkCollectionFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'NetworkCollectionFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    search: str | None = Field(default=None, description="Search by the collection's label: its name, or its store's key (case-insensitive substring)")
    folder: ID | None = Field(default=None, description='Filter by the folder this network collection is filed in')
    folders: tuple[ID, ...] | None = Field(default=None, description='Filter by a list of folder IDs')
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None, description="Filter by the coordinate system the network geometry is expressed in (the collection's own)")
    dataset: ID | None = Field(default=None, description='Filter by the dataset the networkes were extracted from, following the derivation edge')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, key: 'DerivationKey | None'=None, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'NetworkCollectionFilter | None'=None, or_: 'NetworkCollectionFilter | None'=None, not_: 'NetworkCollectionFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, search: 'str | None'=None, folder: 'IDCoercible | None'=None, folders: 'Iterable[IDCoercible] | None'=None, coordinate_system: 'IDCoercible | None'=None, dataset: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
NetworkColorByInput = Annotated[ColumnColorByInput | GraphColorByInput | SparseColorByInput, Field(discriminator='kind')]

class NetworkFilterByInput(BaseModel):
    """Draw only the objects -- or, for a GRAPH rule, the nodes and segments -- whose value satisfies this rule. Which half applies follows from the source: bounds for a measure column, a sparse slice or a graph attribute; an explicit value set for a categorical column"""
    kind: Annotated[ColorSourceKind | None, GraphQLDefault('COLUMN')] = None
    'Default: COLUMN'
    table: ID | None = None
    column: str | None = None
    join_path: Annotated[tuple[JoinStepInput, ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('join_path', 'joinPath'), serialization_alias='joinPath', default=None)
    'Default: []'
    lens: ID | None = None
    attribute: str | None = None
    target: GraphTarget | None = None
    min: float | None = None
    max: float | None = None
    values: tuple[str, ...] | None = None
    exclude: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'
    label: str | None = None

    @_signature_only
    def __init__(self, *, kind: 'ColorSourceKind | None'=None, table: 'IDCoercible | None'=None, column: 'str | None'=None, join_path: 'Iterable[JoinStepInput] | None'=None, lens: 'IDCoercible | None'=None, attribute: 'str | None'=None, target: 'GraphTarget | None'=None, min: 'float | None'=None, max: 'float | None'=None, values: 'Iterable[str] | None'=None, exclude: 'bool | None'=None, label: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class NewEntityInput(BaseModel):
    """A thing made with its first mention, in the same transaction: a mention refused takes it back"""
    kind: ID | None = Field(default=None, description='Its kind, by id')
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None, description='Its kind, by key; a new one is a STRUCTURE for a MARKS, a SPECIMEN for a MEASURES')
    name: str | None = Field(default=None, description="Its name; left out, its kind's next (`Neuron 8`), picked with the kind locked so two at once never share one")
    part_of: ID | None = Field(validation_alias=AliasChoices('part_of', 'partOf'), serialization_alias='partOf', default=None, description='What it is in; left out, for a MARKS of a kind that is not measured, the sample the data under the source measures (the most specific, nearest one; several are refused, none leaves it in nothing)')

    @_signature_only
    def __init__(self, *, kind: 'IDCoercible | None'=None, kind_key: 'str | None'=None, name: 'str | None'=None, part_of: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class NominalInput(BaseModel):
    """What a piece is sold as. Only the fields its kind has: LASER and LAMP wavelength/bandwidth/tunable/lampType; LENS focalLength/numericalAperture/magnification; OBJECTIVE magnification/designTubeLength/numericalAperture/immersion/workingDistance; FILTER bands; BEAM_SPLITTER reflects; WAVEPLATE retardance; PHASE_PLATE retardance/vortexCharge; DISPERSER lineSpacing/freeSpectralRange; DETECTOR elements/modes; CCD pixelSize/width/height/modes"""
    wavelength: Length | None = Field(default=None, description="A source's line, e.g. '488 nm'")
    bandwidth: Length | None = Field(default=None, description='How broad a source is: the full width at half maximum')
    tunable: 'SpectrumInput | None' = Field(default=None, description='The range a source can be tuned over')
    lamp_type: str | None = Field(validation_alias=AliasChoices('lamp_type', 'lampType'), serialization_alias='lampType', default=None, description="e.g. 'halogen', 'led'")
    focal_length: Length | None = Field(validation_alias=AliasChoices('focal_length', 'focalLength'), serialization_alias='focalLength', default=None, description="A lens' focal length")
    numerical_aperture: float | None = Field(validation_alias=AliasChoices('numerical_aperture', 'numericalAperture'), serialization_alias='numericalAperture', default=None, description='Numerical aperture')
    magnification: float | None = Field(default=None, description="An objective's engraved magnification, or a camera adapter's")
    design_tube_length: Length | None = Field(validation_alias=AliasChoices('design_tube_length', 'designTubeLength'), serialization_alias='designTubeLength', default=None, description="The tube lens an objective's magnification is engraved for, e.g. '200 mm'")
    immersion: str | None = Field(default=None, description='The medium an objective is made for')
    working_distance: Length | None = Field(validation_alias=AliasChoices('working_distance', 'workingDistance'), serialization_alias='workingDistance', default=None, description='Working distance')
    bands: tuple['SpectrumInput', ...] | None = Field(default=None, description='What a filter lets through')
    reflects: float | None = Field(default=None, description='The fraction a splitter reflects, 0-1')
    pixel_size: Length | None = Field(validation_alias=AliasChoices('pixel_size', 'pixelSize'), serialization_alias='pixelSize', default=None, description="A camera's physical pixel, unbinned")
    width: int | None = Field(default=None, description='Pixels across')
    height: int | None = Field(default=None, description='Pixels down')
    retardance: float | None = Field(default=None, description="Retardance in waves: a waveplate's, or a phase ring's")
    vortex_charge: int | None = Field(validation_alias=AliasChoices('vortex_charge', 'vortexCharge'), serialization_alias='vortexCharge', default=None, description='Turns of phase a vortex plate adds around the axis: 1 makes a doughnut beam')
    line_spacing: Length | None = Field(validation_alias=AliasChoices('line_spacing', 'lineSpacing'), serialization_alias='lineSpacing', default=None, description='From one line of a grating to the next')
    free_spectral_range: Frequency | None = Field(validation_alias=AliasChoices('free_spectral_range', 'freeSpectralRange'), serialization_alias='freeSpectralRange', default=None, description="After how much an etalon's spectrum repeats")
    elements: int | None = Field(default=None, description='How many detectors are read as this one: 32 for an Airyscan')
    modes: tuple[DetectorMode, ...] | None = Field(default=None, description='The modes a detector or camera can work in. One: it can only ever work in that')

    @_signature_only
    def __init__(self, *, wavelength: 'LengthCoercible | None'=None, bandwidth: 'LengthCoercible | None'=None, tunable: 'SpectrumInput | LengthRange | None'=None, lamp_type: 'str | None'=None, focal_length: 'LengthCoercible | None'=None, numerical_aperture: 'float | None'=None, magnification: 'float | None'=None, design_tube_length: 'LengthCoercible | None'=None, immersion: 'str | None'=None, working_distance: 'LengthCoercible | None'=None, bands: 'Iterable[SpectrumInput | LengthRange] | None'=None, reflects: 'float | None'=None, pixel_size: 'LengthCoercible | None'=None, width: 'int | None'=None, height: 'int | None'=None, retardance: 'float | None'=None, vortex_charge: 'int | None'=None, line_spacing: 'LengthCoercible | None'=None, free_spectral_range: 'FrequencyCoercible | None'=None, elements: 'int | None'=None, modes: 'Iterable[DetectorMode] | None'=None) -> None:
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
    magnification: float | None = Field(default=None, description="An objective's engraved magnification, or a camera adapter's")
    design_tube_length: Length | None = Field(validation_alias=AliasChoices('design_tube_length', 'designTubeLength'), serialization_alias='designTubeLength', default=None, description="The tube lens an objective's magnification is engraved for, e.g. '200 mm'")
    numerical_aperture: float | None = Field(validation_alias=AliasChoices('numerical_aperture', 'numericalAperture'), serialization_alias='numericalAperture', default=None, description='Numerical aperture')
    immersion: str | None = Field(default=None, description='The medium an objective is made for')
    working_distance: Length | None = Field(validation_alias=AliasChoices('working_distance', 'workingDistance'), serialization_alias='workingDistance', default=None, description='Working distance')

    @_signature_only
    def __init__(self, *, magnification: 'float | None'=None, design_tube_length: 'LengthCoercible | None'=None, numerical_aperture: 'float | None'=None, immersion: 'str | None'=None, working_distance: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class OffsetPaginationInput(BaseModel):
    """No documentation"""
    offset: Annotated[int | None, GraphQLDefault('0')] = None
    'Default: 0'
    limit: int | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class OmeMetadataInput(BaseModel):
    """Input type for OME metadata"""
    metadata_string: str = Field(validation_alias=AliasChoices('metadata_string', 'metadataString'), serialization_alias='metadataString', description='The OME metadata as a JSON string')
    model_config = ConfigDict(frozen=True, extra='forbid')
OpticalElementInput = Annotated[ApertureElementInput | BeamSplitterElementInput | CCDElementInput | CustomElementInput | DetectorElementInput | FilterElementInput | LampElementInput | LaserElementInput | LensElementInput | MirrorElementInput | ObjectiveElementInput | OtherElementInput | OtherSourceElementInput | PinholeElementInput | PolarizerElementInput | SampleElementInput | ShutterElementInput | WaveplateElementInput, Field(discriminator='kind')]

class OpticalSurfaceInput(BaseModel):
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

class OptikitStateInput(OptikitStateInputTrait, BaseModel):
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

class OrderableInput(BaseModel):
    """A vendor's offer: who sells it, under which number, in which pack"""
    vendor: str = Field(description='Who sells it: Abcam, Thermo Fisher')
    catalog_number: str | None = Field(validation_alias=AliasChoices('catalog_number', 'catalogNumber'), serialization_alias='catalogNumber', default=None, description="The vendor's catalogue number")
    pack_size: str | None = Field(validation_alias=AliasChoices('pack_size', 'packSize'), serialization_alias='packSize', default=None, description='What one order brings: `100 µl`, `5 x 1 mg`')
    url: str | None = Field(default=None, description='Its shop page')
    model_config = ConfigDict(frozen=True, extra='forbid')

class ParameterInput(BaseModel):
    """A parameter or attribute (a column): its key, type, how it reads, and what a value may be"""
    key: str
    type: ParameterType
    label: str | None = None
    description: str | None = None
    unit: str | None = None
    choices: tuple[ChoiceInput, ...] | None = None
    min: float | None = None
    max: float | None = None

    @_signature_only
    def __init__(self, *, key: 'str', type: 'ParameterType', label: 'str | None'=None, description: 'str | None'=None, unit: 'str | None'=None, choices: 'Iterable[ChoiceInput] | None'=None, min: 'float | None'=None, max: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PartFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    and_: 'PartFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'PartFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'PartFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    search: str | None = Field(default=None, description='Search by key, label, model or serial number (case-insensitive substring)')
    kinds: tuple[str, ...] | None = Field(default=None, description='Only parts of these element kinds, e.g. OBJECTIVE')
    apps: tuple[str, ...] | None = Field(default=None, description='Only parts these apps key and describe')
    standing: bool | None = Field(default=None, description='True: only parts that stand for themselves; false: only those merged into another')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, and_: 'PartFilter | None'=None, or_: 'PartFilter | None'=None, not_: 'PartFilter | None'=None, distinct: 'bool | None'=None, search: 'str | None'=None, kinds: 'Iterable[str] | None'=None, apps: 'Iterable[str] | None'=None, standing: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PartIdentifierInput(BaseModel):
    """Names a part. An app is held to `value` being unique within `scope`; the server adds which app from the login"""
    scope: PartScope = Field(description='How much `value` names')
    value: str = Field(description='The serial number, article number or design name')
    model_config = ConfigDict(frozen=True, extra='forbid')

class PartOfInput(BaseModel):
    """An entity and how deep below it"""
    entity: ID
    depth: Annotated[int | None, GraphQLDefault('16')] = None
    'Default: 16'

    @_signature_only
    def __init__(self, *, entity: 'IDCoercible', depth: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ParticipantInput(BaseModel):
    """An entity in a role: an existing one (`entity`), or for an OUT role a new one (`kind` or `kindKey`, `name`)"""
    role: str
    amount: AmountInput | None = Field(default=None, description='(a QUANTIFIED kind) how much it used, in any unit of its dimension: 20 µl of a 1 ml stock')
    entity: ID | None = None
    parameters: Any | None = None
    kind: ID | None = Field(default=None, description="(OUT) a new entity's kind (its id)")
    kind_key: str | None = Field(validation_alias=AliasChoices('kind_key', 'kindKey'), serialization_alias='kindKey', default=None, description="(OUT) a new entity's kind by key, made on first ask of the role's one category: for apps; else `kind`")
    name: str | None = None
    part_of: ID | None = Field(validation_alias=AliasChoices('part_of', 'partOf'), serialization_alias='partOf', default=None)
    reference: str | None = None
    key: str | None = Field(default=None, description="What `madeFrom` of the other participants names it by; unset, its entity's id. Give one to a new (OUT) participant to name it")
    made_from: tuple[str, ...] | None = Field(validation_alias=AliasChoices('made_from', 'madeFrom'), serialization_alias='madeFrom', default=None, description='(OUT, THROUGH) the participants of this event it was made from, by key, instead of what its role says: the slices of two brains cut at once, the pups of an occurrence')

    @_signature_only
    def __init__(self, *, role: 'str', amount: 'AmountInput | None'=None, entity: 'IDCoercible | None'=None, parameters: 'Any | None'=None, kind: 'IDCoercible | None'=None, kind_key: 'str | None'=None, name: 'str | None'=None, part_of: 'IDCoercible | None'=None, reference: 'str | None'=None, key: 'str | None'=None, made_from: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PersonIdentifierInput(BaseModel):
    """A number naming a person in a register"""
    issuer: str
    value: str
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasePlateNominalInput(BaseModel):
    """What PHASE_PLATE is sold as. Published for codegen; the wire type is the flat NominalInput"""
    retardance: float | None = Field(default=None, description="Retardance in waves: a waveplate's, or a phase ring's")
    vortex_charge: int | None = Field(validation_alias=AliasChoices('vortex_charge', 'vortexCharge'), serialization_alias='vortexCharge', default=None, description='Turns of phase a vortex plate adds around the axis: 1 makes a doughnut beam')
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasorCalibrationInput(BaseModel):
    """Input type for an instrument-response correction: the phase offset and modulation factor taking a raw phasor to a calibrated one"""
    axis: str = Field(description='The axis the correction applies to')
    harmonic: int | None = Field(default=None, description='The harmonic the correction applies at')
    phase_offset: float | None = Field(validation_alias=AliasChoices('phase_offset', 'phaseOffset'), serialization_alias='phaseOffset', default=None, description='The phase correction in radians')
    modulation_factor: float | None = Field(validation_alias=AliasChoices('modulation_factor', 'modulationFactor'), serialization_alias='modulationFactor', default=None, description='The modulation correction')
    reference: str | None = Field(default=None, description='What the correction was measured against')
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasorCursorInput(RGBAColorInputTrait, BaseModel):
    """A region of phasor space, and the color the pixels falling inside it are painted. A color rule on the image, not a plot widget"""
    kind: PhasorCursorKind | None = None
    g: float | None = None
    s: float | None = None
    radius: float | None = None
    points: tuple[tuple[float, ...], ...] | None = None
    color: tuple[int, ...] | None = None
    label: str | None = None
    visible: bool | None = None

    @_signature_only
    def __init__(self, *, kind: 'PhasorCursorKind | None'=None, g: 'float | None'=None, s: 'float | None'=None, radius: 'float | None'=None, points: 'Iterable[Iterable[float]] | None'=None, color: 'Iterable[int] | None'=None, label: 'str | None'=None, visible: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasorHistogramInput(BaseModel):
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

class PhasorTransferInput(BaseModel):
    """How a phasor becomes the pixel's color: the transfer function of a phasor source"""
    mode: PhasorColorMode | None = None
    min: GenericQuantity | None = None
    max: GenericQuantity | None = None
    colormap: ColorMap | None = None
    weight_by_intensity: bool | None = Field(validation_alias=AliasChoices('weight_by_intensity', 'weightByIntensity'), serialization_alias='weightByIntensity', default=None)
    intensity: 'TransferFunctionInput | None' = None
    cursors: tuple[PhasorCursorInput, ...] | None = None

    @_signature_only
    def __init__(self, *, mode: 'PhasorColorMode | None'=None, min: 'GenericQuantityCoercible | None'=None, max: 'GenericQuantityCoercible | None'=None, colormap: 'ColorMap | None'=None, weight_by_intensity: 'bool | None'=None, intensity: 'TransferFunctionInput | None'=None, cursors: 'Iterable[PhasorCursorInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhysicalAxisInput(BaseModel):
    """Input type for one axis of a unit-carrying coordinate system: its name, its semantic kind and its physical unit"""
    name: str
    type: AxisType
    unit: Unit | None = None
    metric_group: str | None = Field(validation_alias=AliasChoices('metric_group', 'metricGroup'), serialization_alias='metricGroup', default=None)
    long_name: str | None = Field(validation_alias=AliasChoices('long_name', 'longName'), serialization_alias='longName', default=None)
    description: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class PieceInput(BaseModel):
    """One part of the dataset, and what a setting was there"""
    where: tuple['SliceInput', ...] = Field(description="Which of the dataset's positions, along each axis it names. `stop` is excluded")
    value: AxisValueInput = Field(description='What it was there: any kind but PIECES. A LINEAR or a LIST counts through the part')

    @_signature_only
    def __init__(self, *, where: 'Iterable[SliceInput]', value: 'AxisValueInput | PlainValue') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PinProjectInput(BaseModel):
    """Pin a project to your home, or unpin it"""
    id: ID
    pin: bool = Field(description='True to pin, false to unpin')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', pin: 'bool') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PinSceneSnapshotInput(BaseModel):
    """Input for pinning or unpinning a lens snapshot for quick access"""
    id: ID = Field(description='The ID of the snapshot to pin or unpin')
    pin: bool = Field(description='True to pin, false to unpin')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', pin: 'bool') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PlannedEventFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    id: ID | None = None
    series: str | None = None
    and_: 'PlannedEventFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'PlannedEventFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'PlannedEventFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    from_: datetime | None = Field(default=None, description='Only plans still running at or after this time')
    to: datetime | None = Field(default=None, description='Only plans starting before this time')
    status: tuple[PlanStatus, ...] | None = Field(default=None, description='Only plans in these states')
    category: tuple[EventCategory, ...] | None = Field(default=None, description='Only plans of these categories')
    assignees: tuple[ID, ...] | None = Field(default=None, description='Only plans assigned to these users')
    setups: tuple[ID, ...] | None = Field(default=None, description='Only plans booked on these setups')
    projects: tuple[ID, ...] | None = Field(default=None, description='Only plans of these projects')
    protocols: tuple[ID, ...] | None = Field(default=None, description='Only plans following these protocols')
    needs_setup: bool | None = Field(validation_alias=AliasChoices('needs_setup', 'needsSetup'), serialization_alias='needsSetup', default=None, description='true: only plans still to book a setup for (open, its protocol runs on a setup, none booked); false: the others')
    entities: tuple[ID, ...] | None = Field(default=None, description='Only plans involving one of these entities')
    overdue: bool | None = Field(default=None, description='true: only plans still to do whose time is past; false: the others')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, id: 'IDCoercible | None'=None, series: 'str | None'=None, and_: 'PlannedEventFilter | None'=None, or_: 'PlannedEventFilter | None'=None, not_: 'PlannedEventFilter | None'=None, distinct: 'bool | None'=None, from_: 'datetime | None'=None, to: 'datetime | None'=None, status: 'Iterable[PlanStatus] | None'=None, category: 'Iterable[EventCategory] | None'=None, assignees: 'Iterable[IDCoercible] | None'=None, setups: 'Iterable[IDCoercible] | None'=None, projects: 'Iterable[IDCoercible] | None'=None, protocols: 'Iterable[IDCoercible] | None'=None, needs_setup: 'bool | None'=None, entities: 'Iterable[IDCoercible] | None'=None, overdue: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PlannedParticipantInput(BaseModel):
    """Who or what a plan will involve: an entity that exists, or `count` of a kind still to be made"""
    role: str = Field(description="Its role in the protocol; a planned measurement's targets: `target`")
    entity: ID | None = None
    kind: ID | None = None
    count: Annotated[int | None, GraphQLDefault('1')] = None
    'Default: 1'

    @_signature_only
    def __init__(self, *, role: 'str', entity: 'IDCoercible | None'=None, kind: 'IDCoercible | None'=None, count: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class Pose3DInput(BaseModel):
    """A frame placed in its parent's: position in mm, then XYZ Euler angles in degrees. An element's frame has its origin at its first surface's vertex (its centre without one) and light leaving along +z."""
    position: 'Vec3Input | None' = None
    orientation: EulerInput | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class ProjectBlindInput(BaseModel):
    """Users to keep blind to a project's groups, or (unblinding, none named) everyone"""
    project: ID
    subs: tuple[ID, ...] | None = None

    @_signature_only
    def __init__(self, *, project: 'IDCoercible', subs: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ProjectFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    pinned: bool | None = Field(default=None, description='Filter by whether the current user has pinned the item')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'ProjectFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'ProjectFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'ProjectFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    archived: bool | None = Field(default=None, description='Archived projects (true) or active ones (false). Lists leave archived ones out unless asked')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    entity: ID | None = Field(default=None, description='Only projects holding this entity: as a member, or through what it is part of')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, pinned: 'bool | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'ProjectFilter | None'=None, or_: 'ProjectFilter | None'=None, not_: 'ProjectFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, archived: 'bool | None'=None, search: 'str | None'=None, entity: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ProjectGroupInput(BaseModel):
    """A group: the subjects a recorded event sorts into it"""
    key: str
    label: str | None = None
    slot: str | None = Field(default=None, description='The slot whose members it sorts; the first if unset')
    rule: EventRuleInput
    model_config = ConfigDict(frozen=True, extra='forbid')

class ProjectMembersInput(BaseModel):
    """Entities to add to a project, or take out of it"""
    project: ID
    entities: tuple[ID, ...]

    @_signature_only
    def __init__(self, *, project: 'IDCoercible', entities: 'Iterable[IDCoercible]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ProjectSlotInput(BaseModel):
    """A slot: which kinds go in and how many; `include` brings in whom a rule picks"""
    key: str
    label: str | None = None
    kinds: tuple[ID, ...] | None = Field(default=None, description='The kinds (their ids) that go in; with `categories` empty, any')
    categories: tuple[KindCategory, ...] | None = None
    min: Annotated[int | None, GraphQLDefault('0')] = None
    'Default: 0'
    max: int | None = None
    include: EventRuleInput | None = None

    @_signature_only
    def __init__(self, *, key: 'str', label: 'str | None'=None, kinds: 'Iterable[IDCoercible] | None'=None, categories: 'Iterable[KindCategory] | None'=None, min: 'int | None'=None, max: 'int | None'=None, include: 'EventRuleInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ProtocolFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'ProtocolFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'ProtocolFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'ProtocolFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    uses: KindCategory | None = Field(default=None, description='Only protocols with a role admitting kinds of this category (REAGENT: those using reagents)')
    kind: ID | None = Field(default=None, description='Only protocols whose current version has a role naming this kind ("Used in" on a kind\'s page); the implicit `applied` role names none')
    playable_by: ID | None = Field(validation_alias=AliasChoices('playable_by', 'playableBy'), serialization_alias='playableBy', default=None, description='Only protocols this entity can take part in: a declared role (IN or THROUGH) admits its kind; the implicit `applied` role counts for REAGENT kinds')
    runs_on: ID | None = Field(validation_alias=AliasChoices('runs_on', 'runsOn'), serialization_alias='runsOn', default=None, description='Only protocols this setup meets the setup need of: named in it, or of a category it names (case-insensitive), or any setup')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'ProtocolFilter | None'=None, or_: 'ProtocolFilter | None'=None, not_: 'ProtocolFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, search: 'str | None'=None, uses: 'KindCategory | None'=None, kind: 'IDCoercible | None'=None, playable_by: 'IDCoercible | None'=None, runs_on: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RawAxisInput(BaseModel):
    """An axis of what was read, of which the dataset only has what was calculated from it: the lines of an MR scan, the stripes of a SIM, the detector elements of an Airyscan"""
    name: str = Field(description="What it is called, e.g. 'ky'. Not like an axis of the dataset: what was read is not what was calculated from it, and has another size")
    becomes: tuple[str, ...] = Field(description="The axes of the dataset that came of it: ['y'] for a line of an MR scan, ['y', 'x'] for a SIM's stripe angle")
    size: int | None = Field(default=None, description='How many were really read. Left out: nobody said; loops can run over it, but values cannot follow it')
    by: ReconstructedBy | None = Field(default=None, description='How they came of it. Left out: nobody said')
    center_index: int | None = Field(validation_alias=AliasChoices('center_index', 'centerIndex'), serialization_alias='centerIndex', default=None, description='Which turn read the middle of the frequencies, counted from 0. The middle decides the contrast: the time from the excitation to it is what a header calls TE')
    reversed: bool | None = Field(default=None, description='Whether it was read against the axis it became: the direction distortions go')
    oversampling: float | None = Field(default=None, description='How many times more was read than the dataset shows, e.g. 2')
    acceleration: float | None = Field(default=None, description='Every how many-th was read, the others filled in from several coils, e.g. 2')
    reference_lines: int | None = Field(validation_alias=AliasChoices('reference_lines', 'referenceLines'), serialization_alias='referenceLines', default=None, description='How many were read in full to know how to fill in the others')
    fraction: float | None = Field(default=None, description='Which part was read, the rest filled in by symmetry, e.g. 0.75 for 6/8')

    @_signature_only
    def __init__(self, *, name: 'str', becomes: 'Iterable[str]', size: 'int | None'=None, by: 'ReconstructedBy | None'=None, center_index: 'int | None'=None, reversed: 'bool | None'=None, oversampling: 'float | None'=None, acceleration: 'float | None'=None, reference_lines: 'int | None'=None, fraction: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReadoutDraftInput(BaseModel):
    """Readout rules nobody saved, to read before saving: its rows (a slot's members, down `path`) and its measures"""
    slot: str | None = None
    measures: tuple['ReadoutMeasureInput', ...]
    path: 'ReadoutPathInput | None' = None
    computed_only: Annotated[bool | None, GraphQLDefault('False')] = Field(validation_alias=AliasChoices('computed_only', 'computedOnly'), serialization_alias='computedOnly', default=None, description='Leave out every value, table and mark a person judged or that was made from something judged, however far up. The cells and rows say how many were')
    'Leave out every value, table and mark a person judged or that was made from something judged, however far up. The cells and rows say how many were\nDefault: False'

    @_signature_only
    def __init__(self, *, slot: 'str | None'=None, measures: 'Iterable[ReadoutMeasureInput]', path: 'ReadoutPathInput | None'=None, computed_only: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReadoutMeasureInput(BaseModel):
    """One measure of a readout: what it reads, on which feature, and how it makes one value"""
    key: str = Field(description='Its column: `ais_length`')
    label: str | None = None
    description: str | None = None
    feature: Annotated[str | None, GraphQLDefault('general')] = Field(default=None, description="The feature of the row's entity it reads: `ais`")
    "The feature of the row's entity it reads: `ais`\nDefault: general"
    source: ReadoutSource = Field(description="SCALAR: scalars of `source_key` about the feature (or derived from a shape that is it); ATTRIBUTE: the entity's attribute `source_key`; MARKS: how many places are it; TABLE: column `source_key` of the table the rows' path ends at")
    source_key: str | None = Field(validation_alias=AliasChoices('source_key', 'sourceKey'), serialization_alias='sourceKey', default=None, description="The scalars' key (`ais_suite/ais_length`), the attribute's, or (TABLE) the column's name as the table spells it")
    accepts: tuple['ReadoutScalarVariantInput', ...] | None = Field(default=None, description='(SCALAR) Instead of `sourceKey`: every variant the column reads, converted to its `unit`. The first names it')
    protocol: ID | None = Field(default=None, description='Only data recorded by a measurement following this protocol')
    unit: str | None = Field(default=None, description="The unit to give it in; the first value's when none")
    aggregate: Annotated[ReadoutAggregate | None, GraphQLDefault('ONLY')] = Field(default=None, description='How many values make one: ONLY refuses more than one, LATEST takes the newest, MEAN…')
    'How many values make one: ONLY refuses more than one, LATEST takes the newest, MEAN…\nDefault: ONLY'
    range: 'ReadoutRangeInput | None' = None
    within: Annotated[ReadoutWithin | None, GraphQLDefault('SELF')] = Field(default=None, description="SELF: the row's own feature; INSIDE: places inside the data the row is of, of `kind`'s `feature` (an AIS on an image of the sample)")
    "SELF: the row's own feature; INSIDE: places inside the data the row is of, of `kind`'s `feature` (an AIS on an image of the sample)\nDefault: SELF"
    kind: ID | None = Field(default=None, description="Within INSIDE: the kind whose feature the places are (an AIS is a Neuron's)")
    path: 'ReadoutPathInput | None' = Field(default=None, description="(SCALAR, TABLE) Where its value lies: from the data measuring its feature, down these steps (the feature and protocol are the path's). A TABLE column without one, or down the rows' own path, reads the rows' table row by row")

    @_signature_only
    def __init__(self, *, key: 'str', label: 'str | None'=None, description: 'str | None'=None, feature: 'str | None'=None, source: 'ReadoutSource', source_key: 'str | None'=None, accepts: 'Iterable[ReadoutScalarVariantInput] | None'=None, protocol: 'IDCoercible | None'=None, unit: 'str | None'=None, aggregate: 'ReadoutAggregate | None'=None, range: 'ReadoutRangeInput | NumberRange | None'=None, within: 'ReadoutWithin | None'=None, kind: 'IDCoercible | None'=None, path: 'ReadoutPathInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReadoutPathInput(BaseModel):
    """A readout's rows as a path: from the data that MEASURES each member's `feature`, down its lineage step by step (the lineage page's steps), to the table TABLE columns read -- a step's match, or the table a matched mask's labels key"""
    feature: Annotated[str | None, GraphQLDefault('general')] = Field(default=None, description="The member's feature whose measured data the path starts at")
    "The member's feature whose measured data the path starts at\nDefault: general"
    protocol: ID | None = Field(default=None, description='Only data recorded by a measurement following this protocol')
    steps: Annotated[tuple[LineageStepInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    pick: Annotated[ReadoutPick | None, GraphQLDefault('ONLY')] = Field(default=None, description='Which table when the path ends at several: ONLY warns and reads none')
    'Which table when the path ends at several: ONLY warns and reads none\nDefault: ONLY'

    @_signature_only
    def __init__(self, *, feature: 'str | None'=None, protocol: 'IDCoercible | None'=None, steps: 'Iterable[LineageStepInput] | None'=None, pick: 'ReadoutPick | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReadoutRangeInput(RangeInputTrait, BaseModel):
    """A measure's plausible range: a value outside it is warned of, not dropped"""
    min: float | None = None
    max: float | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReadoutScalarVariantInput(BaseModel):
    """One scalar variant a SCALAR column accepts: its key, and optionally only one origin, person or app"""
    key: str = Field(description="The scalars' key: `ais_suite/n_clusters`, `org/cluster_count`")
    origin: Origin | None = Field(default=None, description='Only COMPUTED or only JUDGED scalars')
    creator: ID | None = Field(default=None, description='Only scalars this user recorded')
    app: str | None = Field(default=None, description='Only scalars recorded through this app (its identifier)')

    @_signature_only
    def __init__(self, *, key: 'str', origin: 'Origin | None'=None, creator: 'IDCoercible | None'=None, app: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RecordEventInput(BaseModel):
    """One thing that happened: a procedure (`protocol`, `participants`), a measurement (`measured`), or an occurrence (`name`, `participants`)"""
    category: Annotated[EventCategory | None, GraphQLDefault('PROCEDURE')] = Field(default=None, description='PROCEDURE (default), MEASUREMENT or OCCURRENCE')
    'PROCEDURE (default), MEASUREMENT or OCCURRENCE\nDefault: PROCEDURE'
    protocol: ID | None = Field(default=None, description='The recipe it followed: required for a procedure, refused for an occurrence; `parameters` are checked against it')
    name: str | None = Field(default=None, description="What it was: Head CT, Death (required for an occurrence; else its protocol's name)")
    start: datetime | None = Field(default=None, description="When it began; left out, a measurement spans its data's acquisition windows, anything else is unknown")
    end: datetime | None = None
    parameters: Any | None = None
    participants: tuple[ParticipantInput, ...] | None = Field(default=None, description="Who took part (never in a measurement). An occurrence's participants name their own roles: OUT when new (a litter), else THROUGH; what it brought out is made from what went through it unless `madeFrom` says otherwise")
    measured: tuple[MeasuredInput, ...] | None = Field(default=None, description='(MEASUREMENT) The data it acquired, and of what')
    note: str | None = None
    plan: ID | None = Field(default=None, description='The plan it does: linked, set DONE, and the plans after it moved to its time')
    setup: ID | None = Field(default=None, description="The machine it happened on (a setup). Left out, a measurement takes the one its data's instrument is a revision of; another is refused")

    @_signature_only
    def __init__(self, *, category: 'EventCategory | None'=None, protocol: 'IDCoercible | None'=None, name: 'str | None'=None, start: 'datetime | None'=None, end: 'datetime | None'=None, parameters: 'Any | None'=None, participants: 'Iterable[ParticipantInput] | None'=None, measured: 'Iterable[MeasuredInput] | None'=None, note: 'str | None'=None, plan: 'IDCoercible | None'=None, setup: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RecordReadoutExportInput(BaseModel):
    """Say a table is what a readout read: the version, and how many members. Refused to anyone blind to its project"""
    readout: ID = Field(description='The readout version it read')
    table: ID = Field(description='The table it wrote')
    rows: int = Field(description='How many members it read')

    @_signature_only
    def __init__(self, *, readout: 'IDCoercible', table: 'IDCoercible', rows: 'int') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RecordStockCheckInput(BaseModel):
    """What someone found of a counted entity: later uses draw from it"""
    entity: ID
    amount: AmountInput
    at: datetime | None = Field(default=None, description='When it was looked at; unset, now')
    note: str | None = None

    @_signature_only
    def __init__(self, *, entity: 'IDCoercible', amount: 'AmountInput', at: 'datetime | None'=None, note: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
RecordedWithInput = Annotated[CtInstrumentInput | EmInstrumentInput | LightPathInstrumentInput | MrInstrumentInput | RigInstrumentInput, Field(discriminator='kind')]
RecordingBlockInput = Annotated[BlockInput | HoldInput | LoopInput | ReadInput | ReconstructionInput | RoutineInput, Field(discriminator='kind')]

class RefreshUploadInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')

class RegionInput(BaseModel):
    """A boundary in a coordinate system: an area annotation, or one label of a label mask"""
    annotation: ID | None = None
    mask: ID | None = None
    label: int | None = None

    @_signature_only
    def __init__(self, *, annotation: 'IDCoercible | None'=None, mask: 'IDCoercible | None'=None, label: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RegistrationPathInput(BaseModel):
    """A source (dataset, table dataset, mesh collection, or coordinate system) to register into a shared space, plus the edge that places it. The edge points from the source's own coordinate system to the shared space; the transform is validated exactly as createTransformation validates one"""
    dataset: ID | None = None
    table_dataset: ID | None = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset', default=None)
    mesh_collection: ID | None = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection', default=None)
    annotation_collection: ID | None = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection', default=None)
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None)
    transform: 'TransformInput | None' = None
    name: str | None = None
    validity: PlacementValidity | None = None

    @_signature_only
    def __init__(self, *, dataset: 'IDCoercible | None'=None, table_dataset: 'IDCoercible | None'=None, mesh_collection: 'IDCoercible | None'=None, annotation_collection: 'IDCoercible | None'=None, coordinate_system: 'IDCoercible | None'=None, transform: 'TransformInput | None'=None, name: 'str | None'=None, validity: 'PlacementValidity | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RelatesInput(BaseModel):
    """Every one of a kind relates to a kind, by a relation type"""
    relation: ID = Field(description='The relation type')
    target: ID = Field(description='The kind every one relates to: a Purkinje cell projects to the deep cerebellar nuclei')

    @_signature_only
    def __init__(self, *, relation: 'IDCoercible', target: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RemoveAtlasVolumeInput(BaseModel):
    """Remove a volume from its atlas; the dataset stays"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReorderLayersInput(BaseModel):
    """Input for restacking a scene: its layers in their new back-to-front order"""
    scene: ID = Field(description='The ID of the scene whose layers to reorder')
    layers: tuple[ID, ...] = Field(description='Every layer of the scene, once each, back to front')

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', layers: 'Iterable[IDCoercible]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestBigFileAccessInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestBigFileUploadInput(BaseModel):
    """No documentation"""
    original_file_name: str = Field(validation_alias=AliasChoices('original_file_name', 'originalFileName'), serialization_alias='originalFileName')
    file_size: ByteCount = Field(validation_alias=AliasChoices('file_size', 'fileSize'), serialization_alias='fileSize')
    content_type: str | None = Field(validation_alias=AliasChoices('content_type', 'contentType'), serialization_alias='contentType', default=None)

    @_signature_only
    def __init__(self, *, original_file_name: 'str', file_size: 'ByteCountCoercible', content_type: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestFabriksAccessInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestKonnektionAccessInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestKulisseAccessInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestKulisseUploadInput(BaseModel):
    """No documentation"""
    original_file_name: str = Field(validation_alias=AliasChoices('original_file_name', 'originalFileName'), serialization_alias='originalFileName')
    file_size: ByteCount = Field(validation_alias=AliasChoices('file_size', 'fileSize'), serialization_alias='fileSize')

    @_signature_only
    def __init__(self, *, original_file_name: 'str', file_size: 'ByteCountCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestMediaAccessInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestMediaUploadInput(BaseModel):
    """No documentation"""
    original_file_name: str = Field(validation_alias=AliasChoices('original_file_name', 'originalFileName'), serialization_alias='originalFileName')
    file_size: ByteCount = Field(validation_alias=AliasChoices('file_size', 'fileSize'), serialization_alias='fileSize')
    content_type: str | None = Field(validation_alias=AliasChoices('content_type', 'contentType'), serialization_alias='contentType', default=None)

    @_signature_only
    def __init__(self, *, original_file_name: 'str', file_size: 'ByteCountCoercible', content_type: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestParquetAccessInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestParquetUploadInput(BaseModel):
    """No documentation"""
    content_type: str | None = Field(validation_alias=AliasChoices('content_type', 'contentType'), serialization_alias='contentType', default=None)
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestZarrAccessInput(BaseModel):
    """No documentation"""
    store_id: str = Field(validation_alias=AliasChoices('store_id', 'storeId'), serialization_alias='storeId')
    model_config = ConfigDict(frozen=True, extra='forbid')

class RequestZarrUploadInput(BaseModel):
    """No documentation"""
    shape: tuple[int, ...] | None = None
    chunks: tuple[int, ...] | None = None
    version: str | None = None

    @_signature_only
    def __init__(self, *, shape: 'Iterable[int] | None'=None, chunks: 'Iterable[int] | None'=None, version: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ResolveCommentInput(BaseModel):
    """Resolve a comment, or reopen it"""
    id: ID
    resolved: Annotated[bool | None, GraphQLDefault('True')] = None
    'Default: True'

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', resolved: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RevertInput(BaseModel):
    """Input for reverting a folder to a previous history revision"""
    id: ID = Field(description='The ID of the folder to revert')
    history_id: ID = Field(validation_alias=AliasChoices('history_id', 'historyId'), serialization_alias='historyId', description='The ID of the provenance history entry to revert the folder to')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', history_id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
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

class RigStateInput(BaseModel):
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

class RoleInput(BaseModel):
    """A role events fill: what goes in (IN), what goes through and carries on (THROUGH) or comes out (OUT), of which kinds, how many, and (OUT, THROUGH) made from which roles"""
    key: str
    direction: RoleDirection | None = None
    kinds: tuple[ID, ...] | None = None
    categories: tuple[KindCategory, ...] | None = None
    tags: tuple[str, ...] | None = None
    min: Annotated[int | None, GraphQLDefault('0')] = None
    'Default: 0'
    max: int | None = None
    parameters: tuple[ParameterInput, ...] | None = None
    made_from: tuple[str, ...] | None = Field(validation_alias=AliasChoices('made_from', 'madeFrom'), serialization_alias='madeFrom', default=None)

    @_signature_only
    def __init__(self, *, key: 'str', direction: 'RoleDirection | None'=None, kinds: 'Iterable[IDCoercible] | None'=None, categories: 'Iterable[KindCategory] | None'=None, tags: 'Iterable[str] | None'=None, min: 'int | None'=None, max: 'int | None'=None, parameters: 'Iterable[ParameterInput] | None'=None, made_from: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RootFilter(BaseModel):
    """What narrows `roots`. A field left out does not narrow"""
    owner: ID | None = Field(default=None, description='Only what this user created, by their subject ID. Kinds that record no creator drop out')
    collaboration: ID | None = Field(default=None, description='Only what is in this collaboration, by its key: put in, or part of what was -- what `inCollaboration` lists. A file counts when it, or a series converted out of it, is in it')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Only what was created at or after this moment')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Only what was created at or before this moment')
    acquired_after: datetime | None = Field(validation_alias=AliasChoices('acquired_after', 'acquiredAfter'), serialization_alias='acquiredAfter', default=None, description='Only what was acquired, at least in part, at or after this moment -- the same overlap as `ArrayDatasetFilter.acquiredAfter`. A file is judged by the series converted out of it; kinds with no acquisition time drop out')
    acquired_before: datetime | None = Field(validation_alias=AliasChoices('acquired_before', 'acquiredBefore'), serialization_alias='acquiredBefore', default=None, description='Only what was acquired, at least in part, at or before this moment -- the same overlap as `ArrayDatasetFilter.acquiredBefore`. A file is judged by the series converted out of it; kinds with no acquisition time drop out')
    search: str | None = Field(default=None, description='Only what is named with this text, anywhere in the name, ignoring case, or (array and table datasets) whose name and description mean something close to it. A file also matches by the name of a series converted out of it. An unnamed mesh or network collection never matches. Ranked instead of newest first: an exact match, then a prefix, then other textual matches by trigram similarity, then by meaning')
    app: str | None = Field(default=None, description="Only what was made with this app (its identifier, e.g. 'openuc'): through one of its clients, by a task or not, as the creation's provenance record names it -- the app `lineage` names on a node")
    derived: tuple[LineageStepInput, ...] | None = Field(default=None, description='Only roots something was made from along these steps, in order: what `derivedLineage` would find from the root, walked 8 hops deep. Each root is walked until its first match, so a selective path over many roots costs a walk per root')
    spec: tuple[ArrayDatasetSpec, ...] | None = Field(default=None, description='Only data satisfying every one of these specs, as `ArrayDatasetFilter.spec` reads them, e.g. [VOLUME, TIMESERIES]. A file is judged by the series converted out of it, and matches only when one series meets both this and the acquisition window; kinds that are not array data drop out')
    axes: tuple[AxisConstraintInput, ...] | None = Field(default=None, description='Only array data whose axes match every one of these, as `ArrayDatasetFilter.axes` reads them: [{type: SPACE, size: {gte: 512}, count: {gte: 2}}]. A file is judged by the series converted out of it, as for `spec`; kinds that are not array data drop out')

    @_signature_only
    def __init__(self, *, owner: 'IDCoercible | None'=None, collaboration: 'IDCoercible | None'=None, created_after: 'datetime | None'=None, created_before: 'datetime | None'=None, acquired_after: 'datetime | None'=None, acquired_before: 'datetime | None'=None, search: 'str | None'=None, app: 'str | None'=None, derived: 'Iterable[LineageStepInput] | None'=None, spec: 'Iterable[ArrayDatasetSpec] | None'=None, axes: 'Iterable[AxisConstraintInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RotationConfigInput(BaseModel):
    """What POLARIZER was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    angle: Angle | None = Field(default=None, description="Rotation of a polarizer or waveplate, or of a modulator's stripes")

    @_signature_only
    def __init__(self, *, angle: 'AngleCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RuleConditionInput(BaseModel):
    """A value an event rule needs, on the event or on the participant"""
    parameter: str
    equals: Any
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

class ScalarDatasetFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    created_through_task: str | None = Field(validation_alias=AliasChoices('created_through_task', 'createdThroughTask'), serialization_alias='createdThroughTask', default=None, description='Filter by the rekuest task id the item was created through')
    created_through: ID | None = Field(validation_alias=AliasChoices('created_through', 'createdThrough'), serialization_alias='createdThrough', default=None, description='Filter by the database ID of the task the item was created through (the `createdThrough { id }` field)')
    assigned_by: ID | None = Field(validation_alias=AliasChoices('assigned_by', 'assignedBy'), serialization_alias='assignedBy', default=None, description='Filter by the sub of the user that assigned the creating task')
    created_through_by: ID | None = Field(validation_alias=AliasChoices('created_through_by', 'createdThroughBy'), serialization_alias='createdThroughBy', default=None, description='Filter by the database ID of the user that assigned the creating task (the `createdThroughBy { id }` field)')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    key: 'StrFilterLookup | None' = None
    code: 'StrFilterLookup | None' = None
    and_: 'ScalarDatasetFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'ScalarDatasetFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'ScalarDatasetFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    current: bool | None = Field(default=None, description='Only the heads: scalars no correction supersedes (default: every scalar)')
    origin: Origin | None = Field(default=None, description='Only scalars a person judged (JUDGED: `judgedFrom`) or not (COMPUTED)')
    derived_from: 'ScalarSourceInput | None' = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None, description='The scalars computed from this node, one hop: their edge lands in one of its spaces, or names the shape')
    measured_from: MeasuredFromInput | None = Field(validation_alias=AliasChoices('measured_from', 'measuredFrom'), serialization_alias='measuredFrom', default=None, description='The scalars measured from this data (its MEASURED derivation edges), and by default from what was made from it')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, search: 'str | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, created_through_task: 'str | None'=None, created_through: 'IDCoercible | None'=None, assigned_by: 'IDCoercible | None'=None, created_through_by: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, key: 'StrFilterLookup | None'=None, code: 'StrFilterLookup | None'=None, and_: 'ScalarDatasetFilter | None'=None, or_: 'ScalarDatasetFilter | None'=None, not_: 'ScalarDatasetFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, current: 'bool | None'=None, origin: 'Origin | None'=None, derived_from: 'ScalarSourceInput | None'=None, measured_from: 'MeasuredFromInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScalarInput(BaseModel):
    """One value: a quantity (magnitude and unit) or a code, exactly one, and what it was computed from"""
    key: str
    magnitude: float | None = None
    unit: str | None = None
    code: str | None = None
    name: str | None = None
    supersedes: ID | None = None
    derived_from: tuple[DerivedFromInput, ...] | None = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    judged_from: tuple[DerivedFromInput, ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)

    @_signature_only
    def __init__(self, *, key: 'str', magnitude: 'float | None'=None, unit: 'str | None'=None, code: 'str | None'=None, name: 'str | None'=None, supersedes: 'IDCoercible | None'=None, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScalarSourceInput(BaseModel):
    """A lineage node: what a scalar was derived from"""
    kind: str = Field(description='Its lineage kind: dataset, tabledataset, sparsedataset, meshcollection, networkcollection, annotationcollection, fixture or annotation')
    id: ID = Field(description='Its ID')

    @_signature_only
    def __init__(self, *, kind: 'str', id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScaleInput(BaseModel):
    """Input type for one pyramid level: the array backing it, how it was downsampled, and -- from a writer that knows -- where it sits in level 0's grid. Without `scale` and `translation` the level is read as a resize covering all of level 0"""
    level: int
    array: ArrayLike = Field(description='The array-like object to create the image from')
    scale_method: ScaleMethod | None = Field(validation_alias=AliasChoices('scale_method', 'scaleMethod'), serialization_alias='scaleMethod', default=None)
    scale: tuple[float, ...] | None = Field(default=None, description="This level's absolute scale per axis, in array order: level voxel i sits at scale * i + translation in level-0 voxels. Stated with `translation` or not at all. Checked against the shapes -- the level must hold floor or ceil of level 0's extent over the scale -- and needed whenever the shapes alone mislead: trimmed halvings (36 -> 18 -> 9 -> 4 is 8, not 36/4) and strides. Omitted, the level is read as a resize: scale shape_0 / shape_level, translation (scale - 1) / 2. A categorical axis takes 1")
    translation: tuple[float, ...] | None = Field(default=None, description="This level's offset per axis, in level-0 voxels and array order: where its voxel 0's centre sits. 0 for a stride (`[::2]` keeps voxel 0); (scale - 1) / 2 for a block reduction (a mean or max of 2 voxels is centred at 0.5). Stated with `scale` or not at all. A categorical axis takes 0")

    @_signature_only
    def __init__(self, *, level: 'int', array: 'ArrayCoercible', scale_method: 'ScaleMethod | None'=None, scale: 'Iterable[float] | None'=None, translation: 'Iterable[float] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScanStateInput(BaseModel):
    """How a point scanner swept"""
    dwell_time: Duration | None = Field(validation_alias=AliasChoices('dwell_time', 'dwellTime'), serialization_alias='dwellTime', default=None)
    zoom: float | None = None
    averaging: int | None = None
    bidirectional: bool | None = None

    @_signature_only
    def __init__(self, *, dwell_time: 'DurationCoercible | None'=None, zoom: 'float | None'=None, averaging: 'int | None'=None, bidirectional: 'bool | None'=None) -> None:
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

class ScenePolicyInput(BaseModel):
    """The policy createSceneFromCoordinateSystem follows: at most `nchildren` sources, materialized from what lives in or is registered into the space, filtered by source kind and drawn by the recipe in `kind`. A source may become several layers -- a multi-channel image becomes one layer per channel"""
    nchildren: Annotated[int | None, GraphQLDefault('8')] = None
    'Default: 8'
    transform_tables: Annotated[bool | None, GraphQLDefault('False')] = Field(validation_alias=AliasChoices('transform_tables', 'transformTables'), serialization_alias='transformTables', default=None)
    'Default: False'
    include_meshes: Annotated[bool | None, GraphQLDefault('True')] = Field(validation_alias=AliasChoices('include_meshes', 'includeMeshes'), serialization_alias='includeMeshes', default=None)
    'Default: True'
    include_networks: Annotated[bool | None, GraphQLDefault('True')] = Field(validation_alias=AliasChoices('include_networks', 'includeNetworks'), serialization_alias='includeNetworks', default=None)
    'Default: True'
    skip_unplaceable: Annotated[bool | None, GraphQLDefault('False')] = Field(validation_alias=AliasChoices('skip_unplaceable', 'skipUnplaceable'), serialization_alias='skipUnplaceable', default=None)
    'Default: False'
    kind: BootstrapLayerKind | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class SceneSnapshotFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    pinned: bool | None = Field(default=None, description='Filter by whether the current user has pinned the item')
    created_through_task: str | None = Field(validation_alias=AliasChoices('created_through_task', 'createdThroughTask'), serialization_alias='createdThroughTask', default=None, description='Filter by the rekuest task id the item was created through')
    created_through: ID | None = Field(validation_alias=AliasChoices('created_through', 'createdThrough'), serialization_alias='createdThrough', default=None, description='Filter by the database ID of the task the item was created through (the `createdThrough { id }` field)')
    assigned_by: ID | None = Field(validation_alias=AliasChoices('assigned_by', 'assignedBy'), serialization_alias='assignedBy', default=None, description='Filter by the sub of the user that assigned the creating task')
    created_through_by: ID | None = Field(validation_alias=AliasChoices('created_through_by', 'createdThroughBy'), serialization_alias='createdThroughBy', default=None, description='Filter by the database ID of the user that assigned the creating task (the `createdThroughBy { id }` field)')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: 'StrFilterLookup | None' = None
    and_: 'SceneSnapshotFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'SceneSnapshotFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'SceneSnapshotFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    scene: ID | None = Field(default=None, description='Filter by the scene this snapshot is a picture of')
    scenes: tuple[ID, ...] | None = Field(default=None, description='Filter by a list of scenes (fetch the tiles for a set of scenes in one query, the way a picker does)')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, search: 'str | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, pinned: 'bool | None'=None, created_through_task: 'str | None'=None, created_through: 'IDCoercible | None'=None, assigned_by: 'IDCoercible | None'=None, created_through_by: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, and_: 'SceneSnapshotFilter | None'=None, or_: 'SceneSnapshotFilter | None'=None, not_: 'SceneSnapshotFilter | None'=None, distinct: 'bool | None'=None, scene: 'IDCoercible | None'=None, scenes: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SceneSnapshotInput(BaseModel):
    """Input for creating a snapshot (a pre-rendered picture) of a scene from an already-uploaded media file"""
    file: ImageFileLike = Field(description='The uploaded media file store containing the rendered image')
    scene: ID = Field(description='The ID of the scene this is a picture of')
    name: str | None = Field(default=None, description='The name of the snapshot')

    @_signature_only
    def __init__(self, *, file: 'ImageFileCoercible', scene: 'IDCoercible', name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScheduleStepInput(BaseModel):
    """One step of a schedule"""
    key: str = Field(description="What later steps' `after` names it by")
    category: Annotated[EventCategory | None, GraphQLDefault('PROCEDURE')] = None
    'Default: PROCEDURE'
    protocol: ID | None = None
    name: str | None = None
    after: str | None = Field(default=None, description="An earlier step's key; null, the anchor (the start, or the event the entity was made by)")
    offset_days: Annotated[float | None, GraphQLDefault('0.0')] = Field(validation_alias=AliasChoices('offset_days', 'offsetDays'), serialization_alias='offsetDays', default=None, description='Days after what it follows')
    'Days after what it follows\nDefault: 0.0'
    setup: ID | None = None
    parameters: Any | None = None
    participants: tuple['ScheduleStepParticipantInput', ...] | None = None

    @_signature_only
    def __init__(self, *, key: 'str', category: 'EventCategory | None'=None, protocol: 'IDCoercible | None'=None, name: 'str | None'=None, after: 'str | None'=None, offset_days: 'float | None'=None, setup: 'IDCoercible | None'=None, parameters: 'Any | None'=None, participants: 'Iterable[ScheduleStepParticipantInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScheduleStepParticipantInput(BaseModel):
    """Who or what a step involves: `subject` (the entity the schedule is applied to), or `kind` + `count` still to be made"""
    role: str
    subject: Annotated[bool | None, GraphQLDefault('False')] = None
    'Default: False'
    kind: ID | None = None
    count: Annotated[int | None, GraphQLDefault('1')] = None
    'Default: 1'

    @_signature_only
    def __init__(self, *, role: 'str', subject: 'bool | None'=None, kind: 'IDCoercible | None'=None, count: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SegmentationInput(BaseModel):
    """The values at the anchor's coordinates are a segmentation of this kind"""
    kind: SegmentationKind
    model_config = ConfigDict(frozen=True, extra='forbid')

class SelectorInput(BaseModel):
    """Where along one axis a transformation applies: the map holds at that index and makes no claim elsewhere"""
    axis: str
    index: int
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetDefaultDisplayInput(BaseModel):
    """Input for setting how a channel is drawn unless a layer says otherwise"""
    colormap: ColorMap | None = None
    color: tuple[int, ...] | None = None
    clim_min: float | None = Field(validation_alias=AliasChoices('clim_min', 'climMin'), serialization_alias='climMin', default=None)
    clim_max: float | None = Field(validation_alias=AliasChoices('clim_max', 'climMax'), serialization_alias='climMax', default=None)
    gamma: float | None = None
    rgb: tuple[int, ...] | None = None
    white_balance: tuple[float, ...] | None = Field(validation_alias=AliasChoices('white_balance', 'whiteBalance'), serialization_alias='whiteBalance', default=None)
    lens: ID | None = Field(default=None, description='The single-channel array lens whose channel to set it for')
    layer: ID | None = Field(default=None, description="An intensity layer whose look to make the default of its lens' channel")

    @_signature_only
    def __init__(self, *, colormap: 'ColorMap | None'=None, color: 'Iterable[int] | None'=None, clim_min: 'float | None'=None, clim_max: 'float | None'=None, gamma: 'float | None'=None, rgb: 'Iterable[int] | None'=None, white_balance: 'Iterable[float] | None'=None, lens: 'IDCoercible | None'=None, layer: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetKindContainsInput(BaseModel):
    """What a kind's things may hold, and whether that suggests or rules"""
    kind: ID
    contains: tuple[ID, ...] = Field(description='Structure kinds; walked through them, so a Hippocampus listed here brings what it holds')
    mode: Annotated[RuleMode | None, GraphQLDefault('SUGGESTION')] = Field(default=None, description='SUGGESTION: their features are offered first. RULE: nothing else may be part of its things')
    'SUGGESTION: their features are offered first. RULE: nothing else may be part of its things\nDefault: SUGGESTION'

    @_signature_only
    def __init__(self, *, kind: 'IDCoercible', contains: 'Iterable[IDCoercible]', mode: 'RuleMode | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetKindFeaturesInput(BaseModel):
    """Declare a kind's features, replacing the list. A feature links name stays; the links it holds keep fitting it"""
    kind: ID
    features: tuple[KindFeatureInput, ...]
    measures: tuple[ReadoutMeasureInput, ...] | None = Field(default=None, description="Its default measures, replacing the list: what a project's readout of it starts from. Left out, they stay (and must still read declared features)")

    @_signature_only
    def __init__(self, *, kind: 'IDCoercible', features: 'Iterable[KindFeatureInput]', measures: 'Iterable[ReadoutMeasureInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetLensDefaultSceneInput(BaseModel):
    """Nominate the scene to open for a lens, and take its thumbnail from"""
    lens: ID = Field(description='The lens to nominate a scene for')
    scene: ID | None = Field(default=None, description='The scene to nominate, or null to clear the nomination')

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', scene: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetPartOfInput(BaseModel):
    """Say what a thing that is part of nothing is in: a structure marked before anyone said which sample it lies in"""
    entity: ID
    part_of: ID = Field(validation_alias=AliasChoices('part_of', 'partOf'), serialization_alias='partOf', description='The one thing it is part of from now on')

    @_signature_only
    def __init__(self, *, entity: 'IDCoercible', part_of: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetPlannedEventStatusInput(BaseModel):
    """Skip or cancel a plan (with why), or open it again. Done is recording its event with `plan`"""
    id: ID
    status: PlanStatus
    reason: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', status: 'PlanStatus', reason: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetPositionLabelInput(BaseModel):
    """Input for naming the positions a lens pins -- the way a lens is named"""
    lens: ID = Field(description='The lens whose pinned positions to name')
    label: str | None = Field(default=None, description='What to call them, or null (or blank) to remove the name')

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', label: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetProjectReadoutInput(BaseModel):
    """A new version of a project's readout: its rows (a slot's members) and its measures. Its owner only"""
    project: ID
    slot: str | None = Field(default=None, description="The slot whose members are its rows; the first slot's (or every member) when none")
    measures: tuple[ReadoutMeasureInput, ...]
    path: ReadoutPathInput | None = Field(default=None, description="Its rows as a path down each member's measured data, to the table its TABLE columns read")
    computed_only: Annotated[bool | None, GraphQLDefault('False')] = Field(validation_alias=AliasChoices('computed_only', 'computedOnly'), serialization_alias='computedOnly', default=None, description='Leave out every value, table and mark a person judged or that was made from something judged, however far up. The cells and rows say how many were')
    'Leave out every value, table and mark a person judged or that was made from something judged, however far up. The cells and rows say how many were\nDefault: False'

    @_signature_only
    def __init__(self, *, project: 'IDCoercible', slot: 'str | None'=None, measures: 'Iterable[ReadoutMeasureInput]', path: 'ReadoutPathInput | None'=None, computed_only: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetReferenceInput(BaseModel):
    """Give an entity its code, once: a study code from the clinic's key list (`epigliom:EPI-017`), never a patient number"""
    entity: ID
    reference: str = Field(description="A URI (`epigliom:EPI-017`) is global per organization, a plain key your app's")

    @_signature_only
    def __init__(self, *, entity: 'IDCoercible', reference: 'str') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SettingInput(BaseModel):
    """One named device setting with exactly one value slot filled: a quantity when the setting carries a unit, else a number, text or flag. A setting holding two values is two settings"""
    name: str
    quantity: GenericQuantity | None = None
    number: float | None = None
    text: str | None = None
    flag: bool | None = None

    @_signature_only
    def __init__(self, *, name: 'str', quantity: 'GenericQuantityCoercible | None'=None, number: 'float | None'=None, text: 'str | None'=None, flag: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
SettingsInput = Annotated[ApertureSettingsInput | BeamSplitterSettingsInput | CameraSettingsInput | ChangerSettingsInput | CtDetectorSettingsInput | CtFilterSettingsInput | CtGantrySettingsInput | CtScannerSettingsInput | CtTableSettingsInput | CtTubeSettingsInput | CustomSettingsInput | DetectorSettingsInput | DisperserSettingsInput | EmApertureSettingsInput | EmCorrectorSettingsInput | EmDetectorSettingsInput | EmEnergyFilterSettingsInput | EmIonColumnSettingsInput | EmLensSettingsInput | EmMicroscopeSettingsInput | EmMonochromatorSettingsInput | EmPhasePlateSettingsInput | EmSourceSettingsInput | EmSpecimenSettingsInput | EmStageSettingsInput | FilterSettingsInput | LampSettingsInput | LaserSettingsInput | LensSettingsInput | MirrorSettingsInput | ModulatorSettingsInput | MrCoilSettingsInput | MrGradientSettingsInput | MrMagnetSettingsInput | MrScannerSettingsInput | MrShimSettingsInput | MrTableSettingsInput | ObjectiveSettingsInput | PhasePlateSettingsInput | PinholeSettingsInput | PolarizerSettingsInput | RigAmplifierSettingsInput | RigBathSettingsInput | RigDigitizerSettingsInput | RigElectrodeSettingsInput | RigHeadstageSettingsInput | RigStimulatorSettingsInput | SampleSettingsInput | ScannerSettingsInput | StageSettingsInput | WaveplateSettingsInput, Field(discriminator='kind')]

class SetupFilter(BaseModel):
    """No documentation"""
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    and_: 'SetupFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'SetupFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'SetupFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring)')

    @_signature_only
    def __init__(self, *, ids: 'Iterable[IDCoercible] | None'=None, and_: 'SetupFilter | None'=None, or_: 'SetupFilter | None'=None, not_: 'SetupFilter | None'=None, distinct: 'bool | None'=None, search: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetupNeedInput(BaseModel):
    """The setup a protocol runs on: any one of `setups`, or of a setup of one of `categories`; both empty, any setup"""
    setups: tuple[ID, ...] | None = None
    categories: tuple[str, ...] | None = None

    @_signature_only
    def __init__(self, *, setups: 'Iterable[IDCoercible] | None'=None, categories: 'Iterable[str] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ShapeLabelInput(BaseModel):
    """One shape and the label value it became"""
    annotation: ID = Field(description='The shape, of the collection the entry names')
    label: int = Field(description='The value its voxels carry in the derived data; positive, 0 being background')

    @_signature_only
    def __init__(self, *, annotation: 'IDCoercible', label: 'int') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ShareWorkflowInput(BaseModel):
    """Put what a workflow created in a collaboration, as it is now"""
    collaboration: ID = Field(description="The collaboration's key (lok's)")
    root_task: ID = Field(validation_alias=AliasChoices('root_task', 'rootTask'), serialization_alias='rootTask', description='The workflow: the id of the task a person started, the root of every task it caused')
    dry_run: Annotated[bool | None, GraphQLDefault('False')] = Field(validation_alias=AliasChoices('dry_run', 'dryRun'), serialization_alias='dryRun', default=None, description='Only say what would be put in, and what left out')
    'Only say what would be put in, and what left out\nDefault: False'
    name: str | None = Field(default=None, description="The collaboration's name, kept here when this puts the first things in")

    @_signature_only
    def __init__(self, *, collaboration: 'IDCoercible', root_task: 'IDCoercible', dry_run: 'bool | None'=None, name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SliceInput(BaseModel):
    """Input type for a slice along one axis of a dataset"""
    axis: str
    start: int | None = None
    stop: int | None = None
    step: int | None = None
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

class SourceFileInput(BaseModel):
    """One file this container was produced from -- the CZI a converter read to write these arrays, the CSV this table was loaded from. Recorded as a link between bytes and data, deliberately not as a coordinate-graph edge: a file has no space, so there is no map to state and `derivedFrom` is the wrong mechanism"""
    file: ID
    series_identifier: str | None = Field(validation_alias=AliasChoices('series_identifier', 'seriesIdentifier'), serialization_alias='seriesIdentifier', default=None)
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)

    @_signature_only
    def __init__(self, *, file: 'IDCoercible', series_identifier: 'str | None'=None, value_relation: 'ValueRelation | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SourceNominalInput(BaseModel):
    """What LASER is sold as. Published for codegen; the wire type is the flat NominalInput"""
    wavelength: Length | None = Field(default=None, description="A source's line, e.g. '488 nm'")
    bandwidth: Length | None = Field(default=None, description='How broad a source is: the full width at half maximum')
    tunable: 'SpectrumInput | None' = Field(default=None, description='The range a source can be tuned over')
    lamp_type: str | None = Field(validation_alias=AliasChoices('lamp_type', 'lampType'), serialization_alias='lampType', default=None, description="e.g. 'halogen', 'led'")

    @_signature_only
    def __init__(self, *, wavelength: 'LengthCoercible | None'=None, bandwidth: 'LengthCoercible | None'=None, tunable: 'SpectrumInput | LengthRange | None'=None, lamp_type: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SparseAxisInput(SparseAxisInputTrait, BaseModel):
    """One axis of a sparse matrix, and what its positions **are**. `identifiedBy` is a list because fan-in is real -- a nucleus mask and a cell mask may key the same axis, one edge each -- and it may not be empty: an axis nothing identifies is not a lax dataset, it is one no source could ever key. There is no `type` field: both axes of a sparse matrix enumerate and neither has a metric, so INDEX is the only thing it could ever be"""
    name: str
    identified_by: tuple[IdentificationInput, ...] = Field(validation_alias=AliasChoices('identified_by', 'identifiedBy'), serialization_alias='identifiedBy')
    long_name: str | None = Field(validation_alias=AliasChoices('long_name', 'longName'), serialization_alias='longName', default=None)
    description: str | None = None

    @_signature_only
    def __init__(self, *, name: 'str', identified_by: 'Iterable[IdentificationInput]', long_name: 'str | None'=None, description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SpectrumInput(RangeInputTrait, BaseModel):
    """Spectral window for wavelength-dependent components."""
    min: Length
    max: Length

    @_signature_only
    def __init__(self, *, min: 'LengthCoercible', max: 'LengthCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SplitterNominalInput(BaseModel):
    """What BEAM_SPLITTER is sold as. Published for codegen; the wire type is the flat NominalInput"""
    reflects: float | None = Field(default=None, description='The fraction a splitter reflects, 0-1')
    model_config = ConfigDict(frozen=True, extra='forbid')

class StageConfigInput(BaseModel):
    """What STAGE was set to. Published for codegen; the wire type is the flat ElementConfigInput"""
    position: 'StageStateInput | None' = Field(default=None, description='Where the stage was, as it reads')
    model_config = ConfigDict(frozen=True, extra='forbid')

class StageStateInput(BaseModel):
    """Where the stage was, per axis, as physical lengths (e.g. '100.5 um')"""
    x: Length | None = None
    y: Length | None = None
    z: Length | None = None

    @_signature_only
    def __init__(self, *, x: 'LengthCoercible | None'=None, y: 'LengthCoercible | None'=None, z: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StainsInput(BaseModel):
    """How it absorbs, at least one of: a transmitted-light channel shows it"""
    absorbance: Length | None = Field(default=None, description="Its absorbance peak, e.g. '540 nm'")
    vector: tuple[float, ...] | None = Field(default=None, description='Its reference RGB optical density for colour deconvolution, e.g. hematoxylin [0.65, 0.70, 0.29]; stored unit length')

    @_signature_only
    def __init__(self, *, absorbance: 'LengthCoercible | None'=None, vector: 'Iterable[float] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StateRecordingInput(BaseModel):
    """Input for saying, or correcting, how a dataset was recorded. What is given replaces what was said before, whole; what is left out stays"""
    recorded_with: RecordedWithInput | None = Field(validation_alias=AliasChoices('recorded_with', 'recordedWith'), serialization_alias='recordedWith', default=None)
    recording: RecordingBlockInput | None = None
    started_at: datetime | None = Field(validation_alias=AliasChoices('started_at', 'startedAt'), serialization_alias='startedAt', default=None)
    ended_at: datetime | None = Field(validation_alias=AliasChoices('ended_at', 'endedAt'), serialization_alias='endedAt', default=None)
    stated: tuple[ClaimInput, ...] | None = None
    dataset: ID

    @_signature_only
    def __init__(self, *, recorded_with: 'RecordedWithInput | None'=None, recording: 'RecordingBlockInput | None'=None, started_at: 'datetime | None'=None, ended_at: 'datetime | None'=None, stated: 'Iterable[ClaimInput] | None'=None, dataset: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
StatedValueInput = Annotated[StatedPinholeInput | StatedPixelSizeInput, Field(discriminator='kind')]

class StorableInput(BaseModel):
    """How every one of a kind is kept: at -20 °C, protected from light. Both may be left out: it is stored, no more said"""
    temperature: float | None = Field(default=None, description='In °C')
    note: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class StoredInInput(BaseModel):
    """A storage, and whether what is in the storages below it counts"""
    storage: ID
    deep: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None, description='Through its racks and boxes: everything in Freezer −80 #2')
    'Through its racks and boxes: everything in Freezer −80 #2\nDefault: False'
    inherited: Annotated[bool | None, GraphQLDefault('True')] = Field(default=None, description='Where it is, is where the nearest of it and what it is part of that is placed is: a cell is where its slide is')
    'Where it is, is where the nearest of it and what it is part of that is placed is: a cell is where its slide is\nDefault: True'

    @_signature_only
    def __init__(self, *, storage: 'IDCoercible', deep: 'bool | None'=None, inherited: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class StrFilterLookup(BaseModel):
    """No documentation"""
    exact: str | None = None
    i_exact: str | None = Field(validation_alias=AliasChoices('i_exact', 'iExact'), serialization_alias='iExact', default=None)
    contains: str | None = None
    i_contains: str | None = Field(validation_alias=AliasChoices('i_contains', 'iContains'), serialization_alias='iContains', default=None)
    in_list: tuple[str, ...] | None = Field(validation_alias=AliasChoices('in_list', 'inList'), serialization_alias='inList', default=None)
    gt: str | None = None
    gte: str | None = None
    lt: str | None = None
    lte: str | None = None
    starts_with: str | None = Field(validation_alias=AliasChoices('starts_with', 'startsWith'), serialization_alias='startsWith', default=None)
    i_starts_with: str | None = Field(validation_alias=AliasChoices('i_starts_with', 'iStartsWith'), serialization_alias='iStartsWith', default=None)
    ends_with: str | None = Field(validation_alias=AliasChoices('ends_with', 'endsWith'), serialization_alias='endsWith', default=None)
    i_ends_with: str | None = Field(validation_alias=AliasChoices('i_ends_with', 'iEndsWith'), serialization_alias='iEndsWith', default=None)
    range: tuple[str, ...] | None = None
    is_null: bool | None = Field(validation_alias=AliasChoices('is_null', 'isNull'), serialization_alias='isNull', default=None)
    regex: str | None = None
    i_regex: str | None = Field(validation_alias=AliasChoices('i_regex', 'iRegex'), serialization_alias='iRegex', default=None)

    @_signature_only
    def __init__(self, *, exact: 'str | None'=None, i_exact: 'str | None'=None, contains: 'str | None'=None, i_contains: 'str | None'=None, in_list: 'Iterable[str] | None'=None, gt: 'str | None'=None, gte: 'str | None'=None, lt: 'str | None'=None, lte: 'str | None'=None, starts_with: 'str | None'=None, i_starts_with: 'str | None'=None, ends_with: 'str | None'=None, i_ends_with: 'str | None'=None, range: 'Iterable[str] | None'=None, is_null: 'bool | None'=None, regex: 'str | None'=None, i_regex: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class TableDatasetFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    key: DerivationKey | None = Field(default=None, description='Only what its app called this output (`mask`): the `key` it was created with. Roots carry `root`')
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    search: str | None = Field(default=None, description='Search by name (case-insensitive substring) or by the meaning of the query against name and description. Ranked: an exact match, then a prefix, then other textual matches by trigram similarity, then by meaning; an explicit `ordering` replaces that ranking')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    created_through_task: str | None = Field(validation_alias=AliasChoices('created_through_task', 'createdThroughTask'), serialization_alias='createdThroughTask', default=None, description='Filter by the rekuest task id the item was created through')
    created_through: ID | None = Field(validation_alias=AliasChoices('created_through', 'createdThrough'), serialization_alias='createdThrough', default=None, description='Filter by the database ID of the task the item was created through (the `createdThrough { id }` field)')
    assigned_by: ID | None = Field(validation_alias=AliasChoices('assigned_by', 'assignedBy'), serialization_alias='assignedBy', default=None, description='Filter by the sub of the user that assigned the creating task')
    created_through_by: ID | None = Field(validation_alias=AliasChoices('created_through_by', 'createdThroughBy'), serialization_alias='createdThroughBy', default=None, description='Filter by the database ID of the user that assigned the creating task (the `createdThroughBy { id }` field)')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    name: StrFilterLookup | None = None
    description: StrFilterLookup | None = None
    and_: 'TableDatasetFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'TableDatasetFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'TableDatasetFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    measured_from: MeasuredFromInput | None = Field(validation_alias=AliasChoices('measured_from', 'measuredFrom'), serialization_alias='measuredFrom', default=None, description='The tables measured from this data (its MEASURED derivation edges), and by default from what was made from it')
    folder: ID | None = Field(default=None, description='Filter by the folder this table dataset is filed in')
    folders: tuple[ID, ...] | None = Field(default=None, description='Filter by a list of folder IDs')
    has_source_file: bool | None = Field(validation_alias=AliasChoices('has_source_file', 'hasSourceFile'), serialization_alias='hasSourceFile', default=None, description='Filter by whether the table was converted out of a file: true for the tables a converter read from an upload, false for those written straight in')
    dataset: ID | None = Field(default=None, description='Filter by the dataset the table was computed from, following its derivation edge')
    keyed_by: ID | None = Field(validation_alias=AliasChoices('keyed_by', 'keyedBy'), serialization_alias='keyedBy', default=None, description='Filter to the tables this dataset keys: a label mask whose pixel values are their row ids (a DATASET identification at creation). Not `dataset`, which follows derivation edges')
    spec: tuple[TableDatasetSpec, ...] | None = Field(default=None, description='Filter to tables satisfying every one of these specs, e.g. [POINTS_3D, TRACKED] for 3D tracks, or [SERIES] for a value against a single measured coordinate, which a chart draws without an axis to choose. Materialized at creation from the declared columns: one placement member (by how many SPACE coordinate columns the table has) plus a modifier per declared fact. Declared, not measured -- TIMED says a TIME coordinate column exists. Two placement members together match nothing. `hasColumnRole` is the raw form')
    has_column_role: ColumnRole | None = Field(validation_alias=AliasChoices('has_column_role', 'hasColumnRole'), serialization_alias='hasColumnRole', default=None, description='Filter to tables that declare a column of this role, e.g. TRACK_ID')
    placeable_in: ID | None = Field(validation_alias=AliasChoices('placeable_in', 'placeableIn'), serialization_alias='placeableIn', default=None, description='Filter to table datasets placeable into this coordinate system: those whose own coordinate system reaches it across steps that compose into one affine map, walking the transformation edges. Takes a *space*, not a scene -- pass `scene.worldCoordinateSystem.id` to ask it of a scene')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, key: 'DerivationKey | None'=None, ids: 'Iterable[IDCoercible] | None'=None, search: 'str | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, created_through_task: 'str | None'=None, created_through: 'IDCoercible | None'=None, assigned_by: 'IDCoercible | None'=None, created_through_by: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, name: 'StrFilterLookup | None'=None, description: 'StrFilterLookup | None'=None, and_: 'TableDatasetFilter | None'=None, or_: 'TableDatasetFilter | None'=None, not_: 'TableDatasetFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, measured_from: 'MeasuredFromInput | None'=None, folder: 'IDCoercible | None'=None, folders: 'Iterable[IDCoercible] | None'=None, has_source_file: 'bool | None'=None, dataset: 'IDCoercible | None'=None, keyed_by: 'IDCoercible | None'=None, spec: 'Iterable[TableDatasetSpec] | None'=None, has_column_role: 'ColumnRole | None'=None, placeable_in: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ThingSlotInput(BaseModel):
    """A thing (a rekuest agent of kind THING) a plan of the protocol binds: a key, and its design, shown when binding"""
    key: str
    label: str | None = None
    description: str | None = None
    model: str | None = None
    print: str | None = None
    vendor: str | None = None
    part: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class TransferFunctionInput(RGBAColorInputTrait, BaseModel):
    """Transfer-function settings for a channel source in a layer render graph"""
    clim_min: float | None = Field(validation_alias=AliasChoices('clim_min', 'climMin'), serialization_alias='climMin', default=None)
    clim_max: float | None = Field(validation_alias=AliasChoices('clim_max', 'climMax'), serialization_alias='climMax', default=None)
    colormap: ColorMap | None = None
    color: tuple[int, ...] | None = None
    gamma: float | None = None
    opacity: float | None = None
    invert: bool | None = None
    stops: tuple[LookupStopInput, ...] | None = None
    color_stops: tuple[ColorStopInput, ...] | None = Field(validation_alias=AliasChoices('color_stops', 'colorStops'), serialization_alias='colorStops', default=None)

    @_signature_only
    def __init__(self, *, clim_min: 'float | None'=None, clim_max: 'float | None'=None, colormap: 'ColorMap | None'=None, color: 'Iterable[int] | None'=None, gamma: 'float | None'=None, opacity: 'float | None'=None, invert: 'bool | None'=None, stops: 'Iterable[LookupStopInput] | None'=None, color_stops: 'Iterable[ColorStopInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
TransformInput = Annotated[AffineTransformInput | ByDimensionTransformInput | IdentityTransformInput | MapAxisTransformInput | RotationTransformInput | ScaleTransformInput | TranslationTransformInput | UnmappableTransformInput, Field(discriminator='kind')]

class TransformationFilter(BaseModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    kind: TransformKindChoices | None = None
    and_: 'TransformationFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'TransformationFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'TransformationFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    requires: tuple[DescriptorConstraintInput, ...] | None = Field(default=None, description='Filter to the objects satisfying every one of these descriptor constraints: the `requires` of a port, handed on unchanged, so a picker offers what the port accepts. Answered in SQL from the descriptors stored on every row. A key the structure does not declare is refused rather than ignored')
    validity: PlacementValidity | None = Field(default=None, description="Filter by how much the edge's map is actually known, e.g. UNKNOWN to list every placement that is still an assumption")
    frame_relation: FrameRelation | None = Field(validation_alias=AliasChoices('frame_relation', 'frameRelation'), serialization_alias='frameRelation', default=None, description='Only edges that keep this: ACROSS lists every registration joining two specimens directly')
    origin: Origin | None = Field(default=None, description='Only derivation edges a function (COMPUTED) or a person (JUDGED) made')
    input: ID | None = Field(default=None, description='Filter by the coordinate system this transformation maps from')
    output: ID | None = Field(default=None, description='Filter by the coordinate system this transformation maps to')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, kind: 'TransformKindChoices | None'=None, and_: 'TransformationFilter | None'=None, or_: 'TransformationFilter | None'=None, not_: 'TransformationFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, validity: 'PlacementValidity | None'=None, frame_relation: 'FrameRelation | None'=None, origin: 'Origin | None'=None, input: 'IDCoercible | None'=None, output: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class TrustHubInput(BaseModel):
    """A hub to believe: its id and its keys, as its coord publishes them"""
    hub: str = Field(description="The hub's id, as its exports name it")
    name: str = Field(description='What to call it')
    keys: Any = Field(description='Its keys as a JWKS (`{keys: [...]}`), fetched from the hub itself, not from a bundle')
    model_config = ConfigDict(frozen=True, extra='forbid')

class UnarchiveProjectInput(BaseModel):
    """Unarchive a project: writable and listed again"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UnbindSetupFrameInput(BaseModel):
    """Make a space no longer a setup's frame"""
    frame: ID

    @_signature_only
    def __init__(self, *, frame: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UnbindSpecimenFrameInput(BaseModel):
    """Unbind a frame from its specimen; a main one passes to its earliest other"""
    frame: ID

    @_signature_only
    def __init__(self, *, frame: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UnderwentInput(BaseModel):
    """Entities that underwent a protocol (any version of it)"""
    protocol: ID | None = Field(default=None, description='The protocol, any version; omitted, any event')
    role: str | None = None
    after: datetime | None = Field(default=None, description='Only events that started at or after this')
    before: datetime | None = Field(default=None, description='Only events that started before this (strictly)')
    applied: EntityFilter | None = Field(default=None, description='Only events that took in (an IN role) an entity matching this: a lot of a kind carrying Alexa 488')
    inherited: Annotated[bool | None, GraphQLDefault('True')] = Field(default=None, description='Count what an entity is part of: a cell was injected because its mouse was')
    'Count what an entity is part of: a cell was injected because its mouse was\nDefault: True'

    @_signature_only
    def __init__(self, *, protocol: 'IDCoercible | None'=None, role: 'str | None'=None, after: 'datetime | None'=None, before: 'datetime | None'=None, applied: 'EntityFilter | None'=None, inherited: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateAnimationInput(BaseModel):
    """Input for re-authoring a camera tour. Passing `waypoints` replaces every stop -- which is also how a tour is reordered, since a stop's position in the tour is its position in this list"""
    id: ID = Field(description='The ID of the tour to update')
    name: str | None = Field(default=None, description='The name of the tour')
    description: str | None = Field(default=None, description='What the tour shows')
    waypoints: tuple[AnimationWaypointInput, ...] | None = Field(default=None, description="The poses, in tour order. Replaces the tour's stops entirely")

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None, waypoints: 'Iterable[AnimationWaypointInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateAnnotationInput(BaseModel):
    """Input for editing an annotation. Only the supplied fields change; new vectors re-derive the bounding box against the current transform chain"""
    kind: AnnotationKind | None = None
    vectors: tuple[ThreeDVector, ...] | None = None
    stroke_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('stroke_color', 'strokeColor'), serialization_alias='strokeColor', default=None)
    fill_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('fill_color', 'fillColor'), serialization_alias='fillColor', default=None)
    id: ID
    name: str | None = None
    description: str | None = None
    coordinates: tuple[CoordinateInput, ...] | None = None
    stroke_width: float | None = Field(validation_alias=AliasChoices('stroke_width', 'strokeWidth'), serialization_alias='strokeWidth', default=None)
    filled: bool | None = None
    judged_on: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('judged_on', 'judgedOn'), serialization_alias='judgedOn', default=None)
    judged_from: tuple[AnnotationSourceInput, ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)

    @_signature_only
    def __init__(self, *, kind: 'AnnotationKind | None'=None, vectors: 'Iterable[ThreeDVector] | None'=None, stroke_color: 'Iterable[int] | None'=None, fill_color: 'Iterable[int] | None'=None, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None, coordinates: 'Iterable[CoordinateInput] | None'=None, stroke_width: 'float | None'=None, filled: 'bool | None'=None, judged_on: 'Iterable[IDCoercible] | None'=None, judged_from: 'Iterable[AnnotationSourceInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateAnnotationLayerInput(BaseModel):
    """Retune how an annotation layer is drawn. A patch: an omitted field keeps its value, an explicit `null` on `activeColorBy` draws no colouring"""
    id: ID = Field(description='The ID of the annotation layer to update')
    color_bys: tuple[LabelColorByInput, ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None, description='Replaces the published picker wholesale. Pass `[]` to remove every colouring')
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None, description='Which entry of `colorBys` is drawn. `null` draws none; omit to leave the choice alone. A new, shorter `colorBys` that loses the active entry draws none')
    blending: Blending | None = Field(default=None, description='Layer-level blend mode')
    opacity: float | None = Field(default=None, description='Layer alpha, from 0 (transparent) to 1 (opaque)')
    visible: bool | None = Field(default=None, description='Whether the layer participates in compositing')
    order: int | None = Field(default=None, description='Explicit z-index for back-to-front compositing')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', color_bys: 'Iterable[LabelColorByInput] | None'=None, active_color_by: 'int | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateAtlasInput(BaseModel):
    """Rename or redescribe an atlas, or say which species it maps"""
    id: ID
    name: str | None = None
    key: str | None = Field(default=None, description='Which atlas it is, the same in every deployment')
    version: str | None = None
    description: str | None = None
    source: str | None = None
    species: ID | None = Field(default=None, description='The kind of specimen it maps; null clears it')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, key: 'str | None'=None, version: 'str | None'=None, description: 'str | None'=None, source: 'str | None'=None, species: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateChartInput(BaseModel):
    """Input for renaming, re-describing or re-laying-out a chart. Its world is not editable: a chart over another space is another chart"""
    id: ID
    name: str | None = None
    description: str | None = None
    layout: ChartLayout | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None, layout: 'ChartLayout | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateChartLayerInput(BaseModel):
    """Input for restyling a chart layer of any kind: view state only. What a layer reads -- its lens and its columns -- is changed by its kind's own update (updateTraceChartLayer, updateSeriesChartLayer, updatePointsChartLayer, updateDistributionChartLayer); where its data sits along the chart's axis is the graph's, changed by editing the registration"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    color: tuple[float, ...] | None = None
    mark: ChartMark | None = None
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    marker_size: float | None = Field(validation_alias=AliasChoices('marker_size', 'markerSize'), serialization_alias='markerSize', default=None)
    marker_shape: ChartMarkerShape | None = Field(validation_alias=AliasChoices('marker_shape', 'markerShape'), serialization_alias='markerShape', default=None)
    value_min: float | None = Field(validation_alias=AliasChoices('value_min', 'valueMin'), serialization_alias='valueMin', default=None)
    value_max: float | None = Field(validation_alias=AliasChoices('value_max', 'valueMax'), serialization_alias='valueMax', default=None)
    autoscale: bool | None = None
    id: ID

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, marker_size: 'float | None'=None, marker_shape: 'ChartMarkerShape | None'=None, value_min: 'float | None'=None, value_max: 'float | None'=None, autoscale: 'bool | None'=None, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateCommentInput(BaseModel):
    """A new body for one's own comment"""
    id: ID
    descendants: Descendants

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', descendants: 'DescendantsCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateCoordinateSystemInput(BaseModel):
    """Input for renaming a shared coordinate system, anchoring its clock or giving it a reference. Shared spaces only: every other system is named by the container that owns it"""
    id: ID
    name: str | None = None
    epoch: datetime | None = None
    reference: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, epoch: 'datetime | None'=None, reference: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateDistributionChartLayerInput(BaseModel):
    """Retune a distribution: summarise another column, group it otherwise, bin it otherwise, or draw it as a histogram or a box"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    color: tuple[float, ...] | None = None
    mark: ChartMark | None = None
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    id: ID
    lens: ID | None = None
    value_column: str | None = Field(validation_alias=AliasChoices('value_column', 'valueColumn'), serialization_alias='valueColumn', default=None)
    group_column: str | None = Field(validation_alias=AliasChoices('group_column', 'groupColumn'), serialization_alias='groupColumn', default=None)
    bins: int | None = None
    clear_group_column: Annotated[bool | None, GraphQLDefault('False')] = Field(validation_alias=AliasChoices('clear_group_column', 'clearGroupColumn'), serialization_alias='clearGroupColumn', default=None)
    'Default: False'
    clear_bins: Annotated[bool | None, GraphQLDefault('False')] = Field(validation_alias=AliasChoices('clear_bins', 'clearBins'), serialization_alias='clearBins', default=None)
    'Default: False'

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, id: 'IDCoercible', lens: 'IDCoercible | None'=None, value_column: 'str | None'=None, group_column: 'str | None'=None, bins: 'int | None'=None, clear_group_column: 'bool | None'=None, clear_bins: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateEntityInput(BaseModel):
    """Rename an entity, set its frame or attributes (its expiry, what it bears of its own: the columns its kind marks). What it is part of is said once, with `setPartOf`"""
    id: ID
    name: str | None = None
    frame: ID | None = None
    attributes: Any | None = Field(default=None, description='Values to set, merged into what it has; a null removes one')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, frame: 'IDCoercible | None'=None, attributes: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateEntityKindInput(BaseModel):
    """Relabel, redescribe or recategorize a kind. Its key is fixed"""
    id: ID
    label: str | None = None
    description: str | None = None
    category: KindCategory | None = None
    behaviours: tuple[BehaviourInput, ...] | None = Field(default=None, description='What it does, for every one or each its own (then marking a column); replaces the list, null clears. A fluorophore channels or reagents rely on keeps fluorescing. Taking away one that is each its own leaves its column and values')
    smiles: str | None = Field(default=None, description="Its structure as SMILES, for a small molecule: DAPI is 'C1=CC(=CC=C1C2=CC3=C(N2)C=C(C=C3)C(=N)N)C(=N)N'; null clears")
    identifiers: tuple[KindIdentifierInput, ...] | None = Field(default=None, description='Its entries in public databases (PubChem, UniProt, FPbase, Antibody Registry); replaces the list, null clears')
    attributes: tuple[ParameterInput, ...] | None = Field(default=None, description="What its entities record; replaces the list. A column left out is archived, its values kept; one declared again is restored. A held value keeps its key's type, unit and choice")
    tags: tuple[str, ...] | None = Field(default=None, description='Words it is filed under (`antibody`, `virus`); replaces the list')
    symbol: str | None = Field(default=None, description='What it is drawn as: a LOGO blok in BSX (`<Blok kind="agent" context="logo">`); null clears')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', label: 'str | None'=None, description: 'str | None'=None, category: 'KindCategory | None'=None, behaviours: 'Iterable[BehaviourInput] | None'=None, smiles: 'str | None'=None, identifiers: 'Iterable[KindIdentifierInput] | None'=None, attributes: 'Iterable[ParameterInput] | None'=None, tags: 'Iterable[str] | None'=None, symbol: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateEventInput(BaseModel):
    """Edit an event: what it leaves out stays, null clears; `participants` replaces the list; a measurement's data stays filed under it"""
    id: ID
    revision: int | None = Field(default=None, description='The revision you read: refused if someone edited it since')
    start: datetime | None = None
    end: datetime | None = None
    name: str | None = None
    protocol: ID | None = Field(default=None, description='(MEASUREMENT) another recipe, followed as it is today; null, none')
    parameters: Any | None = None
    participants: tuple[ParticipantInput, ...] | None = None
    note: str | None = None
    setup: ID | None = Field(default=None, description="The machine it happened on; null, none. A measurement's must be its data's")
    plan: ID | None = Field(default=None, description='The plan it did, linked afterwards: an uploaded measurement that was planned')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', revision: 'int | None'=None, start: 'datetime | None'=None, end: 'datetime | None'=None, name: 'str | None'=None, protocol: 'IDCoercible | None'=None, parameters: 'Any | None'=None, participants: 'Iterable[ParticipantInput] | None'=None, note: 'str | None'=None, setup: 'IDCoercible | None'=None, plan: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateFixtureLayerInput(BaseModel):
    """Retune how a fixture layer is drawn. A patch: an omitted field keeps its value, and an explicit `null` for `materialColor` returns to the model's own materials. The model and the scene are not editable"""
    id: ID = Field(description='The ID of the fixture layer to update')
    material_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('material_color', 'materialColor'), serialization_alias='materialColor', default=None, description="One RGBA colour replacing every material of the model, each component 0..255. Null draws the model's own materials as authored. Omit to keep the current one")
    wireframe: bool | None = Field(default=None, description='Whether to draw the model as a wireframe')
    blending: Blending | None = Field(default=None, description='Layer-level blend mode')
    opacity: float | None = Field(default=None, description='Layer alpha, from 0 (transparent) to 1 (opaque)')
    visible: bool | None = Field(default=None, description='Whether the layer participates in compositing')
    order: int | None = Field(default=None, description='Explicit z-index for back-to-front compositing')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', material_color: 'Iterable[int] | None'=None, wireframe: 'bool | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateGridInput(BaseModel):
    """Input for renaming or re-describing a grid. Its world is not editable: a grid over another space is another grid"""
    id: ID
    name: str | None = None
    description: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateGridLayerInput(BaseModel):
    """Input for restyling a grid layer. View state only: what it reads is fixed at creation, and where it sits is the graph's"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    colormap: ColorMap | None = None
    min: float | None = None
    max: float | None = None
    id: ID

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, colormap: 'ColorMap | None'=None, min: 'float | None'=None, max: 'float | None'=None, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateInstrumentInput(BaseModel):
    """Input for naming an instrument. The name is a label: the instrument's ref and optics stay"""
    id: ID
    name: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateLabelLayerInput(BaseModel):
    """Update a label layer's render settings. Every field is a patch: what is not sent keeps its current value"""
    id: ID
    render: LabelRenderInput | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', render: 'LabelRenderInput | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateMeshLayerInput(BaseModel):
    """Retune how a mesh layer is drawn. A patch: an OMITTED field keeps its current value, so switching the colouring cannot silently drop the material or the wireframe -- while an explicit `null` CLEARS the fields whose null means something. The collection and the scene are not editable -- a layer renders what it was created to render"""
    id: ID = Field(description='The ID of the mesh layer to update')
    material_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('material_color', 'materialColor'), serialization_alias='materialColor', default=None, description='Material (surface) color of the mesh, as RGBA')
    wireframe: bool | None = Field(default=None, description='Whether to render the mesh as a wireframe')
    shading: MeshShading | None = Field(default=None, description='How the surface is lit')
    max_level: int | None = Field(validation_alias=AliasChoices('max_level', 'maxLevel'), serialization_alias='maxLevel', default=None, description="The deepest octree level this layer may load, capping detail against the collection's declared `grid.levels`. A budget, not a choice of level: which level a viewer fetches still follows from the zoom. Null lets the viewer decide. Raising, lowering AND removing all work now: an omitted field keeps the cap, an explicit `null` removes it. That distinction used to be unavailable to a scalar -- the pickers escaped it by being lists, where `[]` is a value that says 'none'")
    color_bys: tuple[MeshColorByInput, ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None, description='The colourings this layer offers, in the order a picker should show them -- volume through a continuous colormap, cell type through a qualitative one -- instead of the flat `materialColor`. Each names a table reachable from this collection by a FIELD edge (author it with `createTableDataset(keyedBy: {kind: MESH_COLLECTION})`) and a column that table declares, because a colorBy naming an unrelated table is not a preference to hold onto until the edge shows up, it is a join nothing can execute. Which entry is drawn is `activeColorBy`; publishing a picker is not the same as choosing within it. Replaces the published picker wholesale: its order is the display order, so there is nothing to merge on. Pass `[]` to remove every colouring and fall back to `materialColor`')
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None, description='Which entry of `colorBys` is drawn, as an index into it. Null draws the flat `materialColor` -- what having no colouring has always meant. Pass `null` to publish the picker and draw none of it; omit to leave the choice alone. Re-checked against the picker being written, never the stored one. If a new `colorBys` no longer holds the entry that was active, the layer falls back to `materialColor` -- name `activeColorBy` in the same call to point at another entry instead')
    filter_bys: tuple[MeshFilterByInput, ...] | None = Field(validation_alias=AliasChoices('filter_bys', 'filterBys'), serialization_alias='filterBys', default=None, description="The filters this layer offers, in the order a picker should show them -- 'large cells', 'not debris' -- each keeping or dropping objects by a column of a table this collection's FIELD edge keys into. Which half of the rule applies follows from the column's declared role: `min`/`max` bounds over a measure column, an explicit `values` set over a categorical one. Two entries may share a column, because two ranges over one measure are two different rules. Which of them are actually applied is `activeFilterBys`. Replaces the published filters wholesale, as `colorBys` does. Pass `[]` to remove every rule and draw all objects")
    active_filter_bys: tuple[int, ...] | None = Field(validation_alias=AliasChoices('active_filter_bys', 'activeFilterBys'), serialization_alias='activeFilterBys', default=None, description='Which entries of `filterBys` are applied, as indices into it. Several at once is the normal case -- they combine with AND, and an object is drawn when every active rule keeps it. Empty applies none of them, so everything draws. Re-checked against the filters being written: a new `filterBys` that no longer holds an applied rule drops it from this set rather than leaving it dangling')
    blending: Blending | None = Field(default=None, description='Layer-level blend mode')
    opacity: float | None = Field(default=None, description='Layer alpha for alpha-over compositing, from 0 (transparent) to 1 (opaque)')
    visible: bool | None = Field(default=None, description='Whether the layer participates in compositing')
    order: int | None = Field(default=None, description='Explicit z-index for back-to-front compositing')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', material_color: 'Iterable[int] | None'=None, wireframe: 'bool | None'=None, shading: 'MeshShading | None'=None, max_level: 'int | None'=None, color_bys: 'Iterable[MeshColorByInput] | None'=None, active_color_by: 'int | None'=None, filter_bys: 'Iterable[MeshFilterByInput] | None'=None, active_filter_bys: 'Iterable[int] | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateNetworkLayerInput(BaseModel):
    """Retune how a network layer is drawn. A patch: an OMITTED field keeps its current value. The collection and the scene are not editable -- a layer renders what it was created to render"""
    id: ID = Field(description='The ID of the network layer to update')
    material_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('material_color', 'materialColor'), serialization_alias='materialColor', default=None, description='The flat colour of every segment, as RGBA')
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None, description="The flat width of every segment, in scene units -- the world's spatial-axis unit, which is a well-defined length for a layer only when its `placementInvariance` is SIMILARITY or better (RFC-8). The fallback: `nodeSizeColumn` and `edgeWidthColumn` override it where they are set. An explicit `null` clears it")
    node_size_column: str | None = Field(validation_alias=AliasChoices('node_size_column', 'nodeSizeColumn'), serialization_alias='nodeSizeColumn', default=None, description="The per-node column giving each node's radius, so a segment **tapers** between its endpoints. This is the shape traced morphology actually has -- a dendrite's calibre is a measurement per node, not per branch -- and it is why this wins over `edgeWidthColumn` when both are given: a per-node profile is strictly the more specific statement. An explicit `null` clears it, falling back to `edgeWidthColumn` and then to `lineWidth`")
    edge_width_column: str | None = Field(validation_alias=AliasChoices('edge_width_column', 'edgeWidthColumn'), serialization_alias='edgeWidthColumn', default=None, description="The per-edge column giving each segment one uniform width -- a connectome's weight, a vessel segment's calibre where the tracer recorded one per segment rather than per node. Ignored when `nodeSizeColumn` is set. An explicit `null` clears it")
    directed: bool | None = Field(default=None, description="Whether to draw each edge's direction, e.g. as arrowheads. **A render setting, never a fact about the graph**: an edge is always stored source-to-target, so the direction is in the data whether or not it is drawn. A traced arbor is directed away from the soma and usually drawn without arrows; a connectome usually with them")
    show_nodes: bool | None = Field(validation_alias=AliasChoices('show_nodes', 'showNodes'), serialization_alias='showNodes', default=None, description='Whether to draw a glyph at each node as well as the segments')
    max_level: int | None = Field(validation_alias=AliasChoices('max_level', 'maxLevel'), serialization_alias='maxLevel', default=None, description="The deepest octree level this layer may load, capping detail against the collection's declared `grid.levels`. A budget, not a choice of level: which level a viewer fetches still follows from the zoom. Null lets the viewer decide. Commonly moot here -- a traced arbor is usually a single-level collection, because konnektion picks its depth from the data. An omitted field keeps the cap, an explicit `null` removes it")
    color_bys: tuple[NetworkColorByInput, ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None, description="The colourings this layer offers, in the order a picker should show them, instead of the flat `materialColor`. Three entry kinds: a COLUMN entry colours whole objects by a table reachable from this collection by a FIELD edge (author it with `createTableDataset(keyedBy: {kind: NETWORK_COLLECTION})` -- the table's rows are keyed by **object** ids, one per filament or arbor); a SPARSE entry colours objects by one slice of a matrix those ids index; and a GRAPH entry -- this kind's own -- colours per **node**, by a value the collection itself carries: Strahler order, degree, depth, component, a stored radius, or a writer's own column, exactly the set the collection's manifest declares and `networkColorByOptions` offers. Which entry is drawn is `activeColorBy`; publishing a picker is not the same as choosing within it. Replaces the published picker wholesale: its order is the display order, so there is nothing to merge on. Pass `[]` to remove every colouring and fall back to `materialColor`")
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None, description='Which entry of `colorBys` is drawn, as an index into it. Null draws the flat `materialColor` -- what having no colouring has always meant. Pass `null` to publish the picker and draw none of it; omit to leave the choice alone. Re-checked against the picker being written, never the stored one. If a new `colorBys` no longer holds the entry that was active, the layer falls back to `materialColor` -- name `activeColorBy` in the same call to point at another entry instead')
    filter_bys: tuple[NetworkFilterByInput, ...] | None = Field(validation_alias=AliasChoices('filter_bys', 'filterBys'), serialization_alias='filterBys', default=None, description="The filters this layer offers, in the order a picker should show them. A COLUMN or SPARSE rule keeps or drops whole objects; a GRAPH rule -- always `min`/`max` bounds over a per-node value the collection carries -- hides individual nodes and segments, which is what 'trunk only' (Strahler order at least 3) means on an arbor. Which of them are actually applied is `activeFilterBys`. Replaces the published filters wholesale, as `colorBys` does. Pass `[]` to remove every rule and draw everything")
    active_filter_bys: tuple[int, ...] | None = Field(validation_alias=AliasChoices('active_filter_bys', 'activeFilterBys'), serialization_alias='activeFilterBys', default=None, description='Which entries of `filterBys` are applied, as indices into it. Several at once is the normal case -- they combine with AND, and something is drawn when every active rule keeps it. Empty applies none of them, so everything draws. Re-checked against the filters being written: a new `filterBys` that no longer holds an applied rule drops it from this set rather than leaving it dangling')
    blending: Blending | None = Field(default=None, description='Layer-level blend mode')
    opacity: float | None = Field(default=None, description='Layer alpha, from 0 to 1')
    visible: bool | None = Field(default=None, description='Whether the layer participates in compositing')
    order: int | None = Field(default=None, description='Explicit z-index for back-to-front compositing')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', material_color: 'Iterable[int] | None'=None, line_width: 'float | None'=None, node_size_column: 'str | None'=None, edge_width_column: 'str | None'=None, directed: 'bool | None'=None, show_nodes: 'bool | None'=None, max_level: 'int | None'=None, color_bys: 'Iterable[NetworkColorByInput] | None'=None, active_color_by: 'int | None'=None, filter_bys: 'Iterable[NetworkFilterByInput] | None'=None, active_filter_bys: 'Iterable[int] | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdatePlannedEventInput(BaseModel):
    """Edit an open plan: what it leaves out stays; moving it moves the plans after it"""
    id: ID
    name: str | None = None
    start: datetime | None = None
    end: datetime | None = None
    parameters: Any | None = None
    setup: ID | None = None
    assignee: ID | None = None
    note: str | None = None
    offset_days: float | None = Field(validation_alias=AliasChoices('offset_days', 'offsetDays'), serialization_alias='offsetDays', default=None)
    participants: tuple[PlannedParticipantInput, ...] | None = None
    after_plan: ID | None = Field(validation_alias=AliasChoices('after_plan', 'afterPlan'), serialization_alias='afterPlan', default=None, description='Follow another plan from now on; null, follow nothing')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, start: 'datetime | None'=None, end: 'datetime | None'=None, parameters: 'Any | None'=None, setup: 'IDCoercible | None'=None, assignee: 'IDCoercible | None'=None, note: 'str | None'=None, offset_days: 'float | None'=None, participants: 'Iterable[PlannedParticipantInput] | None'=None, after_plan: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdatePointLayerInput(BaseModel):
    """Retune a point layer after creation -- above all, switch or republish its colour picker"""
    id: ID
    color_bys: tuple[LabelColorByInput, ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None)
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None)
    filter_bys: tuple[LabelFilterByInput, ...] | None = Field(validation_alias=AliasChoices('filter_bys', 'filterBys'), serialization_alias='filterBys', default=None)
    active_filter_bys: tuple[int, ...] | None = Field(validation_alias=AliasChoices('active_filter_bys', 'activeFilterBys'), serialization_alias='activeFilterBys', default=None)
    size_column: str | None = Field(validation_alias=AliasChoices('size_column', 'sizeColumn'), serialization_alias='sizeColumn', default=None)
    point_size: float | None = Field(validation_alias=AliasChoices('point_size', 'pointSize'), serialization_alias='pointSize', default=None)
    colormap: ColorMap | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', color_bys: 'Iterable[LabelColorByInput] | None'=None, active_color_by: 'int | None'=None, filter_bys: 'Iterable[LabelFilterByInput] | None'=None, active_filter_bys: 'Iterable[int] | None'=None, size_column: 'str | None'=None, point_size: 'float | None'=None, colormap: 'ColorMap | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdatePointsChartLayerInput(BaseModel):
    """Retune a points layer: plot other columns, or another table lens' rows, or change how they are drawn"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    color: tuple[float, ...] | None = None
    mark: ChartMark | None = None
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    marker_size: float | None = Field(validation_alias=AliasChoices('marker_size', 'markerSize'), serialization_alias='markerSize', default=None)
    marker_shape: ChartMarkerShape | None = Field(validation_alias=AliasChoices('marker_shape', 'markerShape'), serialization_alias='markerShape', default=None)
    value_min: float | None = Field(validation_alias=AliasChoices('value_min', 'valueMin'), serialization_alias='valueMin', default=None)
    value_max: float | None = Field(validation_alias=AliasChoices('value_max', 'valueMax'), serialization_alias='valueMax', default=None)
    autoscale: bool | None = None
    id: ID
    lens: ID | None = None
    x_column: str | None = Field(validation_alias=AliasChoices('x_column', 'xColumn'), serialization_alias='xColumn', default=None)
    y_column: str | None = Field(validation_alias=AliasChoices('y_column', 'yColumn'), serialization_alias='yColumn', default=None)
    z_column: str | None = Field(validation_alias=AliasChoices('z_column', 'zColumn'), serialization_alias='zColumn', default=None)
    clear_z_column: Annotated[bool | None, GraphQLDefault('False')] = Field(validation_alias=AliasChoices('clear_z_column', 'clearZColumn'), serialization_alias='clearZColumn', default=None)
    'Default: False'

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, marker_size: 'float | None'=None, marker_shape: 'ChartMarkerShape | None'=None, value_min: 'float | None'=None, value_max: 'float | None'=None, autoscale: 'bool | None'=None, id: 'IDCoercible', lens: 'IDCoercible | None'=None, x_column: 'str | None'=None, y_column: 'str | None'=None, z_column: 'str | None'=None, clear_z_column: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateProjectInput(BaseModel):
    """Rename or redescribe a project"""
    id: ID
    name: str | None = None
    description: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateProtocolInput(BaseModel):
    """Edit a protocol: the save is its next version; recorded events keep the version they followed"""
    id: ID
    name: str | None = None
    description: str | None = None
    document: Descendants | None = None
    roles: tuple[RoleInput, ...] | None = None
    parameters: tuple[ParameterInput, ...] | None = None
    action: str | None = None
    change: str | None = None
    symbol: str | None = None
    setup_need: SetupNeedInput | None = Field(validation_alias=AliasChoices('setup_need', 'setupNeed'), serialization_alias='setupNeed', default=None)
    needs_no_setup: Annotated[bool | None, GraphQLDefault('False')] = Field(validation_alias=AliasChoices('needs_no_setup', 'needsNoSetup'), serialization_alias='needsNoSetup', default=None)
    'Default: False'
    duration_minutes: float | None = Field(validation_alias=AliasChoices('duration_minutes', 'durationMinutes'), serialization_alias='durationMinutes', default=None)
    thing_slots: tuple[ThingSlotInput, ...] | None = Field(validation_alias=AliasChoices('thing_slots', 'thingSlots'), serialization_alias='thingSlots', default=None)

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None, document: 'DescendantsCoercible | None'=None, roles: 'Iterable[RoleInput] | None'=None, parameters: 'Iterable[ParameterInput] | None'=None, action: 'str | None'=None, change: 'str | None'=None, symbol: 'str | None'=None, setup_need: 'SetupNeedInput | None'=None, needs_no_setup: 'bool | None'=None, duration_minutes: 'float | None'=None, thing_slots: 'Iterable[ThingSlotInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateSceneInput(BaseModel):
    """Input for setting a scene's viewer preferences. Every field is optional and an omitted one is left alone, so a client may set one preference without restating the others"""
    id: ID = Field(description='The ID of the scene to update')
    preferred_view: PreferredView | None = Field(validation_alias=AliasChoices('preferred_view', 'preferredView'), serialization_alias='preferredView', default=None)
    background_color: tuple[float, ...] | None = Field(validation_alias=AliasChoices('background_color', 'backgroundColor'), serialization_alias='backgroundColor', default=None)

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', preferred_view: 'PreferredView | None'=None, background_color: 'Iterable[float] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateScheduleTemplateInput(BaseModel):
    """Edit a schedule; plans made from it stay as they are"""
    id: ID
    name: str | None = None
    description: str | None = None
    steps: tuple[ScheduleStepInput, ...] | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None, steps: 'Iterable[ScheduleStepInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateSeriesChartLayerInput(BaseModel):
    """Retune a series: read another value column, or another table lens, against the chart's axis"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    color: tuple[float, ...] | None = None
    mark: ChartMark | None = None
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    marker_size: float | None = Field(validation_alias=AliasChoices('marker_size', 'markerSize'), serialization_alias='markerSize', default=None)
    marker_shape: ChartMarkerShape | None = Field(validation_alias=AliasChoices('marker_shape', 'markerShape'), serialization_alias='markerShape', default=None)
    value_min: float | None = Field(validation_alias=AliasChoices('value_min', 'valueMin'), serialization_alias='valueMin', default=None)
    value_max: float | None = Field(validation_alias=AliasChoices('value_max', 'valueMax'), serialization_alias='valueMax', default=None)
    autoscale: bool | None = None
    id: ID
    lens: ID | None = None
    value_column: str | None = Field(validation_alias=AliasChoices('value_column', 'valueColumn'), serialization_alias='valueColumn', default=None)

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, marker_size: 'float | None'=None, marker_shape: 'ChartMarkerShape | None'=None, value_min: 'float | None'=None, value_max: 'float | None'=None, autoscale: 'bool | None'=None, id: 'IDCoercible', lens: 'IDCoercible | None'=None, value_column: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateSetupInput(BaseModel):
    """Input for renaming or describing a setup. Unset fields stay"""
    id: ID
    name: str | None = None
    category: str | None = None
    description: str | None = None
    thing: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, category: 'str | None'=None, description: 'str | None'=None, thing: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateSparseDatasetInput(BaseModel):
    """Input for renaming or redescribing a sparse dataset"""
    id: ID
    name: str | None = None
    description: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateTableDatasetInput(BaseModel):
    """Input for renaming or redescribing a table dataset. These two fields are the whole of what is editable: the store, the declared columns and the coordinate system derived from them are fixed at creation, and a recomputation is a new table"""
    id: ID
    name: str | None = None
    description: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateTraceChartLayerInput(BaseModel):
    """Retune a trace: draw another array lens along the chart's axis, or change how it is drawn"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    color: tuple[float, ...] | None = None
    mark: ChartMark | None = None
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    marker_size: float | None = Field(validation_alias=AliasChoices('marker_size', 'markerSize'), serialization_alias='markerSize', default=None)
    marker_shape: ChartMarkerShape | None = Field(validation_alias=AliasChoices('marker_shape', 'markerShape'), serialization_alias='markerShape', default=None)
    value_min: float | None = Field(validation_alias=AliasChoices('value_min', 'valueMin'), serialization_alias='valueMin', default=None)
    value_max: float | None = Field(validation_alias=AliasChoices('value_max', 'valueMax'), serialization_alias='valueMax', default=None)
    autoscale: bool | None = None
    id: ID
    lens: ID | None = None

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, color: 'Iterable[float] | None'=None, mark: 'ChartMark | None'=None, line_width: 'float | None'=None, marker_size: 'float | None'=None, marker_shape: 'ChartMarkerShape | None'=None, value_min: 'float | None'=None, value_max: 'float | None'=None, autoscale: 'bool | None'=None, id: 'IDCoercible', lens: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateTrackLayerInput(BaseModel):
    """Retune a track layer after creation -- its line width, its colouring column and the compositing it takes part in"""
    id: ID
    color_by_column: str | None = Field(validation_alias=AliasChoices('color_by_column', 'colorByColumn'), serialization_alias='colorByColumn', default=None)
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    tail_window: int | None = Field(validation_alias=AliasChoices('tail_window', 'tailWindow'), serialization_alias='tailWindow', default=None)
    colormap: ColorMap | None = None
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', color_by_column: 'str | None'=None, line_width: 'float | None'=None, tail_window: 'int | None'=None, colormap: 'ColorMap | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateTransformationInput(BaseModel):
    """Input for refining an edge's parameters. The refinement is recorded in the edge's provenance, which is what tells an ROI its chain has moved"""
    id: ID
    name: str | None = None
    part: int | None = None
    scale: tuple[float, ...] | None = None
    translation: tuple[float, ...] | None = None
    affine: tuple[tuple[float, ...], ...] | None = None
    validity: PlacementValidity | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, part: 'int | None'=None, scale: 'Iterable[float] | None'=None, translation: 'Iterable[float] | None'=None, affine: 'Iterable[Iterable[float]] | None'=None, validity: 'PlacementValidity | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ValueHistogramInput(ValueHistogramInputTrait, BaseModel):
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

class ValueMeaningInput(BaseModel):
    """What the values at the anchor's coordinates are of, where they are not simply how much signal there was"""
    quantity: ValueQuantity
    unit: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class Vec3Input(BaseModel):
    """A 3D vector representing a point or offset in space."""
    x: float | None = None
    y: float | None = None
    z: float | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')

class WaveplateNominalInput(BaseModel):
    """What WAVEPLATE is sold as. Published for codegen; the wire type is the flat NominalInput"""
    retardance: float | None = Field(default=None, description="Retardance in waves: a waveplate's, or a phase ring's")
    model_config = ConfigDict(frozen=True, extra='forbid')

class WindowInput(BaseModel):
    """Input type for a window along one axis of a container that is not an array: the positions kept, by value"""
    axis: str
    min: float | None = None
    max: float | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
AddManyToCollaborationInput.model_rebuild()
AnimationFilter.model_rebuild()
AnimationWaypointInput.model_rebuild()
AnnotationCollectionDerivedFromInput.model_rebuild()
AnnotationCollectionFilter.model_rebuild()
AnnotationDerivedFromInput.model_rebuild()
AnnotationFilter.model_rebuild()
AnnotationSpecInput.model_rebuild()
ApertureElementInput.model_rebuild()
ApertureSettingsInput.model_rebuild()
ArrayDatasetFilter.model_rebuild()
AtlasFilter.model_rebuild()
AxisConstraintInput.model_rebuild()
BeamSplitterElementInput.model_rebuild()
BeamSplitterSettingsInput.model_rebuild()
BehaviourInputEach.model_rebuild()
BehaviourInputFluoresces.model_rebuild()
BehaviourInputIdentifiable.model_rebuild()
BehaviourInputOrderable.model_rebuild()
BehaviourInputRelates.model_rebuild()
BehaviourInputStains.model_rebuild()
BehaviourInputStorable.model_rebuild()
BlockInput.model_rebuild()
ByDimensionTransformInput.model_rebuild()
CCDElementInput.model_rebuild()
CameraSettingsInput.model_rebuild()
ChangerSettingsInput.model_rebuild()
ChangerSlotInput.model_rebuild()
ChannelSpectrumInput.model_rebuild()
ChartFilter.model_rebuild()
ChartLayerFilter.model_rebuild()
ClassMentionFilter.model_rebuild()
ColumnColorByInput.model_rebuild()
ColumnInput.model_rebuild()
CommitImportInput.model_rebuild()
CoordinateAnchorFilter.model_rebuild()
CoordinateAnchorInput.model_rebuild()
CoordinateSystemDerivedFromInput.model_rebuild()
CoordinateSystemFilter.model_rebuild()
CreateAnnotationCollectionInput.model_rebuild()
CreateAnnotationLayerInput.model_rebuild()
CreateAnnotationLensInput.model_rebuild()
CreateArrayDatasetInput.model_rebuild()
CreateChartInput.model_rebuild()
CreateClassMentionInput.model_rebuild()
CreateCoordinateSystemInput.model_rebuild()
CreateDerivedAnnotationCollectionInput.model_rebuild()
CreateDerivedArrayDatasetInput.model_rebuild()
CreateDerivedFixtureInput.model_rebuild()
CreateDerivedMeshCollectionInput.model_rebuild()
CreateDerivedNetworkCollectionInput.model_rebuild()
CreateDerivedSparseDatasetInput.model_rebuild()
CreateDerivedTableDatasetInput.model_rebuild()
CreateFixtureInput.model_rebuild()
CreateFixtureLensInput.model_rebuild()
CreateGridFromCoordinateSystemInput.model_rebuild()
CreateInstanceMentionInput.model_rebuild()
CreateLabelLayerInput.model_rebuild()
CreateLayerInput.model_rebuild()
CreateLensInput.model_rebuild()
CreateMeshCollectionInput.model_rebuild()
CreateMeshLayerInput.model_rebuild()
CreateMeshLensInput.model_rebuild()
CreateNetworkCollectionInput.model_rebuild()
CreateNetworkLayerInput.model_rebuild()
CreateNetworkLensInput.model_rebuild()
CreatePhasorLayerInput.model_rebuild()
CreatePlannedEventInput.model_rebuild()
CreatePointLayerInput.model_rebuild()
CreateProtocolInput.model_rebuild()
CreateScalarDatasetsInput.model_rebuild()
CreateSceneFromCoordinateSystemInput.model_rebuild()
CreateSceneInput.model_rebuild()
CreateScheduleTemplateInput.model_rebuild()
CreateSparseDatasetInput.model_rebuild()
CreateSparseLensInput.model_rebuild()
CreateTableDatasetInput.model_rebuild()
CreateTableLensInput.model_rebuild()
CreateTransformationInput.model_rebuild()
CtCustomComponentInput.model_rebuild()
CtDetectorSettingsInput.model_rebuild()
CtFilterSettingsInput.model_rebuild()
CtGantrySettingsInput.model_rebuild()
CtHardwareInput.model_rebuild()
CtInstrumentInput.model_rebuild()
CtScannerSettingsInput.model_rebuild()
CtStateInput.model_rebuild()
CtTableSettingsInput.model_rebuild()
CtTubeSettingsInput.model_rebuild()
CustomConfigInput.model_rebuild()
CustomElementInput.model_rebuild()
CustomSettingsInput.model_rebuild()
DataArrayFilter.model_rebuild()
DatasetDerivedFromInput.model_rebuild()
DesignProjectInput.model_rebuild()
DetectorConfigInput.model_rebuild()
DetectorElementInput.model_rebuild()
DetectorSettingsInput.model_rebuild()
DeviceComponentInput.model_rebuild()
DeviceComponentStateInput.model_rebuild()
DeviceStateInput.model_rebuild()
DimensionPartInput.model_rebuild()
DisperserSettingsInput.model_rebuild()
ElementConfigInput.model_rebuild()
ElementStateInput.model_rebuild()
EmApertureSettingsInput.model_rebuild()
EmCorrectorSettingsInput.model_rebuild()
EmCustomComponentInput.model_rebuild()
EmDetectorSettingsInput.model_rebuild()
EmEnergyFilterSettingsInput.model_rebuild()
EmInstrumentInput.model_rebuild()
EmIonColumnSettingsInput.model_rebuild()
EmLensSettingsInput.model_rebuild()
EmMicroscopeSettingsInput.model_rebuild()
EmMonochromatorSettingsInput.model_rebuild()
EmPhasePlateSettingsInput.model_rebuild()
EmRecordingInput.model_rebuild()
EmSourceSettingsInput.model_rebuild()
EmSpecimenSettingsInput.model_rebuild()
EmStageSettingsInput.model_rebuild()
EnsureEntityKindInput.model_rebuild()
EntityFilter.model_rebuild()
EntityKindFilter.model_rebuild()
EventFilter.model_rebuild()
EventRuleInput.model_rebuild()
ExportLineageInput.model_rebuild()
FilterConfigInput.model_rebuild()
FilterElementInput.model_rebuild()
FilterNominalInput.model_rebuild()
FilterSettingsInput.model_rebuild()
FixtureFilter.model_rebuild()
GridFilter.model_rebuild()
HoldInput.model_rebuild()
IdentitySearchInput.model_rebuild()
InstanceMentionFilter.model_rebuild()
InstrumentInput.model_rebuild()
LampElementInput.model_rebuild()
LampSettingsInput.model_rebuild()
LaserElementInput.model_rebuild()
LaserSettingsInput.model_rebuild()
LayerFilter.model_rebuild()
LayerNodeInput.model_rebuild()
LensBoxInput.model_rebuild()
LensDerivedFromInput.model_rebuild()
LensElementInput.model_rebuild()
LensFilter.model_rebuild()
LensSettingsInput.model_rebuild()
LightPathInput.model_rebuild()
LightPathInstrumentInput.model_rebuild()
LightPortInput.model_rebuild()
LoopInput.model_rebuild()
MeasuredArrayDatasetFilter.model_rebuild()
MeasuredInput.model_rebuild()
MeshCollectionDerivedFromInput.model_rebuild()
MeshCollectionFilter.model_rebuild()
MeshObjectDerivedFromInput.model_rebuild()
MirrorElementInput.model_rebuild()
MirrorSettingsInput.model_rebuild()
ModulatorSettingsInput.model_rebuild()
MrCoilSettingsInput.model_rebuild()
MrCustomComponentInput.model_rebuild()
MrGradientSettingsInput.model_rebuild()
MrInstrumentInput.model_rebuild()
MrMagnetSettingsInput.model_rebuild()
MrPulseTrainInput.model_rebuild()
MrScannerSettingsInput.model_rebuild()
MrShimSettingsInput.model_rebuild()
MrTableSettingsInput.model_rebuild()
NetworkCollectionFilter.model_rebuild()
NominalInput.model_rebuild()
ObjectiveElementInput.model_rebuild()
ObjectiveSettingsInput.model_rebuild()
OptikitStateInput.model_rebuild()
OtherElementInput.model_rebuild()
OtherSourceElementInput.model_rebuild()
PartFilter.model_rebuild()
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
PhasePlateSettingsInput.model_rebuild()
PhasorTransferInput.model_rebuild()
PieceInput.model_rebuild()
PiecesValueInput.model_rebuild()
PinholeElementInput.model_rebuild()
PinholeSettingsInput.model_rebuild()
PlannedEventFilter.model_rebuild()
PolarizerElementInput.model_rebuild()
PolarizerSettingsInput.model_rebuild()
Pose3DInput.model_rebuild()
ProjectFilter.model_rebuild()
ProtocolFilter.model_rebuild()
ReadInput.model_rebuild()
ReadoutDraftInput.model_rebuild()
ReadoutMeasureInput.model_rebuild()
ReconstructionInput.model_rebuild()
RegistrationPathInput.model_rebuild()
RigAmplifierSettingsInput.model_rebuild()
RigBathSettingsInput.model_rebuild()
RigCustomComponentInput.model_rebuild()
RigDigitizerSettingsInput.model_rebuild()
RigElectrodeSettingsInput.model_rebuild()
RigHeadstageSettingsInput.model_rebuild()
RigInstrumentInput.model_rebuild()
RigStimulatorSettingsInput.model_rebuild()
RoutineInput.model_rebuild()
SampleElementInput.model_rebuild()
SampleSettingsInput.model_rebuild()
ScalarDatasetFilter.model_rebuild()
ScannerSettingsInput.model_rebuild()
SceneSnapshotFilter.model_rebuild()
ScheduleStepInput.model_rebuild()
SetupFilter.model_rebuild()
ShutterElementInput.model_rebuild()
SourceNominalInput.model_rebuild()
StageConfigInput.model_rebuild()
StageSettingsInput.model_rebuild()
SumValueInput.model_rebuild()
TableDatasetDerivedFromInput.model_rebuild()
TableDatasetFilter.model_rebuild()
TransformationFilter.model_rebuild()
WaveplateElementInput.model_rebuild()
WaveplateSettingsInput.model_rebuild()
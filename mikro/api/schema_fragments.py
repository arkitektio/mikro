from datetime import datetime
from kanne.scalars import Angle, Capacitance, Duration, ElectricCharge, ElectricCurrent, ElectricPotential, ElectricalResistance, Frequency, GenericQuantity, Length, MagneticFluxDensity, Power, Temperature, Unit
from kursiv import Descendants
from mikro.scalars import ByteCount, DerivationKey
from mikro.traits import AnnotationTrait, ChartTrait, CoordinateSystemTrait, DataArrayTrait, DatasetTrait, FileTrait, GridTrait, HasDownloadAccessor, HasMediaDownloadAccessor, HasParquestStoreTrait, HasParquetStoreAccesor, HasZarrStoreAccessor, Lensable, MeshCollectionTrait, MikroFetchable, NetworkCollectionTrait, SceneTrait, SparseDatasetTrait, TableDatasetLensTrait, TransformationTrait
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Any, ClassVar, Literal
from .schema_enums import AllocationStatus, AnnotationKind, AnnotationRelation, AxisType, BehaviourType, BlindHide, BlockKind, BlockOrder, BoundSide, ChartLayerKind, ChartLayout, ChartMark, ChartMarkerShape, ClaimKind, ClampMode, ClassVerb, ColorMap, ColorSourceKind, ColumnControl, ColumnRole, Combination, CtAcquisitionKind, CtComponentKind, CtDetectorType, CtReconstructionMethod, DerivedSource, DescriptorOperator, DetectorMode, Easing, ElementKind, EmAberration, EmComponentKind, EmDetectorType, EmEmitterType, EmLensRole, EmMode, EmRemovalMethod, EmSignal, EntityGraphEdgeKind, EntityGraphNodeKind, EventCategory, FeatureCardinality, FrameRelation, GraphTarget, GridLayerKind, HeldRelation, ImportOutcome, ImportState, InstanceVerb, InstrumentKind, InstrumentModality, KindCategory, KindSource, KnownBy, LayerKind, LensKind, LightRole, LineageEdgeKind, LineageNodeKind, MeshShading, MrAcquisitionKind, MrCoilType, MrComponentKind, MrNucleus, MrPreparation, MrScanningSequence, MrSpoiling, MrSteadyState, MrStepKind, MrTrajectory, Origin, ParameterType, PartKind, PartScope, PathElementKind, PathElementSubkind, PathVia, PhasorColorMode, PhasorCursorKind, PlacementState, PlacementValidity, PlanStatus, PreferredView, ProjectionMode, ReadoutAggregate, ReadoutPick, ReadoutSource, RigComponentKind, RigElectrodeType, RoleDirection, RuleMode, ScaleMethod, SettingsKind, SparseDatasetSpec, StatedBasis, StatedKind, StatedTrust, TransformInvariance, TransformKind, VolumeRole

class DeviceStateSettings(BaseModel):
    """One named device setting, exactly one value slot filled"""
    typename: Literal['Setting'] = Field(alias='__typename', default='Setting', exclude=True)
    name: str
    quantity: GenericQuantity | None = Field(default=None)
    number: float | None = Field(default=None)
    text: str | None = Field(default=None)
    flag: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class DeviceState(MikroFetchable, BaseModel):
    """One hardware device's recorded state"""
    typename: Literal['DeviceState'] = Field(alias='__typename', default='DeviceState', exclude=True)
    label: str
    "The device's identity in the setup, e.g. 'filter-wheel-1'"
    kind: str | None = Field(default=None)
    "A free-form device kind, e.g. 'laser', 'amplifier', 'coil'"
    settings: tuple[DeviceStateSettings, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for DeviceState"""
        document = 'fragment DeviceState on DeviceState {\n  label\n  kind\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}'
        name = 'DeviceState'
        type = 'DeviceState'

class ElementStateSettings(BaseModel):
    """One named device setting, exactly one value slot filled"""
    typename: Literal['Setting'] = Field(alias='__typename', default='Setting', exclude=True)
    name: str
    quantity: GenericQuantity | None = Field(default=None)
    number: float | None = Field(default=None)
    text: str | None = Field(default=None)
    flag: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class ElementState(MikroFetchable, BaseModel):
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
        """Meta class for ElementState"""
        document = 'fragment ElementState on ElementState {\n  element\n  kind\n  engaged\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  on\n  power\n  wavelength\n  repetitionRate\n  intensity\n  open\n  transmission\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  correctionCollar\n  iris\n  focalLength\n  transmittance\n  tiltX\n  tiltY\n  rFraction\n  diameter\n  angle\n  retardance\n  __typename\n}'
        name = 'ElementState'
        type = 'ElementState'

class MrPulseTrainStepsBase(BaseModel):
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

class MrPulseTrainStepsBaseMrDiffuseStep(MrPulseTrainStepsBase, BaseModel):
    """The diffusion gradients' timing. How strong and which way is the state's `diffusion`, per volume"""
    typename: Literal['MrDiffuseStep'] = Field(alias='__typename', default='MrDiffuseStep', exclude=True)
    gradient_duration: Duration | None = Field(default=None, alias='gradientDuration')
    gradient_separation: Duration | None = Field(default=None, alias='gradientSeparation')

class MrPulseTrainStepsBaseMrExciteStep(MrPulseTrainStepsBase, BaseModel):
    """Tips the magnetization: the start of the signal"""
    typename: Literal['MrExciteStep'] = Field(alias='__typename', default='MrExciteStep', exclude=True)
    flip_angle: Angle | None = Field(default=None, alias='flipAngle')
    variable_flip_angle: bool | None = Field(default=None, alias='variableFlipAngle')
    thickness: Length | None = Field(default=None)

class MrPulseTrainStepsBaseMrPrepareStep(MrPulseTrainStepsBase, BaseModel):
    """Prepares the magnetization before the excitation"""
    typename: Literal['MrPrepareStep'] = Field(alias='__typename', default='MrPrepareStep', exclude=True)
    preparation: MrPreparation
    flip_angle: Angle | None = Field(default=None, alias='flipAngle')

class MrPulseTrainStepsBaseMrReadStep(MrPulseTrainStepsBase, BaseModel):
    """Reads the signal: one echo"""
    typename: Literal['MrReadStep'] = Field(alias='__typename', default='MrReadStep', exclude=True)
    trajectory: MrTrajectory | None = Field(default=None)
    pixel_bandwidth: Frequency | None = Field(default=None, alias='pixelBandwidth')
    echo_train_length: int | None = Field(default=None, alias='echoTrainLength')
    partial_fourier: bool | None = Field(default=None, alias='partialFourier')
    partial_fourier_fraction: float | None = Field(default=None, alias='partialFourierFraction')

class MrPulseTrainStepsBaseMrRefocusStep(MrPulseTrainStepsBase, BaseModel):
    """Turns the spins back into phase: what makes a spin echo"""
    typename: Literal['MrRefocusStep'] = Field(alias='__typename', default='MrRefocusStep', exclude=True)
    flip_angle: Angle | None = Field(default=None, alias='flipAngle')

class MrPulseTrainStepsBaseMrSpoilStep(MrPulseTrainStepsBase, BaseModel):
    """Destroys what transverse magnetization is left"""
    typename: Literal['MrSpoilStep'] = Field(alias='__typename', default='MrSpoilStep', exclude=True)
    spoiling: MrSpoiling | None = Field(default=None)

class MrPulseTrainStepsBaseCatchAll(MrPulseTrainStepsBase, BaseModel):
    """Catch all class for MrPulseTrainStepsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class MrPulseTrain(MikroFetchable, BaseModel):
    """What was done to the spins, in order: one repetition, repeated every `repetitionTime`"""
    typename: Literal['MrPulseTrain'] = Field(alias='__typename', default='MrPulseTrain', exclude=True)
    averages: float | None = Field(default=None)
    steady_state: MrSteadyState | None = Field(default=None, alias='steadyState')
    without: tuple[MrPreparation, ...]
    steps: tuple[Annotated[MrPulseTrainStepsBaseMrDiffuseStep | MrPulseTrainStepsBaseMrExciteStep | MrPulseTrainStepsBaseMrPrepareStep | MrPulseTrainStepsBaseMrReadStep | MrPulseTrainStepsBaseMrRefocusStep | MrPulseTrainStepsBaseMrSpoilStep, Field(discriminator='typename')] | MrPulseTrainStepsBaseCatchAll, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for MrPulseTrain"""
        document = 'fragment MrPulseTrain on MrPulseTrain {\n  averages\n  steadyState\n  without\n  steps {\n    __typename\n    kind\n    at\n    duration\n    component\n    inferred\n    ... on MrPrepareStep {\n      preparation\n      flipAngle\n    }\n    ... on MrExciteStep {\n      flipAngle\n      variableFlipAngle\n      thickness\n    }\n    ... on MrRefocusStep {\n      flipAngle\n    }\n    ... on MrDiffuseStep {\n      gradientDuration\n      gradientSeparation\n    }\n    ... on MrReadStep {\n      trajectory\n      pixelBandwidth\n      echoTrainLength\n      partialFourier\n      partialFourierFraction\n    }\n    ... on MrSpoilStep {\n      spoiling\n    }\n  }\n  __typename\n}'
        name = 'MrPulseTrain'
        type = 'MrPulseTrain'

class CameraState(MikroFetchable, BaseModel):
    """Where a viewer's camera is in a scene, and how it is looking at it. Carries a flat cross-section view and a volumetric projection view of one position, so a single pose serves both and `Scene.preferredView` picks which is used. Every number is read against the scene's world coordinate system, whose axes carry the units"""
    typename: Literal['CameraState'] = Field(alias='__typename', default='CameraState', exclude=True)
    position: Any
    "Where the camera is centred, keyed by the world's axis names. Keyed rather than a positional list because the world's axes are named and a tour through a timelapse moves in t as much as in z -- a list would silently depend on axis order. Axes the pose does not name are left wherever the viewer already had them."
    cross_section_orientation: tuple[float, ...] | None = Field(default=None, alias='crossSectionOrientation')
    "The flat view's orientation, as a quaternion. Null to leave it to the viewer."
    cross_section_scale: float | None = Field(default=None, alias='crossSectionScale')
    "The flat view's zoom, in world units per screen pixel. Null to leave it to the viewer."
    projection_orientation: tuple[float, ...] | None = Field(default=None, alias='projectionOrientation')
    "The volumetric view's orientation, as a quaternion. Null to leave it to the viewer."
    projection_scale: float | None = Field(default=None, alias='projectionScale')
    "The volumetric view's zoom, in world units per screen pixel. Null to leave it to the viewer."
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for CameraState"""
        document = 'fragment CameraState on CameraState {\n  position\n  crossSectionOrientation\n  crossSectionScale\n  projectionOrientation\n  projectionScale\n  __typename\n}'
        name = 'CameraState'
        type = 'CameraState'

class AnnotationCollectionRef(MikroFetchable, BaseModel):
    """A named set of human-drawn annotations, owning the coordinate system they are drawn in. The CRUD counterpart of a table dataset's machine-produced rows: shapes a person draws and edits, sharing one drawing space and one registration story"""
    __identifier__: ClassVar[Literal['@mikro/annotationcollection']] = '@mikro/annotationcollection'
    typename: Literal['AnnotationCollection'] = Field(alias='__typename', default='AnnotationCollection', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for AnnotationCollectionRef"""
        document = 'fragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}'
        name = 'AnnotationCollectionRef'
        type = 'AnnotationCollection'

class AnnotationSourceLensBase(BaseModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    id: ID
    model_config = ConfigDict(frozen=True)

class AnnotationSourceLensBaseAnnotationLens(AnnotationSourceLensBase, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class AnnotationSourceLensBaseArrayLens(AnnotationSourceLensBase, Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class AnnotationSourceLensBaseFixtureLens(AnnotationSourceLensBase, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class AnnotationSourceLensBaseMeshLens(AnnotationSourceLensBase, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class AnnotationSourceLensBaseNetworkLens(AnnotationSourceLensBase, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class AnnotationSourceLensBaseSparseLens(AnnotationSourceLensBase, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class AnnotationSourceLensBaseTableLens(AnnotationSourceLensBase, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class AnnotationSourceLensBaseCatchAll(AnnotationSourceLensBase, BaseModel):
    """Catch all class for AnnotationSourceLensBase"""
    typename: str = Field(alias='__typename', exclude=True)

class AnnotationSourceSource(AnnotationTrait, BaseModel):
    """A human-drawn shape in an annotation collection's coordinate system. It belongs to the collection, not to a scene: delete the scene and the annotation survives"""
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    id: ID
    name: str
    kind: AnnotationKind
    model_config = ConfigDict(frozen=True)

class AnnotationSourceChild(AnnotationTrait, BaseModel):
    """A human-drawn shape in an annotation collection's coordinate system. It belongs to the collection, not to a scene: delete the scene and the annotation survives"""
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    id: ID
    name: str
    kind: AnnotationKind
    model_config = ConfigDict(frozen=True)

class AnnotationSource(MikroFetchable, BaseModel):
    """One thing a shape was made from: a shape (refined, converted, split, merged) or, for a JUDGED shape, a lens the person looked at. A record of the act, never an edge in space -- both shapes are placed by their collections, and editing either afterwards changes nothing here"""
    typename: Literal['AnnotationSource'] = Field(alias='__typename', default='AnnotationSource', exclude=True)
    id: ID
    relation: AnnotationRelation | None = Field(default=None)
    'How the child came from the source shape. Null on a lens source'
    lens: Annotated[AnnotationSourceLensBaseAnnotationLens | AnnotationSourceLensBaseArrayLens | AnnotationSourceLensBaseFixtureLens | AnnotationSourceLensBaseMeshLens | AnnotationSourceLensBaseNetworkLens | AnnotationSourceLensBaseSparseLens | AnnotationSourceLensBaseTableLens, Field(discriminator='typename')] | AnnotationSourceLensBaseCatchAll | None = Field(default=None)
    '(JUDGED shapes) The lens the person judged the shape on: the channel or layer they looked at'
    reason: str | None = Field(default=None)
    'A free-form note on why or how, if one was given'
    created_at: datetime = Field(alias='createdAt')
    'When the child was made from the source'
    source: AnnotationSourceSource | None = Field(default=None)
    'The shape it was made from. It cannot be deleted while this shape stands, unless the delete cascades to it. Null on a lens source'
    child: AnnotationSourceChild
    'The shape that was made'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for AnnotationSource"""
        document = 'fragment AnnotationSource on AnnotationSource {\n  id\n  relation\n  lens {\n    id\n    __typename\n  }\n  reason\n  createdAt\n  source {\n    id\n    name\n    kind\n    __typename\n  }\n  child {\n    id\n    name\n    kind\n    __typename\n  }\n  __typename\n}'
        name = 'AnnotationSource'
        type = 'AnnotationSource'

class LensPlacementAffine(BaseModel):
    """A whole placement path composed into one affine map, labelled with the axes it is written over. `matrix` is M x (N+1) with rows outermost -- the same layout an AffineTransformation's `affine` uses -- its columns in `inputAxes` order and its last column the translation. **`outputAxes` names only the destination axes the path actually constrains**: a (c,y,x) dataset registered on (y,x) into a (t,z,y,x) world gets two rows, not four, because the registration says nothing about t and z and a zero row there would pin the data at their origin rather than leave it unstated. `total` is whether the map covers every destination axis"""
    typename: Literal['AffinePlacement'] = Field(alias='__typename', default='AffinePlacement', exclude=True)
    matrix: tuple[tuple[float, ...], ...]
    'The composed map, M x (N+1), rows outermost. One row per axis in `outputAxes`, one column per axis in `inputAxes`, plus a final translation column'
    input_axes: tuple[str, ...] = Field(alias='inputAxes')
    "The axes the matrix's columns are in, which is the layer's own source coordinate system's axis order"
    output_axes: tuple[str, ...] = Field(alias='outputAxes')
    "The destination axes the matrix's rows are in, in the world's own axis order. An axis the path says nothing about has no row at all"
    model_config = ConfigDict(frozen=True)

class LensPlacementPathTransformationBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    id: ID
    kind: TransformKind
    model_config = ConfigDict(frozen=True)

class LensPlacementPathTransformationBaseAffineTransformation(LensPlacementPathTransformationBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class LensPlacementPathTransformationBaseByDimensionTransformation(LensPlacementPathTransformationBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class LensPlacementPathTransformationBaseIdentityTransformation(LensPlacementPathTransformationBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class LensPlacementPathTransformationBaseMapAxisTransformation(LensPlacementPathTransformationBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class LensPlacementPathTransformationBaseRotationTransformation(LensPlacementPathTransformationBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class LensPlacementPathTransformationBaseScaleTransformation(LensPlacementPathTransformationBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class LensPlacementPathTransformationBaseSequenceTransformation(LensPlacementPathTransformationBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class LensPlacementPathTransformationBaseTranslationTransformation(LensPlacementPathTransformationBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class LensPlacementPathTransformationBaseUnmappableTransformation(LensPlacementPathTransformationBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class LensPlacementPathTransformationBaseCatchAll(LensPlacementPathTransformationBase, BaseModel):
    """Catch all class for LensPlacementPathTransformationBase"""
    typename: str = Field(alias='__typename', exclude=True)

class LensPlacementPath(BaseModel):
    """One step of a placement path: a transformation edge, plus whether it is traversed against its stored direction. Each step carries its own map, its own `validity` and its own `invariance`, which is what this shape is for -- a client that only wants the composed answer should ask the layer for `asAffine` instead of composing these itself"""
    typename: Literal['PlacementStep'] = Field(alias='__typename', default='PlacementStep', exclude=True)
    inverted: bool
    'True when the edge is traversed output-to-input, so its map must be inverted before composing. Only ever set on a step that has an inverse -- a rank-changing edge and a warp field are never offered backwards'
    transformation: Annotated[LensPlacementPathTransformationBaseAffineTransformation | LensPlacementPathTransformationBaseByDimensionTransformation | LensPlacementPathTransformationBaseIdentityTransformation | LensPlacementPathTransformationBaseMapAxisTransformation | LensPlacementPathTransformationBaseRotationTransformation | LensPlacementPathTransformationBaseScaleTransformation | LensPlacementPathTransformationBaseSequenceTransformation | LensPlacementPathTransformationBaseTranslationTransformation | LensPlacementPathTransformationBaseUnmappableTransformation, Field(discriminator='typename')] | LensPlacementPathTransformationBaseCatchAll
    'The transformation edge this step walks along'
    model_config = ConfigDict(frozen=True)

class LensPlacement(MikroFetchable, BaseModel):
    """Where points of a source land on a lens -- an annotation's vertices, a dataset's voxels: the route from the source's space to the lens' space, and that route composed"""
    typename: Literal['LensPlacement'] = Field(alias='__typename', default='LensPlacement', exclude=True)
    columns: tuple[str, ...]
    "The source axes a point carries, in order: an annotation's vertex components (its `coordinates` give the pinned rest), or every axis of a dataset"
    validity: PlacementValidity
    'The weakest validity on the path'
    problem: str | None = Field(default=None)
    'Why the path does not compose (a singular step walked backwards, a key), naming the edge'
    affine: LensPlacementAffine | None = Field(default=None)
    "The path composed: columns in the source space's axis order, rows in the lens'. Null exactly when `problem` says why"
    path: tuple[LensPlacementPath, ...]
    "Forward into the nearest space both reach, then back out to the lens. Empty when the source lives in the lens' own space"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for LensPlacement"""
        document = 'fragment LensPlacement on LensPlacement {\n  columns\n  validity\n  problem\n  affine {\n    matrix\n    inputAxes\n    outputAxes\n    __typename\n  }\n  path {\n    inverted\n    transformation {\n      id\n      kind\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'LensPlacement'
        type = 'LensPlacement'

class AtlasVolumeDataset(DatasetTrait, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AtlasVolume(MikroFetchable, BaseModel):
    """A dataset of an atlas: a template, or an annotation volume keying its structure table"""
    typename: Literal['AtlasVolume'] = Field(alias='__typename', default='AtlasVolume', exclude=True)
    id: ID
    role: VolumeRole
    resolution: float | None = Field(default=None)
    dataset: AtlasVolumeDataset
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for AtlasVolume"""
        document = 'fragment AtlasVolume on AtlasVolume {\n  id\n  role\n  resolution\n  dataset {\n    id\n    name\n    __typename\n  }\n  __typename\n}'
        name = 'AtlasVolume'
        type = 'AtlasVolume'

class ChartLayerChart(ChartTrait, BaseModel):
    """A composition that shows **how much**: values drawn as position. The counterpart of a scene, which shows **where**: in a scene every screen axis is a world axis, data is placed by the graph's edges and values are drawn as appearance (a colour, a size); in a chart at most one axis is drawn from the world and every other position is a value. Every chart has a world -- the domain its layers' rows live in -- and every layer is placed into it. An **AXIS** chart draws its world, one metric axis with a unit, and lays TRACE, SERIES and ANNOTATION layers along it: a timelapse's intensity against `t`. A **VALUES** chart does not draw its world, which says whose rows -- a table's space, usually its INDEX axis -- and its POINTS and DISTRIBUTION layers draw those rows at the values of the columns they name: nuclei at `area` against `volume`, a histogram of `area` per `condition`. Two layers in one VALUES world are about the same rows (a table and the PCA derived from it). The same table lens may be drawn as a scene, at its `(y, x)` coloured by `area`, and as a chart at `(area, volume)`. A chart names data through lenses and owns none of it; if rotating its view would mix units, it is a chart, and if it would not, a scene"""
    __identifier__: ClassVar[Literal['@mikro/chart']] = '@mikro/chart'
    typename: Literal['Chart'] = Field(alias='__typename', default='Chart', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ChartLayerAsAffineFieldsDataset(DatasetTrait, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class ChartLayerAsAffineFields(BaseModel):
    """One destination axis of a placement given by an array's values: the world coordinate of a source position `x` (a vector over `AffinePlacement.inputAxes`) is `scale * field[inner · x](component) + base · x`, where `field` is the array of `dataset`, read at the fractional position each row of `inner` gives, one row per axis the array is indexed by, and `component` picks the value-axis position of a vector field (null for a scalar one). `inner` and `base` rows hold one coefficient per source axis and a final constant. `base` is the constant offset for a positions field and adds the source position for a DISPLACEMENT field. The array's values are the positions of the sample *centres*; between samples the map interpolates linearly, so a fractional index (a pyramid level's) is still a position. The server never reads the values: fetch the array and evaluate it. A field read along one source axis -- a lookup, the time of each frame -- also states `inputAxis`, `innerScale` and `innerOffset`, and its values strictly increase, so it can be inverted by binary search"""
    typename: Literal['PlacementField'] = Field(alias='__typename', default='PlacementField', exclude=True)
    output_axis: str = Field(alias='outputAxis')
    'The destination axis this field gives'
    inner: tuple[tuple[float, ...], ...]
    'Source position to array position: one row per axis the array is indexed by, one coefficient per source axis plus a constant'
    base: tuple[float, ...]
    'The affine part added to the scaled value: one coefficient per source axis plus a constant. Zero coefficients unless the field holds DISPLACEMENT offsets'
    component: int | None = Field(default=None)
    'The value-axis position of a vector field (COORDINATE or DISPLACEMENT) this axis reads; null for a scalar field'
    scale: float
    "Array value to destination coordinate: the factor, including the unit conversion from the array's values"
    offset: float
    "Array value to destination coordinate: the constant, `base`'s last entry"
    input_axis: str | None = Field(default=None, alias='inputAxis')
    'For a field read along one source axis -- a lookup: that axis. Null otherwise'
    inner_scale: float | None = Field(default=None, alias='innerScale')
    'For a lookup: source index to array index, the factor'
    inner_offset: float | None = Field(default=None, alias='innerOffset')
    'For a lookup: source index to array index, the offset'
    dataset: ChartLayerAsAffineFieldsDataset | None = Field(default=None)
    'The dataset whose values are the map. Read its level-0 store to evaluate the field'
    model_config = ConfigDict(frozen=True)

class ChartLayerAsAffine(BaseModel):
    """A whole placement path composed into one affine map, labelled with the axes it is written over. `matrix` is M x (N+1) with rows outermost -- the same layout an AffineTransformation's `affine` uses -- its columns in `inputAxes` order and its last column the translation. **`outputAxes` names only the destination axes the path actually constrains**: a (c,y,x) dataset registered on (y,x) into a (t,z,y,x) world gets two rows, not four, because the registration says nothing about t and z and a zero row there would pin the data at their origin rather than leave it unstated. `total` is whether the map covers every destination axis"""
    typename: Literal['AffinePlacement'] = Field(alias='__typename', default='AffinePlacement', exclude=True)
    matrix: tuple[tuple[float, ...], ...]
    'The composed map, M x (N+1), rows outermost. One row per axis in `outputAxes`, one column per axis in `inputAxes`, plus a final translation column'
    input_axes: tuple[str, ...] = Field(alias='inputAxes')
    "The axes the matrix's columns are in, which is the layer's own source coordinate system's axis order"
    output_axes: tuple[str, ...] = Field(alias='outputAxes')
    "The destination axes the matrix's rows are in, in the world's own axis order. An axis the path says nothing about has no row at all"
    total: bool
    'Whether `outputAxes` and `fields` together cover every axis of the destination space. False for a partial registration -- an honest map over the axes it names, and silence about the rest'
    fields: tuple[ChartLayerAsAffineFields, ...]
    "The destination axes given by an array's values rather than by a row of `matrix`: the time of each frame of an event-triggered movie, the positions a warp field gives. An axis is in `outputAxes` or here, never both"
    model_config = ConfigDict(frozen=True)

class ChartLayerLensDataset(DatasetTrait, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ChartLayerLens(Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    id: ID
    dataset: ChartLayerLensDataset
    model_config = ConfigDict(frozen=True)

class ChartLayerTableLensWindows(BaseModel):
    """A value window along a named axis of a container that is not an array: the positions kept, by value, with an open side as null"""
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class ChartLayerTableLens(BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[ChartLayerTableLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class ChartLayerTableDataset(HasParquestStoreTrait, TableDatasetLensTrait, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ChartLayerPointsLensWindows(BaseModel):
    """A value window along a named axis of a container that is not an array: the positions kept, by value, with an open side as null"""
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class ChartLayerPointsLens(BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[ChartLayerPointsLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class ChartLayerPointsTable(HasParquestStoreTrait, TableDatasetLensTrait, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ChartLayerDistributionLensWindows(BaseModel):
    """A value window along a named axis of a container that is not an array: the positions kept, by value, with an open side as null"""
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class ChartLayerDistributionLens(BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[ChartLayerDistributionLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class ChartLayerDistributionTable(HasParquestStoreTrait, TableDatasetLensTrait, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ChartLayerAnnotationLensWindows(BaseModel):
    """A value window along a named axis of a container that is not an array: the positions kept, by value, with an open side as null"""
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class ChartLayerAnnotationLens(BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[ChartLayerAnnotationLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class ChartLayerAnnotationCollection(BaseModel):
    """A named set of human-drawn annotations, owning the coordinate system they are drawn in. The CRUD counterpart of a table dataset's machine-produced rows: shapes a person draws and edits, sharing one drawing space and one registration story"""
    __identifier__: ClassVar[Literal['@mikro/annotationcollection']] = '@mikro/annotationcollection'
    typename: Literal['AnnotationCollection'] = Field(alias='__typename', default='AnnotationCollection', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ChartLayerBase(BaseModel):
    """A layer drawn in a chart. It carries view state only. A placed layer's position along the chart's axis -- `pathToWorld`, `asAffine`, `alongAxis`, `placement`, `placementValidity`, `placementInvariance` -- is derived from the graph on read and stored nowhere, so refining one registration moves every layer that looks through it. A value layer is placed the same way -- its rows into the chart's world, which says they are the same rows as the others' -- and drawn at the values of the columns it names. The concrete kind says what the layer reads: TraceChartLayer an array, SeriesChartLayer a table's value column, AnnotationChartLayer drawn marks -- along the chart's axis -- and PointsChartLayer and DistributionChartLayer a table's columns, by their values -- the kind says which, and one chart may hold both"""
    id: ID
    kind: ChartLayerKind
    name: str | None = Field(default=None)
    chart: ChartLayerChart
    visible: bool
    order: int
    opacity: float
    color: tuple[float, ...] | None = Field(default=None)
    'The colour the layer is drawn in, as RGBA. Null lets the viewer choose'
    along_axis: str | None = Field(default=None, alias='alongAxis')
    "The name of the source axis that runs along the chart's axis: for a trace, the axis of its lens the values are read along; for a series, the table's coordinate column; for an annotation layer, the axis of the drawing space that is the chart's own. **Not a setting.** It is the one source axis the composed placement reads the chart's axis from, so it follows the registration: re-register the data by another axis and this changes with no write to the layer. Null when the layer is no longer placed, or is placed by a map that reads the chart's axis from several source axes"
    placement: PlacementState
    "Whether this layer has a place along its chart's axis, and if not, why not. UNREGISTERED is a gap to close; UNMAPPABLE is a fact to badge; CONDITIONAL is a placement to ask again for with `at`. Derived, never stored"
    placement_validity: PlacementValidity = Field(alias='placementValidity')
    "How much this layer's placement is actually known: the weakest edge on its path to the chart's world. Derived, never stored"
    as_affine: ChartLayerAsAffine | None = Field(default=None, alias='asAffine')
    "This layer's whole `pathToWorld` composed into one affine map: a single row, because the chart's world has a single axis. The coefficient on `alongAxis` is the scale from a step along the data to a step along the chart's axis, in the axis's unit, and the last entry is the offset. Derived on read. Null when `pathToWorld` is null; an error when a path exists but does not condense"

class ChartLayerCatch(ChartLayerBase):
    """Catch all class for ChartLayerBase"""
    typename: str = Field(alias='__typename', exclude=True)
    "A layer drawn in a chart. It carries view state only. A placed layer's position along the chart's axis -- `pathToWorld`, `asAffine`, `alongAxis`, `placement`, `placementValidity`, `placementInvariance` -- is derived from the graph on read and stored nowhere, so refining one registration moves every layer that looks through it. A value layer is placed the same way -- its rows into the chart's world, which says they are the same rows as the others' -- and drawn at the values of the columns it names. The concrete kind says what the layer reads: TraceChartLayer an array, SeriesChartLayer a table's value column, AnnotationChartLayer drawn marks -- along the chart's axis -- and PointsChartLayer and DistributionChartLayer a table's columns, by their values -- the kind says which, and one chart may hold both"
    id: ID
    kind: ChartLayerKind
    name: str | None = Field(default=None)
    chart: ChartLayerChart
    visible: bool
    order: int
    opacity: float
    color: tuple[float, ...] | None = Field(default=None)
    'The colour the layer is drawn in, as RGBA. Null lets the viewer choose'
    along_axis: str | None = Field(default=None, alias='alongAxis')
    "The name of the source axis that runs along the chart's axis: for a trace, the axis of its lens the values are read along; for a series, the table's coordinate column; for an annotation layer, the axis of the drawing space that is the chart's own. **Not a setting.** It is the one source axis the composed placement reads the chart's axis from, so it follows the registration: re-register the data by another axis and this changes with no write to the layer. Null when the layer is no longer placed, or is placed by a map that reads the chart's axis from several source axes"
    placement: PlacementState
    "Whether this layer has a place along its chart's axis, and if not, why not. UNREGISTERED is a gap to close; UNMAPPABLE is a fact to badge; CONDITIONAL is a placement to ask again for with `at`. Derived, never stored"
    placement_validity: PlacementValidity = Field(alias='placementValidity')
    "How much this layer's placement is actually known: the weakest edge on its path to the chart's world. Derived, never stored"
    as_affine: ChartLayerAsAffine | None = Field(default=None, alias='asAffine')
    "This layer's whole `pathToWorld` composed into one affine map: a single row, because the chart's world has a single axis. The coefficient on `alongAxis` is the scale from a step along the data to a step along the chart's axis, in the axis's unit, and the last entry is the offset. Derived on read. Null when `pathToWorld` is null; an error when a path exists but does not condense"

class ChartLayerAnnotationChartLayer(ChartLayerBase, BaseModel):
    """A layer that draws an annotation collection's marks in a chart. One layer per collection: per-mark styling lives on the annotations themselves"""
    typename: Literal['AnnotationChartLayer'] = Field(alias='__typename', default='AnnotationChartLayer', exclude=True)
    annotation_lens: ChartLayerAnnotationLens = Field(alias='annotationLens')
    'The annotation lens this layer draws through'
    annotation_collection: ChartLayerAnnotationCollection = Field(alias='annotationCollection')
    "The annotation collection whose marks this layer draws: the container of the lens. Its own coordinate system is the layer's space"

class ChartLayerDistributionChartLayer(ChartLayerBase, BaseModel):
    """A layer that summarises the values of one column of a table lens' rows: a HISTOGRAM (`bins`) or a BOX, over every row or once per value of `groupColumn` -- a condition, a cluster, a long-form channel. The rows are placed in the chart's world; their values are the horizontal axis. Example: the `area` of nuclei, one histogram per `condition`"""
    typename: Literal['DistributionChartLayer'] = Field(alias='__typename', default='DistributionChartLayer', exclude=True)
    distribution_lens: ChartLayerDistributionLens = Field(alias='distributionLens')
    'The table lens whose rows are summarised: the rows its selection keeps'
    distribution_table: ChartLayerDistributionTable = Field(alias='distributionTable')
    'The table dataset whose columns are read: the container of the lens'
    distribution_value_column: str = Field(alias='distributionValueColumn')
    "The numeric column whose values are summarised: the chart's horizontal axis"
    distribution_line_width: float | None = Field(default=None, alias='distributionLineWidth')
    "How thick the outlines are, as a multiple of the chart's default: 1 is the default, 2 twice as thick, 0.5 half. Never pixels -- what the default is on screen is the viewer's. Null lets the viewer choose"
    group_column: str | None = Field(default=None, alias='groupColumn')
    'The column whose values split the rows into one summary each: a text or boolean attribute, a label, a group id, or a long-form CHANNEL coordinate. Null for one summary over every row'
    bins: int | None = Field(default=None)
    'How many bins a HISTOGRAM is cut into. Null lets the viewer choose'
    distribution_value_unit: Unit | None = Field(default=None, alias='distributionValueUnit')
    "The unit of `valueColumn`, as the table declares it: the chart's horizontal axis. Null when the column declares none"
    distribution_mark: ChartMark = Field(alias='distributionMark')
    'How the values are summarised: a HISTOGRAM or a BOX'

class ChartLayerPointsChartLayer(ChartLayerBase, BaseModel):
    """A layer that draws a table lens' rows at the values of its columns: each row a point at (`xColumn`, `yColumn`), and at `zColumn` too for depth -- a scatter. The rows are placed in the chart's world -- whose rows -- and drawn at their values: the position is the measurement, read from the row. A row with a null in a named column is not drawn. MARKERS, or a LINE through the rows sorted along x. Example: nuclei at (`area`, `volume`), through a lens that keeps `area >= 50`"""
    typename: Literal['PointsChartLayer'] = Field(alias='__typename', default='PointsChartLayer', exclude=True)
    points_lens: ChartLayerPointsLens = Field(alias='pointsLens')
    'The table lens whose rows are drawn: the rows its selection keeps'
    points_table: ChartLayerPointsTable = Field(alias='pointsTable')
    'The table dataset whose columns are read: the container of the lens'
    x_column: str = Field(alias='xColumn')
    "The numeric column whose value is a row's horizontal position"
    y_column: str = Field(alias='yColumn')
    "The numeric column whose value is a row's vertical position"
    z_column: str | None = Field(default=None, alias='zColumn')
    "The numeric column whose value is a row's depth, for a three-dimensional scatter. Null for a flat one"
    x_unit: Unit | None = Field(default=None, alias='xUnit')
    "The unit of `xColumn`, as the table declares it: the chart's horizontal axis. Null when the column declares none"
    y_unit: Unit | None = Field(default=None, alias='yUnit')
    "The unit of `yColumn`, as the table declares it: the chart's vertical axis. Null when the column declares none"
    z_unit: Unit | None = Field(default=None, alias='zUnit')
    'The unit of `zColumn`, as the table declares it. Null for a flat scatter or a column that declares none'
    points_mark: ChartMark = Field(alias='pointsMark')
    'How the rows are drawn: MARKERS, or a LINE through them sorted along x'
    points_line_width: float | None = Field(default=None, alias='pointsLineWidth')
    "How thick lines are, as a multiple of the chart's default: 1 is the default, 2 twice as thick, 0.5 half. Never pixels -- what the default is on screen is the viewer's. Null lets the viewer choose"
    points_marker_size: float | None = Field(default=None, alias='pointsMarkerSize')
    "How big markers are, as a multiple of the chart's default: 1 is the default, 2 twice as big, 0.5 half. Never pixels -- what the default is on screen is the viewer's. Null lets the viewer choose"
    points_marker_shape: ChartMarkerShape | None = Field(default=None, alias='pointsMarkerShape')
    'The symbol a marker is drawn as. Null lets the viewer choose (a circle)'

class ChartLayerSeriesChartLayer(ChartLayerBase, BaseModel):
    """A layer that reads one numeric column of a table against a coordinate column. The value column is the layer's; the coordinate column is the graph's -- whichever of the table's coordinate columns its registration lays along the chart's axis"""
    typename: Literal['SeriesChartLayer'] = Field(alias='__typename', default='SeriesChartLayer', exclude=True)
    table_lens: ChartLayerTableLens = Field(alias='tableLens')
    'The table lens this series reads through: the rows its windows keep'
    table_dataset: ChartLayerTableDataset = Field(alias='tableDataset')
    'The table dataset whose columns are read: the container of the lens'
    value_column: str = Field(alias='valueColumn')
    'The numeric attribute column read as the value'
    coordinate_column: str | None = Field(default=None, alias='coordinateColumn')
    "The coordinate column the values are read against: the same name as `alongAxis`, since a table's coordinate columns are its space's axes. Null when the table is no longer placed"
    value_unit: Unit | None = Field(default=None, alias='valueUnit')
    "The unit the value column's values are in, as the table declares it. Null when the column declares none. A chart may hold layers in several units: it commits only to its axis"
    mark: ChartMark
    'How the values are drawn: a line, markers, both, or steps'
    line_width: float | None = Field(default=None, alias='lineWidth')
    "How thick lines are, as a multiple of the chart's default: 1 is the default, 2 twice as thick, 0.5 half. Never pixels -- what the default is on screen is the viewer's. Null lets the viewer choose"
    marker_size: float | None = Field(default=None, alias='markerSize')
    "How big markers are, as a multiple of the chart's default: 1 is the default, 2 twice as big, 0.5 half. Never pixels -- what the default is on screen is the viewer's. Null lets the viewer choose"
    marker_shape: ChartMarkerShape | None = Field(default=None, alias='markerShape')
    'The symbol a marker is drawn as. Null lets the viewer choose (a circle)'

class ChartLayerTraceChartLayer(ChartLayerBase, BaseModel):
    """A layer that reads an array along one axis. Its lens leaves one metric axis free -- `alongAxis`, laid along the chart -- and optionally one enumerating axis, `seriesAxis`, drawn as one line per position. Whether it is drawn as a line, markers, both or steps is `mark`"""
    typename: Literal['TraceChartLayer'] = Field(alias='__typename', default='TraceChartLayer', exclude=True)
    lens: ChartLayerLens
    'The array lens whose values are read'
    series_axis: str | None = Field(default=None, alias='seriesAxis')
    "The CHANNEL or INDEX axis the lens leaves free beside `alongAxis`, drawn as one line per position along it. Null when the lens is a single line. Read from the lens' shape, not stored"
    mark: ChartMark
    'How the values are drawn: a line, markers, both, or steps'
    line_width: float | None = Field(default=None, alias='lineWidth')
    "How thick lines are, as a multiple of the chart's default: 1 is the default, 2 twice as thick, 0.5 half. Never pixels -- what the default is on screen is the viewer's. Null lets the viewer choose"
    marker_size: float | None = Field(default=None, alias='markerSize')
    "How big markers are, as a multiple of the chart's default: 1 is the default, 2 twice as big, 0.5 half. Never pixels -- what the default is on screen is the viewer's. Null lets the viewer choose"
    marker_shape: ChartMarkerShape | None = Field(default=None, alias='markerShape')
    'The symbol a marker is drawn as. Null lets the viewer choose (a circle)'

class Collaboration(MikroFetchable, BaseModel):
    """What a guest granted it sees of the organization: the objects put in it, and what is part of them."""
    typename: Literal['Collaboration'] = Field(alias='__typename', default='Collaboration', exclude=True)
    id: ID
    key: ID
    "The collaboration's key across the hub: what lok grants, and what names it in every service"
    name: str
    description: str | None = Field(default=None)
    created_at: datetime = Field(alias='createdAt')
    item_count: int = Field(alias='itemCount')
    'How many objects are in the collaboration: all of them, or (`brought`) only those put in by hand (false) or only those that came along with one (true)'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Collaboration"""
        document = 'fragment Collaboration on Collaboration {\n  id\n  key\n  name\n  description\n  createdAt\n  itemCount\n  __typename\n}'
        name = 'Collaboration'
        type = 'Collaboration'

class WorkflowShareAdded(BaseModel):
    """An object, by its structure and id"""
    typename: Literal['SharedObject'] = Field(alias='__typename', default='SharedObject', exclude=True)
    identifier: str | None = Field(default=None)
    'The structure the object is known by: @mikro/scene'
    object: ID
    "The object's id"
    model_config = ConfigDict(frozen=True)

class WorkflowShareSkipped(BaseModel):
    """Created in the workflow, but part of something made before it that is not shared: left out"""
    typename: Literal['SkippedObject'] = Field(alias='__typename', default='SkippedObject', exclude=True)
    identifier: str | None = Field(default=None)
    'The structure the object is known by'
    object: ID
    "The object's id"
    whole_identifier: str | None = Field(default=None, alias='wholeIdentifier')
    'The structure of what it is part of'
    whole: ID
    'The id of what it is part of: put that in, and share the workflow again, to bring it'
    model_config = ConfigDict(frozen=True)

class WorkflowShare(MikroFetchable, BaseModel):
    """What sharing a workflow put in a collaboration here (or, tried, would put in)"""
    typename: Literal['WorkflowShare'] = Field(alias='__typename', default='WorkflowShare', exclude=True)
    collaboration: ID
    "The collaboration's key"
    dry_run: bool = Field(alias='dryRun')
    'Whether nothing was written'
    added: tuple[WorkflowShareAdded, ...]
    'Put in, with what each needs to be seen'
    covered: int
    'How many parts came along with their whole, without being put in themselves'
    skipped: tuple[WorkflowShareSkipped, ...]
    'Left out: parts of something made before the workflow and not shared'
    unknown: tuple[str, ...]
    'Structures here that cannot say what created their objects: not looked at'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for WorkflowShare"""
        document = 'fragment WorkflowShare on WorkflowShare {\n  collaboration\n  dryRun\n  added {\n    identifier\n    object\n    __typename\n  }\n  covered\n  skipped {\n    identifier\n    object\n    wholeIdentifier\n    whole\n    __typename\n  }\n  unknown\n  __typename\n}'
        name = 'WorkflowShare'
        type = 'WorkflowShare'

class Comment(MikroFetchable, BaseModel):
    """A remark on an object; a thread is the comments on one object, replies under what they answer."""
    typename: Literal['Comment'] = Field(alias='__typename', default='Comment', exclude=True)
    id: ID
    identifier: str | None = Field(default=None)
    'The structure of the object it is on: @mikro/entity'
    object: ID
    'The id of the object it is on'
    descendants: Descendants
    'The body: paragraphs and quotes of text, links and mentions'
    text: str
    'The body as plain text'
    author: str | None = Field(default=None)
    'The subject of who wrote it'
    mentions: tuple[str, ...]
    'The subjects of whom it mentions'
    parent: ID | None = Field(default=None)
    'The comment it answers'
    created_at: datetime = Field(alias='createdAt')
    edited_at: datetime | None = Field(default=None, alias='editedAt')
    resolved_at: datetime | None = Field(default=None, alias='resolvedAt')
    'When it was resolved; null while it is open'
    resolved_by: str | None = Field(default=None, alias='resolvedBy')
    'The subject of who resolved it'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Comment"""
        document = 'fragment Comment on Comment {\n  id\n  identifier\n  object\n  descendants\n  text\n  author\n  mentions\n  parent\n  createdAt\n  editedAt\n  resolvedAt\n  resolvedBy\n  __typename\n}'
        name = 'Comment'
        type = 'Comment'

class Axis(MikroFetchable, BaseModel):
    """One named, typed dimension of a coordinate system. Its `order` is its index into the array shape"""
    typename: Literal['Axis'] = Field(alias='__typename', default='Axis', exclude=True)
    id: ID
    order: int
    name: str
    type: AxisType
    unit: Unit | None = Field(default=None)
    long_name: str | None = Field(default=None, alias='longName')
    metric_group: str | None = Field(default=None, alias='metricGroup')
    "The metric group this axis is in: the axes that share one distance with it. What it declared, else 'space' for a SPACE axis, else null -- an axis that shares a distance with nothing. A rotation, a distance and a scene's render axes need one group; a per-axis scale, an offset and an affine map do not"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Axis"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}'
        name = 'Axis'
        type = 'Axis'

class KindFeatureLinkablesRequires(BaseModel):
    """One constraint a linkable's descriptors meet, as a rekuest port states its `requires`"""
    typename: Literal['FeatureRequirement'] = Field(alias='__typename', default='FeatureRequirement', exclude=True)
    key: str
    operator: DescriptorOperator
    value: Any | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class KindFeatureLinkables(BaseModel):
    """What may be a feature: a structure (`@mikro/annotation`), and what its descriptors must say"""
    typename: Literal['FeatureLinkable'] = Field(alias='__typename', default='FeatureLinkable', exclude=True)
    identifier: str
    requires: tuple[KindFeatureLinkablesRequires, ...]
    model_config = ConfigDict(frozen=True)

class KindFeatureSymbol(BaseModel):
    """What a kind or a protocol is drawn as: a LOGO blok"""
    typename: Literal['KindSymbol'] = Field(alias='__typename', default='KindSymbol', exclude=True)
    source: str
    'The blok in BSX'
    model_config = ConfigDict(frozen=True)

class KindFeatureWhenConditionsProtocol(BaseModel):
    """A procedure: the roles its events fill, the parameters they carry, its written steps. Edited in place: every save is a version, and each event pins the version it followed"""
    __identifier__: ClassVar[Literal['@mikro/protocol']] = '@mikro/protocol'
    typename: Literal['Protocol'] = Field(alias='__typename', default='Protocol', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class KindFeatureWhenConditionsAppliedKinds(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    model_config = ConfigDict(frozen=True)

class KindFeatureWhenConditions(BaseModel):
    """One condition: the thing underwent the protocol (any version), or is part of one that did, in an event applying one of the kinds"""
    typename: Literal['FeatureCondition'] = Field(alias='__typename', default='FeatureCondition', exclude=True)
    protocol: KindFeatureWhenConditionsProtocol | None = Field(default=None)
    'The protocol; null, any procedure'
    applied_kinds: tuple[KindFeatureWhenConditionsAppliedKinds, ...] = Field(alias='appliedKinds')
    'Reagent kinds the event applied, any of them; empty, any'
    model_config = ConfigDict(frozen=True)

class KindFeatureWhen(BaseModel):
    """When a feature is offered: its conditions, OR'd"""
    typename: Literal['FeatureWhen'] = Field(alias='__typename', default='FeatureWhen', exclude=True)
    mode: RuleMode
    'SUGGESTION: offered first where it holds. RULE: only there, and refused elsewhere'
    conditions: tuple[KindFeatureWhenConditions, ...]
    model_config = ConfigDict(frozen=True)

class KindFeature(MikroFetchable, BaseModel):
    """A named part of a kind a link points at: `general` (the whole thing), `soma`, `ais.start`"""
    typename: Literal['KindFeature'] = Field(alias='__typename', default='KindFeature', exclude=True)
    key: str
    'Dotted under its parent: `ais.start`'
    label: str | None = Field(default=None)
    description: str | None = Field(default=None)
    'What it is, for whoever links something to it: its definition'
    cardinality: FeatureCardinality
    "How many places may be one entity's feature"
    linkables: tuple[KindFeatureLinkables, ...]
    'What may be it; empty takes anything. Data about the feature needs none of these'
    symbol: KindFeatureSymbol | None = Field(default=None)
    'What it is drawn as; null: drawn by its name'
    when: KindFeatureWhen | None = Field(default=None)
    'Where it is offered: its conditions, as a suggestion or a rule; null, everywhere'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for KindFeature"""
        document = 'fragment KindFeature on KindFeature {\n  key\n  label\n  description\n  cardinality\n  linkables {\n    identifier\n    requires {\n      key\n      operator\n      value\n      __typename\n    }\n    __typename\n  }\n  symbol {\n    source\n    __typename\n  }\n  when {\n    mode\n    conditions {\n      protocol {\n        id\n        name\n        __typename\n      }\n      appliedKinds {\n        id\n        key\n        label\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'KindFeature'
        type = 'KindFeature'

class CuratedEntityKind(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class CuratedEntityPartOfKind(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class CuratedEntityPartOf(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    kind: CuratedEntityPartOfKind
    model_config = ConfigDict(frozen=True)

class CuratedEntityProjects(BaseModel):
    """One piece of work, such as a study: the entities added to it, and everything they are made of"""
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class CuratedEntityRelationsType(BaseModel):
    """A curated way one entity relates to another: `Synapses onto` (read back `Receives synapses from`), `Littermate of` (the same both ways). Kinds take it up as a RELATES behaviour"""
    typename: Literal['RelationType'] = Field(alias='__typename', default='RelationType', exclude=True)
    id: ID
    label: str
    model_config = ConfigDict(frozen=True)

class CuratedEntityRelationsSource(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class CuratedEntityRelationsTarget(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class CuratedEntityRelations(BaseModel):
    """One entity related to another by a relation type, at a feature of each if named. Hidden (kept) while its source's kind no longer relates that way"""
    typename: Literal['Relation'] = Field(alias='__typename', default='Relation', exclude=True)
    id: ID
    type: CuratedEntityRelationsType
    source: CuratedEntityRelationsSource
    target: CuratedEntityRelationsTarget
    source_feature: str | None = Field(default=None, alias='sourceFeature')
    "The source's feature it starts at; null, the whole thing"
    target_feature: str | None = Field(default=None, alias='targetFeature')
    "The target's feature it ends at; null, the whole thing"
    model_config = ConfigDict(frozen=True)

class CuratedEntityHistory(BaseModel):
    """An entity in a role of an event"""
    typename: Literal['Participant'] = Field(alias='__typename', default='Participant', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class CuratedEntity(MikroFetchable, BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    kind: CuratedEntityKind
    part_of: CuratedEntityPartOf | None = Field(default=None, alias='partOf')
    'The one thing this is part of'
    projects: tuple[CuratedEntityProjects, ...]
    'The projects it was added to (not those it is in through what it is part of)'
    relations: tuple[CuratedEntityRelations, ...]
    'Its relations, either end: those from it read by their label, those to it by their inverse. Archived ones are left out'
    history: tuple[CuratedEntityHistory, ...]
    'Its participations in procedures and occurrences, in time order; `inherited` adds those of what it is part of'
    attributes: Any
    'Its values of what its kind declares; those you are blind to left out'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for CuratedEntity"""
        document = 'fragment CuratedEntity on Entity {\n  id\n  name\n  kind {\n    id\n    key\n    __typename\n  }\n  partOf {\n    id\n    name\n    kind {\n      id\n      key\n      __typename\n    }\n    __typename\n  }\n  projects {\n    id\n    __typename\n  }\n  relations {\n    id\n    type {\n      id\n      label\n      __typename\n    }\n    source {\n      id\n      __typename\n    }\n    target {\n      id\n      __typename\n    }\n    sourceFeature\n    targetFeature\n    __typename\n  }\n  history(inherited: false) {\n    id\n    __typename\n  }\n  attributes\n  __typename\n}'
        name = 'CuratedEntity'
        type = 'Entity'

class MentionLinkEntityKind(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class MentionLinkEntity(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    kind: MentionLinkEntityKind
    model_config = ConfigDict(frozen=True)

class MentionLink(MikroFetchable, BaseModel):
    """Data pointing at one thing: MEASURES (an anchor or a scalar is about it) or MARKS (a shape or an instance-mask label shows where it is)"""
    typename: Literal['InstanceMention'] = Field(alias='__typename', default='InstanceMention', exclude=True)
    id: ID
    verb: InstanceVerb
    feature: str
    'Which feature of the entity: `general` (the whole thing), `soma`, `ais.start`'
    entity: MentionLinkEntity
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for MentionLink"""
        document = 'fragment MentionLink on InstanceMention {\n  id\n  verb\n  feature\n  entity {\n    id\n    name\n    kind {\n      id\n      key\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'MentionLink'
        type = 'InstanceMention'

class ClassMentionLinkKind(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ClassMentionLink(MikroFetchable, BaseModel):
    """Data pointing at a kind: LABELS (a channel shows it) or CLASSIFIES (a shape or a semantic-mask label is one of it)"""
    typename: Literal['ClassMention'] = Field(alias='__typename', default='ClassMention', exclude=True)
    id: ID
    verb: ClassVerb
    feature: str
    'Which feature of the kind: `general` (one of it), `soma` (a soma of one)'
    kind: ClassMentionLinkKind
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ClassMentionLink"""
        document = 'fragment ClassMentionLink on ClassMention {\n  id\n  verb\n  feature\n  kind {\n    id\n    key\n    __typename\n  }\n  __typename\n}'
        name = 'ClassMentionLink'
        type = 'ClassMention'

class BigFileUploadGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for uploading a big file."""
    typename: Literal['BigFileUploadGrant'] = Field(alias='__typename', default='BigFileUploadGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    path: str
    key: str
    bucket: str
    expires_in: int = Field(alias='expiresIn')
    store: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for BigFileUploadGrant"""
        document = 'fragment BigFileUploadGrant on BigFileUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  store\n  __typename\n}'
        name = 'BigFileUploadGrant'
        type = 'BigFileUploadGrant'

class MediaUploadGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for uploading a media object."""
    typename: Literal['MediaUploadGrant'] = Field(alias='__typename', default='MediaUploadGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    path: str
    key: str
    bucket: str
    expires_in: int = Field(alias='expiresIn')
    max_bytes: ByteCount = Field(alias='maxBytes')
    store: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for MediaUploadGrant"""
        document = 'fragment MediaUploadGrant on MediaUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}'
        name = 'MediaUploadGrant'
        type = 'MediaUploadGrant'

class ZarrUploadGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for uploading a Zarr store."""
    typename: Literal['ZarrUploadGrant'] = Field(alias='__typename', default='ZarrUploadGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    path: str
    key: str
    bucket: str
    expires_in: int = Field(alias='expiresIn')
    max_bytes: ByteCount = Field(alias='maxBytes')
    store: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ZarrUploadGrant"""
        document = 'fragment ZarrUploadGrant on ZarrUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}'
        name = 'ZarrUploadGrant'
        type = 'ZarrUploadGrant'

class ParquetUploadGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for uploading a parquet store."""
    typename: Literal['ParquetUploadGrant'] = Field(alias='__typename', default='ParquetUploadGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    path: str
    key: str
    bucket: str
    expires_in: int = Field(alias='expiresIn')
    max_bytes: ByteCount = Field(alias='maxBytes')
    store: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ParquetUploadGrant"""
        document = 'fragment ParquetUploadGrant on ParquetUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}'
        name = 'ParquetUploadGrant'
        type = 'ParquetUploadGrant'

class FabriksUploadGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for uploading a fabriks store. Scoped to the prefix and permitted to read back and delete inside it, because the tree is written incrementally and its manifest lands last."""
    typename: Literal['FabriksUploadGrant'] = Field(alias='__typename', default='FabriksUploadGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    path: str
    key: str
    bucket: str
    expires_in: int = Field(alias='expiresIn')
    max_bytes: ByteCount = Field(alias='maxBytes')
    store: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for FabriksUploadGrant"""
        document = 'fragment FabriksUploadGrant on FabriksUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}'
        name = 'FabriksUploadGrant'
        type = 'FabriksUploadGrant'

class KonnektionUploadGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for uploading a konnektion store. Scoped to the prefix and permitted to read back and delete inside it, because the tree is written incrementally and its manifest lands last."""
    typename: Literal['KonnektionUploadGrant'] = Field(alias='__typename', default='KonnektionUploadGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    path: str
    key: str
    bucket: str
    expires_in: int = Field(alias='expiresIn')
    max_bytes: ByteCount = Field(alias='maxBytes')
    store: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for KonnektionUploadGrant"""
        document = 'fragment KonnektionUploadGrant on KonnektionUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}'
        name = 'KonnektionUploadGrant'
        type = 'KonnektionUploadGrant'

class BigFileAccessGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for reading a big file."""
    typename: Literal['BigFileAccessGrant'] = Field(alias='__typename', default='BigFileAccessGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    expires_in: int = Field(alias='expiresIn')
    path: str
    key: str
    bucket: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for BigFileAccessGrant"""
        document = 'fragment BigFileAccessGrant on BigFileAccessGrant {\n  accessKey\n  secretKey\n  sessionToken\n  expiresIn\n  path\n  key\n  bucket\n  __typename\n}'
        name = 'BigFileAccessGrant'
        type = 'BigFileAccessGrant'

class MediaAccessGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for reading a media object."""
    typename: Literal['MediaAccessGrant'] = Field(alias='__typename', default='MediaAccessGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    expires_in: int = Field(alias='expiresIn')
    path: str
    key: str
    bucket: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for MediaAccessGrant"""
        document = 'fragment MediaAccessGrant on MediaAccessGrant {\n  accessKey\n  secretKey\n  sessionToken\n  expiresIn\n  path\n  key\n  bucket\n  __typename\n}'
        name = 'MediaAccessGrant'
        type = 'MediaAccessGrant'

class ZarrAccessGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for reading a Zarr store."""
    typename: Literal['ZarrAccessGrant'] = Field(alias='__typename', default='ZarrAccessGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    expires_in: int = Field(alias='expiresIn')
    path: str
    key: str
    bucket: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ZarrAccessGrant"""
        document = 'fragment ZarrAccessGrant on ZarrAccessGrant {\n  accessKey\n  secretKey\n  sessionToken\n  expiresIn\n  path\n  key\n  bucket\n  __typename\n}'
        name = 'ZarrAccessGrant'
        type = 'ZarrAccessGrant'

class ParquetAccessGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for reading a parquet object."""
    typename: Literal['ParquetAccessGrant'] = Field(alias='__typename', default='ParquetAccessGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    expires_in: int = Field(alias='expiresIn')
    path: str
    key: str
    bucket: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ParquetAccessGrant"""
        document = 'fragment ParquetAccessGrant on ParquetAccessGrant {\n  accessKey\n  secretKey\n  sessionToken\n  expiresIn\n  path\n  key\n  bucket\n  __typename\n}'
        name = 'ParquetAccessGrant'
        type = 'ParquetAccessGrant'

class FabriksAccessGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for reading a fabriks store. Covers the whole prefix, so one grant reads the manifest, both catalogs and every level."""
    typename: Literal['FabriksAccessGrant'] = Field(alias='__typename', default='FabriksAccessGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    expires_in: int = Field(alias='expiresIn')
    path: str
    key: str
    bucket: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for FabriksAccessGrant"""
        document = 'fragment FabriksAccessGrant on FabriksAccessGrant {\n  accessKey\n  secretKey\n  sessionToken\n  expiresIn\n  path\n  key\n  bucket\n  __typename\n}'
        name = 'FabriksAccessGrant'
        type = 'FabriksAccessGrant'

class KonnektionAccessGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for reading a konnektion store. Covers the whole prefix, so one grant reads the manifest, both catalogs and every level."""
    typename: Literal['KonnektionAccessGrant'] = Field(alias='__typename', default='KonnektionAccessGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    expires_in: int = Field(alias='expiresIn')
    path: str
    key: str
    bucket: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for KonnektionAccessGrant"""
        document = 'fragment KonnektionAccessGrant on KonnektionAccessGrant {\n  accessKey\n  secretKey\n  sessionToken\n  expiresIn\n  path\n  key\n  bucket\n  __typename\n}'
        name = 'KonnektionAccessGrant'
        type = 'KonnektionAccessGrant'

class SparseUploadGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for uploading a sparse store. Scoped to the prefix and permitted to read back and delete inside it, because the three arrays are written incrementally."""
    typename: Literal['SparseUploadGrant'] = Field(alias='__typename', default='SparseUploadGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    path: str
    key: str
    bucket: str
    expires_in: int = Field(alias='expiresIn')
    max_bytes: ByteCount = Field(alias='maxBytes')
    store: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for SparseUploadGrant"""
        document = 'fragment SparseUploadGrant on SparseUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}'
        name = 'SparseUploadGrant'
        type = 'SparseUploadGrant'

class KulisseUploadGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for uploading a kulisse model: one self-contained GLB, written once, then finished."""
    typename: Literal['KulisseUploadGrant'] = Field(alias='__typename', default='KulisseUploadGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    path: str
    key: str
    bucket: str
    expires_in: int = Field(alias='expiresIn')
    max_bytes: ByteCount = Field(alias='maxBytes')
    store: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for KulisseUploadGrant"""
        document = 'fragment KulisseUploadGrant on KulisseUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}'
        name = 'KulisseUploadGrant'
        type = 'KulisseUploadGrant'

class KulisseAccessGrant(MikroFetchable, BaseModel):
    """Temporary S3 credentials for reading a kulisse model."""
    typename: Literal['KulisseAccessGrant'] = Field(alias='__typename', default='KulisseAccessGrant', exclude=True)
    access_key: str = Field(alias='accessKey')
    secret_key: str = Field(alias='secretKey')
    session_token: str = Field(alias='sessionToken')
    path: str
    key: str
    bucket: str
    region: str
    expires_in: int = Field(alias='expiresIn')
    store: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for KulisseAccessGrant"""
        document = 'fragment KulisseAccessGrant on KulisseAccessGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  region\n  expiresIn\n  store\n  __typename\n}'
        name = 'KulisseAccessGrant'
        type = 'KulisseAccessGrant'

class KulisseStore(MikroFetchable, BaseModel):
    """A kulisse model: a device or scene model stored as one self-contained binary glTF. Everything here is read from the file when its upload is finished, never declared by a caller."""
    __identifier__: ClassVar[Literal['@mikro/kulissestore']] = '@mikro/kulissestore'
    typename: Literal['KulisseStore'] = Field(alias='__typename', default='KulisseStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    size_bytes: ByteCount | None = Field(default=None, alias='sizeBytes')
    'How many bytes the model holds, measured when its upload was finished. Null while unfinished'
    ref: str | None = Field(default=None)
    "`sha256:` and the hex digest of the model's exact bytes: what a blok decorating it names as `forModel`"
    bounds: Any | None = Field(default=None)
    "The box the default scene occupies, `{min: [x, y, z], max: [x, y, z]}` in the model's own coordinates. Null when nothing declares a box"
    nodes: tuple[str, ...] | None = Field(default=None)
    'The named nodes a blok can address'
    joints: Any | None = Field(default=None)
    'The joint table (`extras.arkitekt.joints`): name, node, type, axis, limit, mimic. Empty for a rigid model'
    warnings: tuple[str, ...] | None = Field(default=None)
    'What the reader noticed but did not refuse'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for KulisseStore"""
        document = 'fragment KulisseStore on KulisseStore {\n  id\n  key\n  bucket\n  path\n  sizeBytes\n  ref\n  bounds\n  nodes\n  joints\n  warnings\n  __typename\n}'
        name = 'KulisseStore'
        type = 'KulisseStore'

class DeletePreflightCasualties(BaseModel):
    """One thing a delete would take along: something made from what is deleted, directly or further down"""
    typename: Literal['DeleteCasualty'] = Field(alias='__typename', default='DeleteCasualty', exclude=True)
    key: ID
    '`<kind>:<id>`, as the lineage walk keys it'
    kind: LineageNodeKind
    'What it is'
    id: ID
    'Its ID, as its own query takes it'
    name: str
    'Its name'
    depth: int
    'Hops from what is deleted: 1 for something made from it directly'
    parent: ID
    'The key of what it was made from on its nearest path'
    model_config = ConfigDict(frozen=True)

class DeletePreflightBlockers(BaseModel):
    """Why a delete cannot go ahead: one row it would delete that may not be deleted"""
    typename: Literal['DeleteBlocker'] = Field(alias='__typename', default='DeleteBlocker', exclude=True)
    key: ID
    '`<kind>:<id>` of the row that blocks'
    kind: LineageNodeKind
    'What it is'
    id: ID
    'Its ID'
    reason: str
    'Why: not yours to delete, a guard (a layer draws through it, a picker names it) or a reference that must not be deleted with it'
    model_config = ConfigDict(frozen=True)

class DeletePreflightCascadeCounts(BaseModel):
    """Rows of one kind that go with a delete without being lineage: layers, lenses, axes"""
    typename: Literal['CascadeCount'] = Field(alias='__typename', default='CascadeCount', exclude=True)
    label: str
    "What they are, singular -- e.g. 'layer', 'annotation lens'"
    count: int
    'How many'
    model_config = ConfigDict(frozen=True)

class DeletePreflight(MikroFetchable, BaseModel):
    """What deleting one object would cost, without deleting it: everything made from it (which a plain delete refuses over, and `cascade: true` takes along), what would stop the delete, and what else cascades with it"""
    typename: Literal['DeletePreflight'] = Field(alias='__typename', default='DeletePreflight', exclude=True)
    target: ID
    '`<kind>:<id>` of what would be deleted'
    casualties: tuple[DeletePreflightCasualties, ...]
    'Everything made from it, transitively, nearest first. Non-empty means the delete needs `cascade: true`'
    blockers: tuple[DeletePreflightBlockers, ...]
    'What stops the delete, with or without `cascade`. Empty when it may go ahead'
    cascade_counts: tuple[DeletePreflightCascadeCounts, ...] = Field(alias='cascadeCounts')
    'Other rows that would go with it, by kind, e.g. the layers drawing it and its lenses'
    truncated: bool
    'Whether more was made from it than one delete may take along: refused even with `cascade`; delete from the leaves'
    needs_cascade: bool = Field(alias='needsCascade')
    'Whether a plain delete would be refused because something was made from it'
    deletable: bool
    'Whether the delete can go ahead -- with `cascade: true` when `needsCascade`'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for DeletePreflight"""
        document = 'fragment DeletePreflight on DeletePreflight {\n  target\n  casualties {\n    key\n    kind\n    id\n    name\n    depth\n    parent\n    __typename\n  }\n  blockers {\n    key\n    kind\n    id\n    reason\n    __typename\n  }\n  cascadeCounts {\n    label\n    count\n    __typename\n  }\n  truncated\n  needsCascade\n  deletable\n  __typename\n}'
        name = 'DeletePreflight'
        type = 'DeletePreflight'

class ParameterChoices(BaseModel):
    """One choice of a CHOICE: its value is what is stored, its label what is shown"""
    typename: Literal['Choice'] = Field(alias='__typename', default='Choice', exclude=True)
    value: str
    label: str | None = Field(default=None)
    description: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class Parameter(MikroFetchable, BaseModel):
    """A declared value: a protocol's or role's parameter, a kind's attribute"""
    typename: Literal['Parameter'] = Field(alias='__typename', default='Parameter', exclude=True)
    key: str
    type: ParameterType
    unit: str | None = Field(default=None)
    choices: tuple[ParameterChoices, ...] | None = Field(default=None)
    "A CHOICE's choices, in order"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Parameter"""
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}'
        name = 'Parameter'
        type = 'Parameter'

class MarkingOption(MikroFetchable, BaseModel):
    """One feature of one structure a shape about to be drawn may mark: `soma` of Neuron 7"""
    typename: Literal['MarkingOption'] = Field(alias='__typename', default='MarkingOption', exclude=True)
    value: str
    '`<entity id>:<feature key>`, as `featureOptions(values:)` takes it back'
    label: str
    "`soma of Neuron 7`; the thing's name for the whole of it"
    description: str | None = Field(default=None)
    'Its kind, why it is offered first (marked here, marked lately), and what the feature is'
    group: str
    "Its kind's label"
    entity: ID
    feature: str
    taken: bool
    'The feature is ONE and already marked: another mark is refused until that one is unlinked'
    marks: int
    'How many shapes and mask labels mark this feature of it'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for MarkingOption"""
        document = 'fragment MarkingOption on MarkingOption {\n  value\n  label\n  description\n  group\n  entity\n  feature\n  taken\n  marks\n  __typename\n}'
        name = 'MarkingOption'
        type = 'MarkingOption'

class InstanceMentionEntity(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class InstanceMentionAnchor(BaseModel):
    """The axis-agnostic hub that pins metadata spokes (microscope, rig, MRI and CT scanner and electron microscope state, OME and acquisition metadata, value histograms, channel labels, light paths, phasor distributions and calibrations) to specific coordinates of an array, table or sparse dataset. Exactly one of `dataset`, `table` and `sparse` is set"""
    __identifier__: ClassVar[Literal['@mikro/coordinateanchor']] = '@mikro/coordinateanchor'
    typename: Literal['CoordinateAnchor'] = Field(alias='__typename', default='CoordinateAnchor', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class InstanceMentionAnnotation(AnnotationTrait, BaseModel):
    """A human-drawn shape in an annotation collection's coordinate system. It belongs to the collection, not to a scene: delete the scene and the annotation survives"""
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class InstanceMentionSegmentation(BaseModel):
    """The axis-agnostic hub that pins metadata spokes (microscope, rig, MRI and CT scanner and electron microscope state, OME and acquisition metadata, value histograms, channel labels, light paths, phasor distributions and calibrations) to specific coordinates of an array, table or sparse dataset. Exactly one of `dataset`, `table` and `sparse` is set"""
    __identifier__: ClassVar[Literal['@mikro/coordinateanchor']] = '@mikro/coordinateanchor'
    typename: Literal['CoordinateAnchor'] = Field(alias='__typename', default='CoordinateAnchor', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class InstanceMentionScalar(BaseModel):
    """One value about one thing: a quantity (magnitude + unit) or a code, in a space of its own with no axes. `derivedFrom` names what it was computed from. Immutable: a correction supersedes it"""
    __identifier__: ClassVar[Literal['@mikro/scalardataset']] = '@mikro/scalardataset'
    typename: Literal['ScalarDataset'] = Field(alias='__typename', default='ScalarDataset', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class InstanceMentionMeasurement(BaseModel):
    """One thing that happened: a protocol done (PROCEDURE, with its participants), data acquired (MEASUREMENT, its `measured` data), or something no one did (OCCURRENCE: a birth, a death). Edited in place: `versions` and `participantChanges` keep what it was"""
    __identifier__: ClassVar[Literal['@mikro/event']] = '@mikro/event'
    typename: Literal['Event'] = Field(alias='__typename', default='Event', exclude=True)
    id: ID
    start: datetime | None = Field(default=None)
    'When it began; null when no one knows'
    model_config = ConfigDict(frozen=True)

class InstanceMention(MikroFetchable, BaseModel):
    """Data pointing at one thing: MEASURES (an anchor or a scalar is about it) or MARKS (a shape or an instance-mask label shows where it is)"""
    typename: Literal['InstanceMention'] = Field(alias='__typename', default='InstanceMention', exclude=True)
    id: ID
    verb: InstanceVerb
    entity: InstanceMentionEntity
    anchor: InstanceMentionAnchor | None = Field(default=None)
    annotation: InstanceMentionAnnotation | None = Field(default=None)
    segmentation: InstanceMentionSegmentation | None = Field(default=None)
    'The anchor carrying the mask; `label` is the value'
    label: int | None = Field(default=None)
    scalar: InstanceMentionScalar | None = Field(default=None)
    measurement: InstanceMentionMeasurement | None = Field(default=None)
    'The measurement that acquired the data: (MEASURES) its own; (MARKS) that of the data under the shape or mask label (the images a shape OVERLAPS), the latest when several. Null when never recorded'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for InstanceMention"""
        document = 'fragment InstanceMention on InstanceMention {\n  id\n  verb\n  entity {\n    id\n    name\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  scalar {\n    id\n    __typename\n  }\n  measurement {\n    id\n    start\n    __typename\n  }\n  __typename\n}'
        name = 'InstanceMention'
        type = 'InstanceMention'

class ClassMentionKind(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ClassMentionAnchor(BaseModel):
    """The axis-agnostic hub that pins metadata spokes (microscope, rig, MRI and CT scanner and electron microscope state, OME and acquisition metadata, value histograms, channel labels, light paths, phasor distributions and calibrations) to specific coordinates of an array, table or sparse dataset. Exactly one of `dataset`, `table` and `sparse` is set"""
    __identifier__: ClassVar[Literal['@mikro/coordinateanchor']] = '@mikro/coordinateanchor'
    typename: Literal['CoordinateAnchor'] = Field(alias='__typename', default='CoordinateAnchor', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class ClassMentionAnnotation(AnnotationTrait, BaseModel):
    """A human-drawn shape in an annotation collection's coordinate system. It belongs to the collection, not to a scene: delete the scene and the annotation survives"""
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class ClassMentionSegmentation(BaseModel):
    """The axis-agnostic hub that pins metadata spokes (microscope, rig, MRI and CT scanner and electron microscope state, OME and acquisition metadata, value histograms, channel labels, light paths, phasor distributions and calibrations) to specific coordinates of an array, table or sparse dataset. Exactly one of `dataset`, `table` and `sparse` is set"""
    __identifier__: ClassVar[Literal['@mikro/coordinateanchor']] = '@mikro/coordinateanchor'
    typename: Literal['CoordinateAnchor'] = Field(alias='__typename', default='CoordinateAnchor', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class ClassMention(MikroFetchable, BaseModel):
    """Data pointing at a kind: LABELS (a channel shows it) or CLASSIFIES (a shape or a semantic-mask label is one of it)"""
    typename: Literal['ClassMention'] = Field(alias='__typename', default='ClassMention', exclude=True)
    id: ID
    verb: ClassVerb
    kind: ClassMentionKind
    anchor: ClassMentionAnchor | None = Field(default=None)
    annotation: ClassMentionAnnotation | None = Field(default=None)
    segmentation: ClassMentionSegmentation | None = Field(default=None)
    label: int | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ClassMention"""
        document = 'fragment ClassMention on ClassMention {\n  id\n  verb\n  kind {\n    id\n    key\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  __typename\n}'
        name = 'ClassMention'
        type = 'ClassMention'

class ParticipantEntity(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class ParticipantMadeFromEntity(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class ParticipantMadeFrom(BaseModel):
    """An entity in a role of an event"""
    typename: Literal['Participant'] = Field(alias='__typename', default='Participant', exclude=True)
    id: ID
    role: str
    entity: ParticipantMadeFromEntity
    model_config = ConfigDict(frozen=True)

class Participant(MikroFetchable, BaseModel):
    """An entity in a role of an event"""
    typename: Literal['Participant'] = Field(alias='__typename', default='Participant', exclude=True)
    id: ID
    role: str
    direction: RoleDirection | None = Field(default=None)
    'How it took part: IN, THROUGH or OUT (made by the event)'
    parameters: Any
    "Its own parameter values (a reagent's volume); empty for a user blind to what was used"
    amount: float | None = Field(default=None)
    "(a QUANTIFIED kind) how much it used, in its kind's unit; null, not counted"
    entity: ParticipantEntity
    made_from: tuple[ParticipantMadeFrom, ...] = Field(alias='madeFrom')
    "(OUT, THROUGH) the participants of its event it was made from: a slice's brain, a pup's parents"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Participant"""
        document = 'fragment Participant on Participant {\n  id\n  role\n  direction\n  parameters\n  amount\n  entity {\n    id\n    name\n    __typename\n  }\n  madeFrom {\n    id\n    role\n    entity {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'Participant'
        type = 'Participant'

class Project(MikroFetchable, BaseModel):
    """One piece of work, such as a study: the entities added to it, and everything they are made of"""
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    description: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Project"""
        document = 'fragment Project on Project {\n  descriptors\n  id\n  name\n  description\n  __typename\n}'
        name = 'Project'
        type = 'Project'

class MeasuredNodeSource(BaseModel):
    """A lineage node, named"""
    typename: Literal['LineageRef'] = Field(alias='__typename', default='LineageRef', exclude=True)
    key: ID
    '`<kind>:<id>`, the key `lineage` gives it'
    kind: LineageNodeKind
    'What it is'
    id: ID
    'Its ID, as its own query takes it'
    name: str
    'Its name'
    model_config = ConfigDict(frozen=True)

class MeasuredNode(MikroFetchable, BaseModel):
    """A value measured from data: the child of a MEASURED derivation edge -- a table of per-object intensities, a length, a count, a trace"""
    typename: Literal['MeasuredNode'] = Field(alias='__typename', default='MeasuredNode', exclude=True)
    key: ID
    '`<kind>:<id>`, the key `lineage` gives it'
    kind: LineageNodeKind
    'What it is'
    id: ID
    'Its ID, as its own query takes it'
    name: str
    'Its name'
    root: ID
    'The key of the start it is listed under'
    source: MeasuredNodeSource
    'What it was measured from: the start itself, or (`viaDerived`) something made from it'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for MeasuredNode"""
        document = 'fragment MeasuredNode on MeasuredNode {\n  key\n  kind\n  id\n  name\n  root\n  source {\n    key\n    kind\n    id\n    name\n    __typename\n  }\n  __typename\n}'
        name = 'MeasuredNode'
        type = 'MeasuredNode'

class EventRuleWhere(BaseModel):
    """A parameter an event rule needs: this value, on the event or the participant"""
    typename: Literal['RuleCondition'] = Field(alias='__typename', default='RuleCondition', exclude=True)
    parameter: str
    equals: Any
    model_config = ConfigDict(frozen=True)

class EventRuleHas(BaseModel):
    """An attribute a rule's entities hold: this value"""
    typename: Literal['AttributeCondition'] = Field(alias='__typename', default='AttributeCondition', exclude=True)
    attribute: str
    equals: Any
    model_config = ConfigDict(frozen=True)

class EventRuleWithKind(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    model_config = ConfigDict(frozen=True)

class EventRule(MikroFetchable, BaseModel):
    """Whom a rule picks: who took part in a protocol's events (in a role, with a value, alongside a kind or an entity, in a time window), and who holds `has`"""
    typename: Literal['EventRule'] = Field(alias='__typename', default='EventRule', exclude=True)
    protocol: ID | None = Field(default=None)
    'Null: the rule picks by `has` alone'
    role: str | None = Field(default=None)
    where: tuple[EventRuleWhere, ...]
    has: tuple[EventRuleHas, ...]
    'Attributes its entities hold: genotype = KO'
    with_kind: EventRuleWithKind | None = Field(default=None, alias='withKind')
    "Another participant of that event is of this kind (a reagent's)"
    with_entity: ID | None = Field(default=None, alias='withEntity')
    'Another participant of that event is this entity (a lot)'
    after: datetime | None = Field(default=None)
    before: datetime | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for EventRule"""
        document = 'fragment EventRule on EventRule {\n  protocol\n  role\n  where {\n    parameter\n    equals\n    __typename\n  }\n  has {\n    attribute\n    equals\n    __typename\n  }\n  withKind {\n    id\n    key\n    label\n    __typename\n  }\n  withEntity\n  after\n  before\n  __typename\n}'
        name = 'EventRule'
        type = 'EventRule'

class ArchiveUser(BaseModel):
    """A user account. The sub is the stable subject identifier from the identity provider; creator and assigner fields across the API reference this type."""
    typename: Literal['User'] = Field(alias='__typename', default='User', exclude=True)
    sub: str
    model_config = ConfigDict(frozen=True)

class Archive(MikroFetchable, BaseModel):
    """Rows archived together: read-only until unarchived."""
    typename: Literal['Archive'] = Field(alias='__typename', default='Archive', exclude=True)
    id: ID
    reason: str
    'Why it was archived.'
    contents: Any
    "How many rows of each model went with it: {'app.Model': 3}."
    created_at: datetime = Field(alias='createdAt')
    'When it was archived.'
    unarchived_at: datetime | None = Field(default=None, alias='unarchivedAt')
    'When it was unarchived; null while it holds.'
    user: ArchiveUser | None = Field(default=None)
    'Who archived it.'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Archive"""
        document = 'fragment Archive on Archive {\n  id\n  reason\n  contents\n  createdAt\n  unarchivedAt\n  user {\n    sub\n    __typename\n  }\n  __typename\n}'
        name = 'Archive'
        type = 'Archive'

class SpecimenFrameFrame(CoordinateSystemTrait, BaseModel):
    """A named coordinate space: a node in the transformation graph. Its axes are ordered, and that order is the order of the array's dimensions"""
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class SpecimenFrameEvent(BaseModel):
    """One thing that happened: a protocol done (PROCEDURE, with its participants), data acquired (MEASUREMENT, its `measured` data), or something no one did (OCCURRENCE: a birth, a death). Edited in place: `versions` and `participantChanges` keep what it was"""
    __identifier__: ClassVar[Literal['@mikro/event']] = '@mikro/event'
    typename: Literal['Event'] = Field(alias='__typename', default='Event', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class SpecimenFrame(MikroFetchable, BaseModel):
    """A specimen at one time, in 3D: a frame its data of that event is placed in"""
    typename: Literal['SpecimenFrame'] = Field(alias='__typename', default='SpecimenFrame', exclude=True)
    id: ID
    frame: SpecimenFrameFrame
    event: SpecimenFrameEvent | None = Field(default=None)
    'When: the session it was measured at'
    main: bool
    "It is its specimen's main frame"
    aligned: bool
    "An edge path joins it to the main frame through the specimen's own frames"
    created_at: datetime = Field(alias='createdAt')
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for SpecimenFrame"""
        document = 'fragment SpecimenFrame on SpecimenFrame {\n  id\n  frame {\n    id\n    name\n    __typename\n  }\n  event {\n    id\n    __typename\n  }\n  main\n  aligned\n  createdAt\n  __typename\n}'
        name = 'SpecimenFrame'
        type = 'SpecimenFrame'

class EntityGraphNodeMore(BaseModel):
    """How many neighbours of one edge kind a node has that are not drawn"""
    typename: Literal['EntityGraphMore'] = Field(alias='__typename', default='EntityGraphMore', exclude=True)
    kind: EntityGraphEdgeKind
    count: int
    model_config = ConfigDict(frozen=True)

class EntityGraphNodeEntityKindSymbol(BaseModel):
    """What a kind or a protocol is drawn as: a LOGO blok"""
    typename: Literal['KindSymbol'] = Field(alias='__typename', default='KindSymbol', exclude=True)
    hash: str
    '`sha256:` of what it draws: keep a drawing under it'
    source: str
    'The blok in BSX'
    model_config = ConfigDict(frozen=True)

class EntityGraphNodeEntityKind(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    category: KindCategory
    symbol: EntityGraphNodeEntityKindSymbol | None = Field(default=None)
    'What it is drawn as; null: drawn by its name or category'
    model_config = ConfigDict(frozen=True)

class EntityGraphNodeProtocolSymbol(BaseModel):
    """What a kind or a protocol is drawn as: a LOGO blok"""
    typename: Literal['KindSymbol'] = Field(alias='__typename', default='KindSymbol', exclude=True)
    hash: str
    '`sha256:` of what it draws: keep a drawing under it'
    source: str
    'The blok in BSX'
    model_config = ConfigDict(frozen=True)

class EntityGraphNodeProtocol(BaseModel):
    """A procedure: the roles its events fill, the parameters they carry, its written steps. Edited in place: every save is a version, and each event pins the version it followed"""
    __identifier__: ClassVar[Literal['@mikro/protocol']] = '@mikro/protocol'
    typename: Literal['Protocol'] = Field(alias='__typename', default='Protocol', exclude=True)
    id: ID
    name: str
    symbol: EntityGraphNodeProtocolSymbol | None = Field(default=None)
    'What it is drawn as, as a kind is; null: drawn by its name'
    model_config = ConfigDict(frozen=True)

class EntityGraphNode(MikroFetchable, BaseModel):
    """One entity, event or piece of data in an entity graph"""
    typename: Literal['EntityGraphNode'] = Field(alias='__typename', default='EntityGraphNode', exclude=True)
    key: ID
    "`entity:<id>`, `event:<id>`, or a data node's `lineage` key (`dataset:<id>`): what edges name"
    kind: EntityGraphNodeKind
    id: ID
    name: str
    "Its name; a coded entity's code"
    depth: int
    'Hops from the nearest root'
    has_more: bool = Field(alias='hasMore')
    'Whether a neighbour of it is left out (by depth, `fanout` or `limit`): unfold it to continue. Never for data: walk on with `lineage`'
    more: tuple[EntityGraphNodeMore, ...]
    '(has more) how many of each edge kind are left out: `+12 PARTICIPATES`'
    lineage_kind: LineageNodeKind | None = Field(default=None, alias='lineageKind')
    '(DATA) Its kind, as `lineage(start:)` takes it'
    entity_kind: EntityGraphNodeEntityKind | None = Field(default=None, alias='entityKind')
    '(ENTITY) Its kind'
    coded: bool
    '(ENTITY) Shown by its code: you are blind to a project it is in'
    category: EventCategory | None = Field(default=None)
    '(EVENT) What happened'
    start: datetime | None = Field(default=None)
    '(EVENT) When it began'
    end: datetime | None = Field(default=None)
    '(EVENT) When it ended'
    setup: ID | None = Field(default=None)
    '(EVENT) The setup it happened on'
    setup_name: str | None = Field(default=None, alias='setupName')
    "(EVENT) Its setup's name: the vibratome, the confocal"
    protocol: EntityGraphNodeProtocol | None = Field(default=None)
    '(EVENT) The protocol it followed: its name, its symbol'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for EntityGraphNode"""
        document = 'fragment EntityGraphNode on EntityGraphNode {\n  key\n  kind\n  id\n  name\n  depth\n  hasMore\n  more {\n    kind\n    count\n    __typename\n  }\n  lineageKind\n  entityKind {\n    id\n    key\n    label\n    category\n    symbol {\n      hash\n      source\n      __typename\n    }\n    __typename\n  }\n  coded\n  category\n  start\n  end\n  setup\n  setupName\n  protocol {\n    id\n    name\n    symbol {\n      hash\n      source\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'EntityGraphNode'
        type = 'EntityGraphNode'

class EntityGraphEdge(MikroFetchable, BaseModel):
    """One link in an entity graph"""
    typename: Literal['EntityGraphEdge'] = Field(alias='__typename', default='EntityGraphEdge', exclude=True)
    key: ID
    kind: EntityGraphEdgeKind
    source: ID
    "A node key: the part, the relation's source, the participant, the entity mentioned, the earlier event"
    target: ID
    "A node key: the whole, the relation's target, the event, the data, the next event"
    label: str | None = Field(default=None)
    '(RELATION) How the source relates'
    inverse_label: str | None = Field(default=None, alias='inverseLabel')
    '(RELATION) How the target reads it; null when it reads the same both ways'
    relation_type: ID | None = Field(default=None, alias='relationType')
    '(RELATION) Its type'
    source_feature: str | None = Field(default=None, alias='sourceFeature')
    "(RELATION) The source's feature it starts at; (MENTIONS) the feature mentioned"
    target_feature: str | None = Field(default=None, alias='targetFeature')
    "(RELATION) The target's feature it ends at"
    role: str | None = Field(default=None)
    '(PARTICIPATES) The role'
    source_role: str | None = Field(default=None, alias='sourceRole')
    "(MADE_FROM) the role of what it was made from; `role` is the made thing's"
    entity: ID | None = Field(default=None)
    '(CONTINUES) The entity whose life it is'
    direction: RoleDirection | None = Field(default=None)
    '(PARTICIPATES) How the role takes part'
    verb: InstanceVerb | None = Field(default=None)
    '(MENTIONS) MEASURES or MARKS'
    event: ID | None = Field(default=None)
    '(RELATION) The event that shows it; (MENTIONS) the measurement that acquired it; (MADE_FROM) the event that made it'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for EntityGraphEdge"""
        document = 'fragment EntityGraphEdge on EntityGraphEdge {\n  key\n  kind\n  source\n  target\n  label\n  inverseLabel\n  relationType\n  sourceFeature\n  targetFeature\n  role\n  sourceRole\n  entity\n  direction\n  verb\n  event\n  __typename\n}'
        name = 'EntityGraphEdge'
        type = 'EntityGraphEdge'

class FolderParent(BaseModel):
    """A folder is a collection of the things mikro stores. It mimics a folder in a file system and is the top-level container for organising data."""
    __identifier__: ClassVar[Literal['@mikro/folder']] = '@mikro/folder'
    typename: Literal['Folder'] = Field(alias='__typename', default='Folder', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class Folder(MikroFetchable, BaseModel):
    """A folder is a collection of the things mikro stores. It mimics a folder in a file system and is the top-level container for organising data."""
    __identifier__: ClassVar[Literal['@mikro/folder']] = '@mikro/folder'
    typename: Literal['Folder'] = Field(alias='__typename', default='Folder', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    description: str | None = Field(default=None)
    parent: FolderParent | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Folder"""
        document = 'fragment Folder on Folder {\n  descriptors\n  id\n  name\n  description\n  parent {\n    id\n    name\n    __typename\n  }\n  __typename\n}'
        name = 'Folder'
        type = 'Folder'

class GridLayerGrid(GridTrait, BaseModel):
    """A composition that shows **which**: its rows and columns are the members of its world's one or two enumerating axes (INDEX, CHANNEL, CATEGORY), in order and with no distance between them, and a value is drawn as a cell's colour. Beside a scene, which shows *where* (screen axes a place), and a chart, which shows *how much* (values as position): row 3 of a grid comes after row 2, it is not one unit from it. Examples: a sparse matrix of genes against cells as a heatmap; a long-form table's mean per cell and channel; a plate's wells. It adopts its world -- the space whose members it lays out -- names data through lenses and owns none of it"""
    __identifier__: ClassVar[Literal['@mikro/grid']] = '@mikro/grid'
    typename: Literal['Grid'] = Field(alias='__typename', default='Grid', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class GridLayerAsAffine(BaseModel):
    """A whole placement path composed into one affine map, labelled with the axes it is written over. `matrix` is M x (N+1) with rows outermost -- the same layout an AffineTransformation's `affine` uses -- its columns in `inputAxes` order and its last column the translation. **`outputAxes` names only the destination axes the path actually constrains**: a (c,y,x) dataset registered on (y,x) into a (t,z,y,x) world gets two rows, not four, because the registration says nothing about t and z and a zero row there would pin the data at their origin rather than leave it unstated. `total` is whether the map covers every destination axis"""
    typename: Literal['AffinePlacement'] = Field(alias='__typename', default='AffinePlacement', exclude=True)
    matrix: tuple[tuple[float, ...], ...]
    'The composed map, M x (N+1), rows outermost. One row per axis in `outputAxes`, one column per axis in `inputAxes`, plus a final translation column'
    input_axes: tuple[str, ...] = Field(alias='inputAxes')
    "The axes the matrix's columns are in, which is the layer's own source coordinate system's axis order"
    output_axes: tuple[str, ...] = Field(alias='outputAxes')
    "The destination axes the matrix's rows are in, in the world's own axis order. An axis the path says nothing about has no row at all"
    total: bool
    'Whether `outputAxes` and `fields` together cover every axis of the destination space. False for a partial registration -- an honest map over the axes it names, and silence about the rest'
    model_config = ConfigDict(frozen=True)

class GridLayerHeatmapLensBase(BaseModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    model_config = ConfigDict(frozen=True)

class GridLayerHeatmapLensBaseAnnotationLens(GridLayerHeatmapLensBase, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class GridLayerHeatmapLensBaseArrayLens(GridLayerHeatmapLensBase, Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class GridLayerHeatmapLensBaseFixtureLens(GridLayerHeatmapLensBase, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class GridLayerHeatmapLensBaseMeshLens(GridLayerHeatmapLensBase, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class GridLayerHeatmapLensBaseNetworkLens(GridLayerHeatmapLensBase, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class GridLayerHeatmapLensBaseSparseLens(GridLayerHeatmapLensBase, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class GridLayerHeatmapLensBaseTableLens(GridLayerHeatmapLensBase, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class GridLayerHeatmapLensBaseCatchAll(GridLayerHeatmapLensBase, BaseModel):
    """Catch all class for GridLayerHeatmapLensBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GridLayerCellsLensWindows(BaseModel):
    """A value window along a named axis of a container that is not an array: the positions kept, by value, with an open side as null"""
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class GridLayerCellsLens(BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[GridLayerCellsLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class GridLayerCellsTable(HasParquestStoreTrait, TableDatasetLensTrait, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class GridLayerBase(BaseModel):
    """A layer drawn in a grid: a lens placed in the grid's world, covering its rows and columns, each cell coloured by a value. It carries view state only; where its data sits (`asAffine`, `placement`) is derived from the graph on read. The concrete kind says what it reads: HeatmapGridLayer an array or a sparse matrix, CellsGridLayer a table's rows"""
    id: ID
    kind: GridLayerKind
    name: str | None = Field(default=None)
    grid: GridLayerGrid
    visible: bool
    order: int
    opacity: float
    colormap: ColorMap
    'How a value becomes a colour'
    min: float | None = Field(default=None)
    'The value drawn at the bottom of the colormap. Null lets the viewer choose'
    max: float | None = Field(default=None)
    'The value drawn at the top of the colormap. Null lets the viewer choose'
    placement: PlacementState
    "Whether this layer has a place in its grid's world, and if not, why not. Derived, never stored"
    as_affine: GridLayerAsAffine | None = Field(default=None, alias='asAffine')
    "This layer's placement composed into one affine map from its lens' space onto the grid's world: which of its positions is which row and column. Derived on read. Null when the layer is no longer placed"

class GridLayerCatch(GridLayerBase):
    """Catch all class for GridLayerBase"""
    typename: str = Field(alias='__typename', exclude=True)
    "A layer drawn in a grid: a lens placed in the grid's world, covering its rows and columns, each cell coloured by a value. It carries view state only; where its data sits (`asAffine`, `placement`) is derived from the graph on read. The concrete kind says what it reads: HeatmapGridLayer an array or a sparse matrix, CellsGridLayer a table's rows"
    id: ID
    kind: GridLayerKind
    name: str | None = Field(default=None)
    grid: GridLayerGrid
    visible: bool
    order: int
    opacity: float
    colormap: ColorMap
    'How a value becomes a colour'
    min: float | None = Field(default=None)
    'The value drawn at the bottom of the colormap. Null lets the viewer choose'
    max: float | None = Field(default=None)
    'The value drawn at the top of the colormap. Null lets the viewer choose'
    placement: PlacementState
    "Whether this layer has a place in its grid's world, and if not, why not. Derived, never stored"
    as_affine: GridLayerAsAffine | None = Field(default=None, alias='asAffine')
    "This layer's placement composed into one affine map from its lens' space onto the grid's world: which of its positions is which row and column. Derived on read. Null when the layer is no longer placed"

class GridLayerCellsGridLayer(GridLayerBase, BaseModel):
    """A layer that draws a table's rows as cells: each row at its position along the grid's axes (the table's frame), coloured by the value of `valueColumn`. Example: a long-form `(cell, c, mean)` table, cells against channels coloured by `mean`; a plate's `(row, column)` wells coloured by a readout"""
    typename: Literal['CellsGridLayer'] = Field(alias='__typename', default='CellsGridLayer', exclude=True)
    cells_lens: GridLayerCellsLens = Field(alias='cellsLens')
    'The table lens whose rows are drawn: the rows its windows keep'
    cells_table: GridLayerCellsTable = Field(alias='cellsTable')
    'The table dataset whose rows are drawn: the container of the lens'
    value_column: str = Field(alias='valueColumn')
    "The numeric column whose value colours each row's cell"
    value_unit: Unit | None = Field(default=None, alias='valueUnit')
    'The unit of `valueColumn`, as the table declares it. Null when the column declares none'

class GridLayerHeatmapGridLayer(GridLayerBase, BaseModel):
    """A layer that draws an array or a sparse matrix as a heatmap: its lens leaves free exactly the grid's axes, and each position is a cell coloured by the value there. Example: a sparse matrix of genes against cells, read through its whole lens"""
    typename: Literal['HeatmapGridLayer'] = Field(alias='__typename', default='HeatmapGridLayer', exclude=True)
    heatmap_lens: Annotated[GridLayerHeatmapLensBaseAnnotationLens | GridLayerHeatmapLensBaseArrayLens | GridLayerHeatmapLensBaseFixtureLens | GridLayerHeatmapLensBaseMeshLens | GridLayerHeatmapLensBaseNetworkLens | GridLayerHeatmapLensBaseSparseLens | GridLayerHeatmapLensBaseTableLens, Field(discriminator='typename')] | GridLayerHeatmapLensBaseCatchAll = Field(alias='heatmapLens')
    'The array or sparse lens whose values are drawn'

class PartStandsFor(BaseModel):
    """What one piece of hardware is -- a lens type, one detector, a laser, a microscope stand -- by the key the app that saw it gave it. The same `app`, `scope` and `key` in any instrument is the same part. It holds what is true wherever it is used; where it sat and how it was set is a light path's. Parts found to be one are merged, keys and instruments untouched"""
    typename: Literal['Part'] = Field(alias='__typename', default='Part', exclude=True)
    id: ID
    key: str
    'Its identity, namespaced by who issued the identifier'
    model_config = ConfigDict(frozen=True)

class Part(MikroFetchable, BaseModel):
    """What one piece of hardware is -- a lens type, one detector, a laser, a microscope stand -- by the key the app that saw it gave it. The same `app`, `scope` and `key` in any instrument is the same part. It holds what is true wherever it is used; where it sat and how it was set is a light path's. Parts found to be one are merged, keys and instruments untouched"""
    typename: Literal['Part'] = Field(alias='__typename', default='Part', exclude=True)
    id: ID
    key: str
    'Its identity, namespaced by who issued the identifier'
    kind: str
    'The element kind it is, e.g. OBJECTIVE; BODY or SCHEMATIC for a whole microscope'
    label: str
    'The label of the element it was first seen as'
    manufacturer: str | None = Field(default=None)
    'As first seen'
    model: str | None = Field(default=None)
    'As first seen'
    serial_number: str | None = Field(default=None, alias='serialNumber')
    'As first seen'
    created_at: datetime = Field(alias='createdAt')
    'When it was first seen'
    stands_for: PartStandsFor = Field(alias='standsFor')
    'The part it stands for: the one it was merged into, else itself'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Part"""
        document = 'fragment Part on Part {\n  id\n  key\n  kind\n  label\n  manufacturer\n  model\n  serialNumber\n  createdAt\n  standsFor {\n    id\n    key\n    __typename\n  }\n  __typename\n}'
        name = 'Part'
        type = 'Part'

class MrHardwareComponentsSettings(BaseModel):
    """One named device setting, exactly one value slot filled"""
    typename: Literal['Setting'] = Field(alias='__typename', default='Setting', exclude=True)
    name: str
    quantity: GenericQuantity | None = Field(default=None)
    number: float | None = Field(default=None)
    text: str | None = Field(default=None)
    flag: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class MrHardwareComponentsBase(BaseModel):
    """One part of an MR scanner"""
    id: ID
    'Its id in the instrument'
    kind: MrComponentKind
    'What it is'
    label: str | None = Field(default=None)
    'A display label'
    manufacturer: str | None = Field(default=None)
    'Its maker'
    model: str | None = Field(default=None)
    "The maker's model name"
    serial_number: str | None = Field(default=None, alias='serialNumber')
    'Its serial number'
    model_config = ConfigDict(frozen=True)

class MrHardwareComponentsBaseMrCoil(MrHardwareComponentsBase, BaseModel):
    """A coil that transmits, receives or both"""
    typename: Literal['MrCoil'] = Field(alias='__typename', default='MrCoil', exclude=True)
    coil_type: MrCoilType | None = Field(default=None, alias='coilType')
    transmits: bool | None = Field(default=None)
    receives: bool | None = Field(default=None)
    channels: int | None = Field(default=None)
    nuclei: tuple[MrNucleus, ...]

class MrHardwareComponentsBaseMrCustomComponent(MrHardwareComponentsBase, BaseModel):
    """A part no other kind fits. It may have done any step"""
    typename: Literal['MrCustomComponent'] = Field(alias='__typename', default='MrCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')
    description: str | None = Field(default=None)
    settings: tuple[MrHardwareComponentsSettings, ...]

class MrHardwareComponentsBaseMrGradient(MrHardwareComponentsBase, BaseModel):
    """The gradient system"""
    typename: Literal['MrGradient'] = Field(alias='__typename', default='MrGradient', exclude=True)
    max_amplitude: GenericQuantity | None = Field(default=None, alias='maxAmplitude')
    max_slew_rate: GenericQuantity | None = Field(default=None, alias='maxSlewRate')

class MrHardwareComponentsBaseMrMagnet(MrHardwareComponentsBase, BaseModel):
    """The static field"""
    typename: Literal['MrMagnet'] = Field(alias='__typename', default='MrMagnet', exclude=True)
    field_strength: MagneticFluxDensity | None = Field(default=None, alias='fieldStrength')
    bore: Length | None = Field(default=None)

class MrHardwareComponentsBaseMrScanner(MrHardwareComponentsBase, BaseModel):
    """The system as its maker sells it: where the maker, model and serial number of a header belong"""
    typename: Literal['MrScanner'] = Field(alias='__typename', default='MrScanner', exclude=True)

class MrHardwareComponentsBaseCatchAll(MrHardwareComponentsBase, BaseModel):
    """Catch all class for MrHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class MrHardwareGroups(BaseModel):
    """Components of which at most one is engaged at a time"""
    typename: Literal['DeviceComponentGroup'] = Field(alias='__typename', default='DeviceComponentGroup', exclude=True)
    name: str
    components: tuple[ID, ...]
    model_config = ConfigDict(frozen=True)

class MrHardware(MikroFetchable, BaseModel):
    """An MR scanner in typed parts, their wiring and groups"""
    typename: Literal['MrHardware'] = Field(alias='__typename', default='MrHardware', exclude=True)
    components: tuple[Annotated[MrHardwareComponentsBaseMrCoil | MrHardwareComponentsBaseMrCustomComponent | MrHardwareComponentsBaseMrGradient | MrHardwareComponentsBaseMrMagnet | MrHardwareComponentsBaseMrScanner, Field(discriminator='typename')] | MrHardwareComponentsBaseCatchAll, ...]
    groups: tuple[MrHardwareGroups, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for MrHardware"""
        document = 'fragment MrHardware on MrHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on MrMagnet {\n      fieldStrength\n      bore\n    }\n    ... on MrGradient {\n      maxAmplitude\n      maxSlewRate\n    }\n    ... on MrCoil {\n      coilType\n      transmits\n      receives\n      channels\n      nuclei\n    }\n    ... on MrCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}'
        name = 'MrHardware'
        type = 'MrHardware'

class EmHardwareComponentsSettings(BaseModel):
    """One named device setting, exactly one value slot filled"""
    typename: Literal['Setting'] = Field(alias='__typename', default='Setting', exclude=True)
    name: str
    quantity: GenericQuantity | None = Field(default=None)
    number: float | None = Field(default=None)
    text: str | None = Field(default=None)
    flag: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class EmHardwareComponentsBase(BaseModel):
    """One part of an electron microscope"""
    id: ID
    'Its id in the instrument'
    kind: EmComponentKind
    'What it is'
    label: str | None = Field(default=None)
    'A display label'
    manufacturer: str | None = Field(default=None)
    'Its maker'
    model: str | None = Field(default=None)
    "The maker's model name"
    serial_number: str | None = Field(default=None, alias='serialNumber')
    'Its serial number'
    model_config = ConfigDict(frozen=True)

class EmHardwareComponentsBaseEmAperture(EmHardwareComponentsBase, BaseModel):
    """One hole. The holes of a strip are a group, of which one is engaged"""
    typename: Literal['EmAperture'] = Field(alias='__typename', default='EmAperture', exclude=True)
    role: EmLensRole | None = Field(default=None)
    diameter: Length | None = Field(default=None)

class EmHardwareComponentsBaseEmCorrector(EmHardwareComponentsBase, BaseModel):
    """What takes a lens's aberrations away"""
    typename: Literal['EmCorrector'] = Field(alias='__typename', default='EmCorrector', exclude=True)
    role: EmLensRole | None = Field(default=None)
    corrects: tuple[EmAberration, ...]

class EmHardwareComponentsBaseEmCustomComponent(EmHardwareComponentsBase, BaseModel):
    """A part no other kind fits"""
    typename: Literal['EmCustomComponent'] = Field(alias='__typename', default='EmCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')
    description: str | None = Field(default=None)
    settings: tuple[EmHardwareComponentsSettings, ...]

class EmHardwareComponentsBaseEmDetector(EmHardwareComponentsBase, BaseModel):
    """A detector"""
    typename: Literal['EmDetector'] = Field(alias='__typename', default='EmDetector', exclude=True)
    detector_type: EmDetectorType | None = Field(default=None, alias='detectorType')
    pixel_size: Length | None = Field(default=None, alias='pixelSize')

class EmHardwareComponentsBaseEmEnergyFilter(EmHardwareComponentsBase, BaseModel):
    """What sorts the electrons by the energy they lost"""
    typename: Literal['EmEnergyFilter'] = Field(alias='__typename', default='EmEnergyFilter', exclude=True)
    in_column: bool | None = Field(default=None, alias='inColumn')

class EmHardwareComponentsBaseEmIonColumn(EmHardwareComponentsBase, BaseModel):
    """The focused ion beam of a FIB-SEM"""
    typename: Literal['EmIonColumn'] = Field(alias='__typename', default='EmIonColumn', exclude=True)
    species: str | None = Field(default=None)

class EmHardwareComponentsBaseEmLens(EmHardwareComponentsBase, BaseModel):
    """A magnetic lens"""
    typename: Literal['EmLens'] = Field(alias='__typename', default='EmLens', exclude=True)
    role: EmLensRole | None = Field(default=None)
    spherical_aberration: Length | None = Field(default=None, alias='sphericalAberration')
    chromatic_aberration: Length | None = Field(default=None, alias='chromaticAberration')
    focal_length: Length | None = Field(default=None, alias='focalLength')

class EmHardwareComponentsBaseEmMicroscope(EmHardwareComponentsBase, BaseModel):
    """The system as its maker sells it: where the maker, model and serial number of a header belong"""
    typename: Literal['EmMicroscope'] = Field(alias='__typename', default='EmMicroscope', exclude=True)

class EmHardwareComponentsBaseEmMonochromator(EmHardwareComponentsBase, BaseModel):
    """What narrows the beam's energies"""
    typename: Literal['EmMonochromator'] = Field(alias='__typename', default='EmMonochromator', exclude=True)
    energy_spread: GenericQuantity | None = Field(default=None, alias='energySpread')

class EmHardwareComponentsBaseEmPhasePlate(EmHardwareComponentsBase, BaseModel):
    """What shifts the phase of the electrons that did not scatter"""
    typename: Literal['EmPhasePlate'] = Field(alias='__typename', default='EmPhasePlate', exclude=True)

class EmHardwareComponentsBaseEmSource(EmHardwareComponentsBase, BaseModel):
    """What frees the electrons"""
    typename: Literal['EmSource'] = Field(alias='__typename', default='EmSource', exclude=True)
    emitter: EmEmitterType | None = Field(default=None)
    material: str | None = Field(default=None)
    energy_spread: GenericQuantity | None = Field(default=None, alias='energySpread')

class EmHardwareComponentsBaseEmStage(EmHardwareComponentsBase, BaseModel):
    """What holds the specimen"""
    typename: Literal['EmStage'] = Field(alias='__typename', default='EmStage', exclude=True)
    max_tilt: Angle | None = Field(default=None, alias='maxTilt')
    cryo: bool | None = Field(default=None)

class EmHardwareComponentsBaseCatchAll(EmHardwareComponentsBase, BaseModel):
    """Catch all class for EmHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class EmHardwareGroups(BaseModel):
    """Components of which at most one is engaged at a time"""
    typename: Literal['DeviceComponentGroup'] = Field(alias='__typename', default='DeviceComponentGroup', exclude=True)
    name: str
    components: tuple[ID, ...]
    model_config = ConfigDict(frozen=True)

class EmHardware(MikroFetchable, BaseModel):
    """An electron microscope in typed parts, their order in the beam and groups"""
    typename: Literal['EmHardware'] = Field(alias='__typename', default='EmHardware', exclude=True)
    components: tuple[Annotated[EmHardwareComponentsBaseEmAperture | EmHardwareComponentsBaseEmCorrector | EmHardwareComponentsBaseEmCustomComponent | EmHardwareComponentsBaseEmDetector | EmHardwareComponentsBaseEmEnergyFilter | EmHardwareComponentsBaseEmIonColumn | EmHardwareComponentsBaseEmLens | EmHardwareComponentsBaseEmMicroscope | EmHardwareComponentsBaseEmMonochromator | EmHardwareComponentsBaseEmPhasePlate | EmHardwareComponentsBaseEmSource | EmHardwareComponentsBaseEmStage, Field(discriminator='typename')] | EmHardwareComponentsBaseCatchAll, ...]
    groups: tuple[EmHardwareGroups, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for EmHardware"""
        document = 'fragment EmHardware on EmHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on EmSource {\n      emitter\n      material\n      energySpread\n    }\n    ... on EmLens {\n      role\n      sphericalAberration\n      chromaticAberration\n      focalLength\n    }\n    ... on EmAperture {\n      role\n      diameter\n    }\n    ... on EmCorrector {\n      role\n      corrects\n    }\n    ... on EmMonochromator {\n      energySpread\n    }\n    ... on EmEnergyFilter {\n      inColumn\n    }\n    ... on EmDetector {\n      detectorType\n      pixelSize\n    }\n    ... on EmStage {\n      maxTilt\n      cryo\n    }\n    ... on EmIonColumn {\n      species\n    }\n    ... on EmCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}'
        name = 'EmHardware'
        type = 'EmHardware'

class LayerScene(SceneTrait, BaseModel):
    """A composition that shows **where**: every screen axis is an axis of its world -- a place, with a time or space axis -- and each layer is placed there by the graph's edges, so refining a registration moves what is drawn. Values are drawn as appearance: an image's intensity as colour, a table's `area` as the colour or size of its points. The counterpart of a chart, which shows *how much*: there values are drawn as position. The same table lens may be drawn both ways -- nuclei at their `(y, x)` on the image here, at `(area, volume)` in a VALUES chart. If rotating the view makes sense, it is a scene. The scene carries no units of its own -- they are per-axis, on the axes of its world system"""
    __identifier__: ClassVar[Literal['@mikro/scene']] = '@mikro/scene'
    typename: Literal['Scene'] = Field(alias='__typename', default='Scene', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class LayerLens(Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class LayerLens(Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class LayerLens(Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class LayerRedLensSlices(BaseModel):
    """A slice along a named axis, with optional start, stop and step"""
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    step: int | None = Field(default=None)
    'The step size of the slice, or None to use the default step'
    model_config = ConfigDict(frozen=True)

class LayerRedLens(Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    id: ID
    slices: tuple[LayerRedLensSlices, ...]
    'The slices, in the one normalized spelling: dataset axis order, explicit ints, a step always present. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class LayerGreenLensSlices(BaseModel):
    """A slice along a named axis, with optional start, stop and step"""
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    step: int | None = Field(default=None)
    'The step size of the slice, or None to use the default step'
    model_config = ConfigDict(frozen=True)

class LayerGreenLens(Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    id: ID
    slices: tuple[LayerGreenLensSlices, ...]
    'The slices, in the one normalized spelling: dataset axis order, explicit ints, a step always present. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class LayerBlueLensSlices(BaseModel):
    """A slice along a named axis, with optional start, stop and step"""
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    step: int | None = Field(default=None)
    'The step size of the slice, or None to use the default step'
    model_config = ConfigDict(frozen=True)

class LayerBlueLens(Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    id: ID
    slices: tuple[LayerBlueLensSlices, ...]
    'The slices, in the one normalized spelling: dataset axis order, explicit ints, a step always present. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class LayerLens(Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class LayerPhasorRenderTransferIntensity(BaseModel):
    """How a single channel's intensities are mapped to color before compositing"""
    typename: Literal['TransferFunction'] = Field(alias='__typename', default='TransferFunction', exclude=True)
    clim_min: float | None = Field(default=None, alias='climMin')
    clim_max: float | None = Field(default=None, alias='climMax')
    colormap: ColorMap | None = Field(default=None)
    color: tuple[int, ...] | None = Field(default=None)
    gamma: float | None = Field(default=None)
    opacity: float | None = Field(default=None)
    invert: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerPhasorRenderTransferCursors(BaseModel):
    """A region of phasor space, and the color the pixels falling inside it are painted"""
    typename: Literal['PhasorCursor'] = Field(alias='__typename', default='PhasorCursor', exclude=True)
    kind: PhasorCursorKind
    g: float | None = Field(default=None)
    s: float | None = Field(default=None)
    radius: float | None = Field(default=None)
    points: tuple[tuple[float, ...], ...] | None = Field(default=None)
    color: tuple[int, ...] | None = Field(default=None)
    label: str | None = Field(default=None)
    visible: bool
    model_config = ConfigDict(frozen=True)

class LayerPhasorRenderTransfer(BaseModel):
    """How a phasor becomes the pixel's color. The transfer function of a phasor source: it maps the reduction's output -- a (g, s) pair plus a photon count -- rather than a sampled scalar, which is why it is not a TransferFunction"""
    typename: Literal['PhasorTransfer'] = Field(alias='__typename', default='PhasorTransfer', exclude=True)
    mode: PhasorColorMode
    min: GenericQuantity | None = Field(default=None)
    max: GenericQuantity | None = Field(default=None)
    colormap: ColorMap
    weight_by_intensity: bool = Field(alias='weightByIntensity')
    intensity: LayerPhasorRenderTransferIntensity
    cursors: tuple[LayerPhasorRenderTransferCursors, ...]
    model_config = ConfigDict(frozen=True)

class LayerPhasorRender(BaseModel):
    """How a phasor layer draws: which axis is reduced to a phasor, at which harmonic, and how the resulting (g, s) becomes color. The whole recipe of a PHASOR layer, as `labelRender` is the whole recipe of a LABEL one -- for a phasor composited *with* other channels, an IMAGE layer's graph carries a `PhasorNode` instead"""
    typename: Literal['PhasorRender'] = Field(alias='__typename', default='PhasorRender', exclude=True)
    phasor_axis: str = Field(alias='phasorAxis')
    harmonic: int
    transfer: LayerPhasorRenderTransfer
    model_config = ConfigDict(frozen=True)

class LayerLens(Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class LayerLabelRenderColorBysJoinPath(BaseModel):
    """One hop of a join path: the column whose values identify rows of the next table. The target is not named here -- the next step names it, and which of its columns holds row identity is already declared on it"""
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerLabelRenderColorBys(BaseModel):
    """One entry of a label layer's colour picker: colour the mask's objects by a column of the table its FIELD edge keys into, instead of by hashing their id. The table is named, never the join: which of its columns holds row identity is already declared there, and the edge that makes the lookup possible is already in the coordinate graph"""
    typename: Literal['LabelColorBy'] = Field(alias='__typename', default='LabelColorBy', exclude=True)
    kind: ColorSourceKind
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    lens: ID | None = Field(default=None)
    join_path: tuple[LayerLabelRenderColorBysJoinPath, ...] = Field(alias='joinPath')
    colormap: ColorMap | None = Field(default=None)
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerLabelRenderFilterBysJoinPath(BaseModel):
    """One hop of a join path: the column whose values identify rows of the next table. The target is not named here -- the next step names it, and which of its columns holds row identity is already declared on it"""
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerLabelRenderFilterBys(BaseModel):
    """One entry of a label layer's filter picker: draw only the objects whose row in the keyed table satisfies this rule. The sibling of `LabelColorBy` over the same FIELD edge -- same table, same column check -- deciding whether an object is drawn rather than what colour it takes"""
    typename: Literal['LabelFilterBy'] = Field(alias='__typename', default='LabelFilterBy', exclude=True)
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    join_path: tuple[LayerLabelRenderFilterBysJoinPath, ...] = Field(alias='joinPath')
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    values: tuple[str, ...] | None = Field(default=None)
    exclude: bool
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerLabelRender(BaseModel):
    """How a label layer's discrete object ids become color. Not a transfer function and not a node graph: a label map has one source, no compositing tree, and none of an intensity image's vocabulary -- contrast limits, gamma and colormaps are all meaningless over ids"""
    typename: Literal['LabelRender'] = Field(alias='__typename', default='LabelRender', exclude=True)
    seed: int
    background: int
    opacity: float | None = Field(default=None)
    contour: bool
    contour_width: float | None = Field(default=None, alias='contourWidth')
    selected: tuple[int, ...]
    selection_color: tuple[int, ...] | None = Field(default=None, alias='selectionColor')
    show_unselected: bool = Field(alias='showUnselected')
    color_bys: tuple[LayerLabelRenderColorBys, ...] = Field(alias='colorBys')
    active_color_by: int | None = Field(default=None, alias='activeColorBy')
    filter_bys: tuple[LayerLabelRenderFilterBys, ...] = Field(alias='filterBys')
    active_filter_bys: tuple[int, ...] = Field(alias='activeFilterBys')
    model_config = ConfigDict(frozen=True)

class LayerMeshLensWindows(BaseModel):
    """A value window along a named axis of a container that is not an array: the positions kept, by value, with an open side as null"""
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class LayerMeshLens(BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[LayerMeshLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class LayerCollection(MeshCollectionTrait, BaseModel):
    """An immutable collection of meshes, stored as one fabriks prefix. Ask its `store` for an access grant and query the Parquet directly (e.g. with DuckDB) rather than paginating meshes through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/meshcollection']] = '@mikro/meshcollection'
    typename: Literal['MeshCollection'] = Field(alias='__typename', default='MeshCollection', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    label: str
    "What to call this collection: its name, or its store's key when it has none"
    model_config = ConfigDict(frozen=True)

class LayerColorBysJoinPath(BaseModel):
    """One hop of a join path: the column whose values identify rows of the next table. The target is not named here -- the next step names it, and which of its columns holds row identity is already declared on it"""
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerColorBys(BaseModel):
    """One entry of a mesh layer's picker: color the collection's objects by a column of the table its FIELD edge keys into, instead of by the layer's flat material color. The same shape `LabelColorBy` carries, and the same relation -- a collection's ids reach a table exactly as a mask's pixel values do -- plus the caption a picker needs"""
    typename: Literal['MeshColorBy'] = Field(alias='__typename', default='MeshColorBy', exclude=True)
    kind: ColorSourceKind
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    lens: ID | None = Field(default=None)
    join_path: tuple[LayerColorBysJoinPath, ...] = Field(alias='joinPath')
    colormap: ColorMap | None = Field(default=None)
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerFilterBysJoinPath(BaseModel):
    """One hop of a join path: the column whose values identify rows of the next table. The target is not named here -- the next step names it, and which of its columns holds row identity is already declared on it"""
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerFilterBys(BaseModel):
    """One entry of a mesh layer's filter picker: draw only the objects whose row in the keyed table satisfies this rule. The sibling of `MeshColorBy` over the same FIELD edge -- same table, same column check -- deciding whether an object is drawn rather than what colour it takes"""
    typename: Literal['MeshFilterBy'] = Field(alias='__typename', default='MeshFilterBy', exclude=True)
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    join_path: tuple[LayerFilterBysJoinPath, ...] = Field(alias='joinPath')
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    values: tuple[str, ...] | None = Field(default=None)
    exclude: bool
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerTableLensWindows(BaseModel):
    """A value window along a named axis of a container that is not an array: the positions kept, by value, with an open side as null"""
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class LayerTableLens(BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[LayerTableLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class LayerTableDataset(HasParquestStoreTrait, TableDatasetLensTrait, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class LayerNetworkLensWindows(BaseModel):
    """A value window along a named axis of a container that is not an array: the positions kept, by value, with an open side as null"""
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class LayerNetworkLens(BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[LayerNetworkLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class LayerNetworkCollection(NetworkCollectionTrait, BaseModel):
    """An immutable collection of networks, stored as one konnektion prefix. Ask its `store` for an access grant and query the Parquet directly (e.g. with DuckDB) rather than paginating nodes through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/networkcollection']] = '@mikro/networkcollection'
    typename: Literal['NetworkCollection'] = Field(alias='__typename', default='NetworkCollection', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class LayerNetworkColorBysJoinPath(BaseModel):
    """One hop of a join path: the column whose values identify rows of the next table. The target is not named here -- the next step names it, and which of its columns holds row identity is already declared on it"""
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerNetworkColorBys(BaseModel):
    """One entry of a network layer's colour picker. Three kinds where the other pickers have two: COLUMN and SPARSE colour whole objects exactly as a mesh's do, and GRAPH -- this layer kind's own -- colours per node, by a value the collection itself carries (Strahler order, degree, depth, component, a stored radius, a writer's own column). Computed once on the full level-0 graph and only ever subset, so the value is the same at every level a node survives to"""
    typename: Literal['NetworkColorBy'] = Field(alias='__typename', default='NetworkColorBy', exclude=True)
    kind: ColorSourceKind
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    lens: ID | None = Field(default=None)
    attribute: str | None = Field(default=None)
    target: GraphTarget | None = Field(default=None)
    join_path: tuple[LayerNetworkColorBysJoinPath, ...] = Field(alias='joinPath')
    colormap: ColorMap | None = Field(default=None)
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerNetworkFilterBysJoinPath(BaseModel):
    """One hop of a join path: the column whose values identify rows of the next table. The target is not named here -- the next step names it, and which of its columns holds row identity is already declared on it"""
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerNetworkFilterBys(BaseModel):
    """One entry of a network layer's filter picker. A COLUMN or SPARSE rule keeps or drops whole objects, exactly as a mesh's does; a GRAPH rule -- always `min`/`max` bounds over a per-node value the collection carries -- hides individual nodes and segments, which is what 'trunk only' means on an arbor"""
    typename: Literal['NetworkFilterBy'] = Field(alias='__typename', default='NetworkFilterBy', exclude=True)
    kind: ColorSourceKind
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    lens: ID | None = Field(default=None)
    attribute: str | None = Field(default=None)
    target: GraphTarget | None = Field(default=None)
    join_path: tuple[LayerNetworkFilterBysJoinPath, ...] = Field(alias='joinPath')
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    values: tuple[str, ...] | None = Field(default=None)
    exclude: bool
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerAnnotationColorBysJoinPath(BaseModel):
    """One hop of a join path: the column whose values identify rows of the next table. The target is not named here -- the next step names it, and which of its columns holds row identity is already declared on it"""
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerAnnotationColorBys(BaseModel):
    """One entry of a label layer's colour picker: colour the mask's objects by a column of the table its FIELD edge keys into, instead of by hashing their id. The table is named, never the join: which of its columns holds row identity is already declared there, and the edge that makes the lookup possible is already in the coordinate graph"""
    typename: Literal['LabelColorBy'] = Field(alias='__typename', default='LabelColorBy', exclude=True)
    kind: ColorSourceKind
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    lens: ID | None = Field(default=None)
    join_path: tuple[LayerAnnotationColorBysJoinPath, ...] = Field(alias='joinPath')
    colormap: ColorMap | None = Field(default=None)
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerTableLensWindows(BaseModel):
    """A value window along a named axis of a container that is not an array: the positions kept, by value, with an open side as null"""
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class LayerTableLens(BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[LayerTableLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class LayerTableDataset(HasParquestStoreTrait, TableDatasetLensTrait, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class LayerPointColorBysJoinPath(BaseModel):
    """One hop of a join path: the column whose values identify rows of the next table. The target is not named here -- the next step names it, and which of its columns holds row identity is already declared on it"""
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerPointColorBys(BaseModel):
    """One entry of a label layer's colour picker: colour the mask's objects by a column of the table its FIELD edge keys into, instead of by hashing their id. The table is named, never the join: which of its columns holds row identity is already declared there, and the edge that makes the lookup possible is already in the coordinate graph"""
    typename: Literal['LabelColorBy'] = Field(alias='__typename', default='LabelColorBy', exclude=True)
    kind: ColorSourceKind
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    lens: ID | None = Field(default=None)
    join_path: tuple[LayerPointColorBysJoinPath, ...] = Field(alias='joinPath')
    colormap: ColorMap | None = Field(default=None)
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerPointFilterBysJoinPath(BaseModel):
    """One hop of a join path: the column whose values identify rows of the next table. The target is not named here -- the next step names it, and which of its columns holds row identity is already declared on it"""
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerPointFilterBys(BaseModel):
    """One entry of a label layer's filter picker: draw only the objects whose row in the keyed table satisfies this rule. The sibling of `LabelColorBy` over the same FIELD edge -- same table, same column check -- deciding whether an object is drawn rather than what colour it takes"""
    typename: Literal['LabelFilterBy'] = Field(alias='__typename', default='LabelFilterBy', exclude=True)
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    join_path: tuple[LayerPointFilterBysJoinPath, ...] = Field(alias='joinPath')
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    values: tuple[str, ...] | None = Field(default=None)
    exclude: bool
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerLens(Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class LayerFixtureLensWindows(BaseModel):
    """A value window along a named axis of a container that is not an array: the positions kept, by value, with an open side as null"""
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class LayerFixtureLens(BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)
    id: ID
    windows: tuple[LayerFixtureLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class LayerFixture(BaseModel):
    """A piece of hardware around the sample -- a coverslip, a dish, a holder -- stored as one binary glTF. Ask its `store` for an `accessGrant` and load the file whole; its space's axes carry the units its vertices are in"""
    __identifier__: ClassVar[Literal['@mikro/fixture']] = '@mikro/fixture'
    typename: Literal['Fixture'] = Field(alias='__typename', default='Fixture', exclude=True)
    id: ID
    label: str
    "What to call this model: its name, or its file's original name when it has none"
    model_config = ConfigDict(frozen=True)

class LayerBase(BaseModel):
    """A layer placed in a scene and alpha-blended over the layers below it. It carries view state only: a spatial fact is a coordinate system or a transformation edge, never a field here, and every spatial question a layer answers -- `pathToWorld`, `placement`, `placementValidity`, `placementInvariance` -- is derived from the graph on read and stored nowhere, so refining one edge updates every layer that looks through it. Which columns hold a point layer's coordinates is likewise the table dataset's declaration, not a per-layer copy. The concrete kind carries its own data source and render settings: IntensityLayer, RgbLayer, PhasorLayer and LabelLayer each state a recipe of fixed shape as fields, ImageLayer carries a composable render graph for the layers that genuinely composite, and AnnotationLayer, PointLayer, TrackLayer, MeshLayer and NetworkLayer draw through a lens over a collection or a table -- every layer, of every kind, draws through a lens of its source's kind."""
    id: ID
    kind: LayerKind
    name: str | None = Field(default=None)
    scene: LayerScene

class LayerCatch(LayerBase):
    """Catch all class for LayerBase"""
    typename: str = Field(alias='__typename', exclude=True)
    "A layer placed in a scene and alpha-blended over the layers below it. It carries view state only: a spatial fact is a coordinate system or a transformation edge, never a field here, and every spatial question a layer answers -- `pathToWorld`, `placement`, `placementValidity`, `placementInvariance` -- is derived from the graph on read and stored nowhere, so refining one edge updates every layer that looks through it. Which columns hold a point layer's coordinates is likewise the table dataset's declaration, not a per-layer copy. The concrete kind carries its own data source and render settings: IntensityLayer, RgbLayer, PhasorLayer and LabelLayer each state a recipe of fixed shape as fields, ImageLayer carries a composable render graph for the layers that genuinely composite, and AnnotationLayer, PointLayer, TrackLayer, MeshLayer and NetworkLayer draw through a lens over a collection or a table -- every layer, of every kind, draws through a lens of its source's kind."
    id: ID
    kind: LayerKind
    name: str | None = Field(default=None)
    scene: LayerScene

class LayerAnnotationLayer(LayerBase, BaseModel):
    """A layer that renders an annotation collection's drawn shapes (polygons, boxes, ellipses, lines, paths) in a scene. One layer per collection: per-shape styling lives on the annotations themselves."""
    typename: Literal['AnnotationLayer'] = Field(alias='__typename', default='AnnotationLayer', exclude=True)
    active_color_by: int | None = Field(default=None, alias='activeColorBy')
    'Which entry of `colorBys` is drawn, as an index into it. Null draws each shape in its own stroke and fill'
    annotation_color_bys: tuple[LayerAnnotationColorBys, ...] = Field(alias='annotationColorBys')
    'The colourings this layer offers, in the order a picker should show them. Each names a column of a table keyed by this collection: a shape takes the value of the row its `index` keys. Empty means there is nothing to pick'

class LayerFixtureLayer(LayerBase, BaseModel):
    """A layer that renders a fixture -- a coverslip, a dish, a holder -- placed in a scene. The model's own materials are drawn unless `materialColor` overrides them."""
    typename: Literal['FixtureLayer'] = Field(alias='__typename', default='FixtureLayer', exclude=True)
    fixture_lens: LayerFixtureLens = Field(alias='fixtureLens')
    'The fixture lens this layer draws through'
    fixture: LayerFixture | None = Field(default=None)
    "The fixture this layer renders: the container of the lens. Its geometry is the glTF file in the model's `store`, fetched whole rather than through this API"
    material_color: tuple[int, ...] | None = Field(default=None, alias='materialColor')
    "One RGBA colour replacing every material of the model, each component 0..255. Null draws the model's own materials as authored"
    wireframe: bool
    'Whether the model is drawn as a wireframe instead of solid surfaces'

class LayerImageLayer(LayerBase, BaseModel):
    """The general image layer: array (lens) data rendered through a composable render graph. The kind for a layer that actually **composites** -- several channels blended together, a hand-authored transfer curve, a solid tint, per-channel opacity. When the recipe's shape is fixed instead, one of IntensityLayer, RgbLayer or PhasorLayer says so directly and carries its settings as fields, which is why those are not this type with a flag. Its rendering is described entirely by the render graph; its placement, entirely by the coordinate graph."""
    typename: Literal['ImageLayer'] = Field(alias='__typename', default='ImageLayer', exclude=True)
    lens: LayerLens
    "The array lens this layer draws through: the selection, and the space the data is placed from. Read through the layer's own prefetch rather than the optimizer's, which cannot follow a polymorphic foreign key to the kind"

class LayerIntensityLayer(LayerBase, BaseModel):
    """A single-channel lens through one colormap -- or one solid tint -- with contrast limits and gamma, optionally projected over z. Which channel is drawn is the lens' selection, not a field here. The fluorescence workhorse, and the layer a renderer can take straight to a single-channel texture and a LUT without walking a tree. Its settings are fields rather than a render graph because there is nothing here to composite: the graph form of this was a blend node with a single child, and additively blending one thing is that thing. Anything that *would* need the tree -- a second channel, an authored transfer curve, per-channel opacity -- is an ImageLayer. A tint is not among them: it names the hue one ramp ends at, which is what `colormap` does, so it is a field here rather than a reason to author a graph."""
    typename: Literal['IntensityLayer'] = Field(alias='__typename', default='IntensityLayer', exclude=True)
    lens: LayerLens
    "The array lens this layer draws through: the selection, and the space the data is placed from. Read through the layer's own prefetch rather than the optimizer's, which cannot follow a polymorphic foreign key to the kind"
    intensity_colormap: ColorMap = Field(alias='intensityColormap')
    color: tuple[int, ...] | None = Field(default=None)
    clim_min: float | None = Field(default=None, alias='climMin')
    clim_max: float | None = Field(default=None, alias='climMax')
    gamma: float | None = Field(default=None)
    projection_mode: ProjectionMode | None = Field(default=None, alias='projectionMode')

class LayerLabelLayer(LayerBase, BaseModel):
    """A layer that renders array (lens) data whose values are discrete object ids -- a segmentation or an instance map. It shares the image layer's source and the same coordinate-graph placement, and none of its render settings: contrast limits, gamma, colormaps and intensity projections are all meaningless over ids."""
    typename: Literal['LabelLayer'] = Field(alias='__typename', default='LabelLayer', exclude=True)
    lens: LayerLens
    "The array lens this layer draws through: the selection, and the space the data is placed from. Read through the layer's own prefetch rather than the optimizer's, which cannot follow a polymorphic foreign key to the kind"
    label_render: LayerLabelRender | None = Field(default=None, alias='labelRender')
    "How this layer's object ids become color: the hashing, the transparent background id, contour-or-fill, the selection, and any `colorBy`"
    placement: PlacementState
    "Whether this layer has a place in its scene's world, and if not, why not. A null `pathToWorld` means three different things -- nobody has registered this data yet, its geometry did not survive the operation that produced it and it can never be placed, or it is registered per index and you have not said which index -- and a client should not have to guess which. UNREGISTERED is a gap to close; UNMAPPABLE is a fact to badge; CONDITIONAL is a placement to ask again for with `at`. Pass the same `at` you would pass `pathToWorld` to be told about that coordinate. Derived, never stored"
    placement_validity: PlacementValidity = Field(alias='placementValidity')
    "How much this layer's placement is actually known: the weakest edge on its path to world. UNKNOWN while the path rests on an edge a client marked as guessed, and when there is no path at all; MANUAL once someone authored the registration; VALIDATED once it was checked, and by construction when the path is empty -- data in its own space is placed exactly. A layer placed per index reports one of its scoped routes rather than UNKNOWN; pass `at` for that coordinate's exact answer. Derived, never stored -- and distinct from a single edge's `validity`: this is the minimum over the whole path"

class LayerMeshLayer(LayerBase, BaseModel):
    """A layer that renders a 3D mesh (surface reconstruction / isosurface) placed and styled in a scene."""
    typename: Literal['MeshLayer'] = Field(alias='__typename', default='MeshLayer', exclude=True)
    mesh_lens: LayerMeshLens = Field(alias='meshLens')
    'The mesh lens this layer draws through'
    collection: LayerCollection | None = Field(default=None)
    "The immutable, coordinate-system-anchored mesh collection this layer renders: the container of the lens. Its geometry is fetched from the collection's Parquet catalog, not through this API"
    material_color: tuple[int, ...] | None = Field(default=None, alias='materialColor')
    wireframe: bool
    shading: MeshShading
    max_level: int | None = Field(default=None, alias='maxLevel')
    color_bys: tuple[LayerColorBys, ...] = Field(alias='colorBys')
    "The colourings this layer offers, in the order a picker should show them. Each is a column of a table this collection's FIELD edge keys into, already checked to be reachable and to exist. Empty means there is nothing to pick and the material color is the rendering"
    active_color_by: int | None = Field(default=None, alias='activeColorBy')
    'Which entry of `colorBys` is drawn, as an index into it. Null means the flat `materialColor` is what is drawn -- the distinction between a surface and a measurement rendered on one'
    filter_bys: tuple[LayerFilterBys, ...] = Field(alias='filterBys')
    "The filters this layer offers, in the order a picker should show them. Each keeps or drops objects by a column of a table this collection's FIELD edge keys into, already checked to be reachable and to exist. Empty means nothing is offered and every object draws"
    active_filter_bys: tuple[int, ...] = Field(alias='activeFilterBys')
    'Which entries of `filterBys` are applied, as indices into it. They combine with AND: an object is drawn when every active rule keeps it. Empty applies none of them, so everything draws'
    placement: PlacementState
    "Whether this layer has a place in its scene's world, and if not, why not. A null `pathToWorld` means three different things -- nobody has registered this data yet, its geometry did not survive the operation that produced it and it can never be placed, or it is registered per index and you have not said which index -- and a client should not have to guess which. UNREGISTERED is a gap to close; UNMAPPABLE is a fact to badge; CONDITIONAL is a placement to ask again for with `at`. Pass the same `at` you would pass `pathToWorld` to be told about that coordinate. Derived, never stored"
    placement_validity: PlacementValidity = Field(alias='placementValidity')
    "How much this layer's placement is actually known: the weakest edge on its path to world. UNKNOWN while the path rests on an edge a client marked as guessed, and when there is no path at all; MANUAL once someone authored the registration; VALIDATED once it was checked, and by construction when the path is empty -- data in its own space is placed exactly. A layer placed per index reports one of its scoped routes rather than UNKNOWN; pass `at` for that coordinate's exact answer. Derived, never stored -- and distinct from a single edge's `validity`: this is the minimum over the whole path"

class LayerNetworkLayer(LayerBase, BaseModel):
    """A layer that renders a node/edge network -- a traced arbor, a vessel tree, a connectome -- placed and styled in a scene. Its segments are drawn as camera-facing quads rather than GL lines, which is what makes a width in scene units meaningful."""
    typename: Literal['NetworkLayer'] = Field(alias='__typename', default='NetworkLayer', exclude=True)
    network_lens: LayerNetworkLens = Field(alias='networkLens')
    'The network lens this layer draws through'
    network_collection: LayerNetworkCollection | None = Field(default=None, alias='networkCollection')
    "The immutable, coordinate-system-anchored network collection this layer renders: the container of the lens. Its nodes and edges are fetched from the collection's Parquet catalog, not through this API"
    material_color: tuple[int, ...] | None = Field(default=None, alias='materialColor')
    network_line_width: float | None = Field(default=None, alias='networkLineWidth')
    'The flat width of every segment, in scene units. A well-defined length only from `placementInvariance` SIMILARITY up. Overridden where `nodeSizeColumn` or `edgeWidthColumn` is set'
    node_size_column: str | None = Field(default=None, alias='nodeSizeColumn')
    "The per-node column giving each node's radius, so a segment tapers between its endpoints -- the shape traced morphology actually has. Wins over `edgeWidthColumn`, being the more specific statement"
    edge_width_column: str | None = Field(default=None, alias='edgeWidthColumn')
    'The per-edge column giving each segment one uniform width. Ignored when `nodeSizeColumn` is set'
    directed: bool
    'Whether the edge direction is drawn, e.g. as arrowheads. A render setting, never a fact about the graph: an edge is always stored source-to-target'
    show_nodes: bool = Field(alias='showNodes')
    'Whether a glyph is drawn at each node as well as the segments between them'
    network_max_level: int | None = Field(default=None, alias='networkMaxLevel')
    network_color_bys: tuple[LayerNetworkColorBys, ...] = Field(alias='networkColorBys')
    'The colourings this layer offers, in the order a picker should show them. A COLUMN or SPARSE entry colours whole objects, already checked reachable; a GRAPH entry colours per node, by a value the collection itself carries, already checked against its manifest. Empty means there is nothing to pick and the material color is the rendering'
    network_active_color_by: int | None = Field(default=None, alias='networkActiveColorBy')
    'Which entry of `colorBys` is drawn, as an index into it. Null means the flat `materialColor` is what is drawn'
    network_filter_bys: tuple[LayerNetworkFilterBys, ...] = Field(alias='networkFilterBys')
    'The filters this layer offers, in the order a picker should show them. A COLUMN or SPARSE rule keeps or drops whole objects; a GRAPH rule hides individual nodes and segments by a per-node value the collection carries. Empty means nothing is offered and everything draws'
    network_active_filter_bys: tuple[int, ...] = Field(alias='networkActiveFilterBys')
    'Which entries of `filterBys` are applied, as indices into it. They combine with AND: something is drawn when every active rule keeps it. Empty applies none of them, so everything draws'
    placement: PlacementState
    "Whether this layer has a place in its scene's world, and if not, why not. A null `pathToWorld` means three different things -- nobody has registered this data yet, its geometry did not survive the operation that produced it and it can never be placed, or it is registered per index and you have not said which index -- and a client should not have to guess which. UNREGISTERED is a gap to close; UNMAPPABLE is a fact to badge; CONDITIONAL is a placement to ask again for with `at`. Pass the same `at` you would pass `pathToWorld` to be told about that coordinate. Derived, never stored"
    placement_validity: PlacementValidity = Field(alias='placementValidity')
    "How much this layer's placement is actually known: the weakest edge on its path to world. UNKNOWN while the path rests on an edge a client marked as guessed, and when there is no path at all; MANUAL once someone authored the registration; VALIDATED once it was checked, and by construction when the path is empty -- data in its own space is placed exactly. A layer placed per index reports one of its scoped routes rather than UNKNOWN; pass `at` for that coordinate's exact answer. Derived, never stored -- and distinct from a single edge's `validity`: this is the minimum over the whole path"
    placement_invariance: TransformInvariance = Field(alias='placementInvariance')
    "Which geometric properties survive the whole walk from this layer's data to its scene's world: the weakest edge on its path. ISOMETRY means a distance measured in the data IS that distance in world; SIMILARITY means shapes and angles transfer and every length needs one common factor; AFFINE means only parallelism and area ratios do, so an angle or a distance read in the data means nothing in world; DIFFEOMORPHIC means nothing metric survives anywhere; NONE means there is no path at all. This is what says whether a scalar length in scene units (`pointSize`, `lineWidth`, a stroke width, a camera zoom) is well defined for this layer: it is, from SIMILARITY up. A layer placed per index reports one of its scoped routes rather than NONE; pass `at` for that coordinate's exact answer. Derived, never stored -- and distinct from a single edge's `invariance`, this being the minimum over the whole path. `placement` says which of the reasons a NONE layer has"
    placement_relation: FrameRelation | None = Field(default=None, alias='placementRelation')
    "Who this layer shows against whose frame its scene's world is: the first and last owned frames on its placement path compared. WITHIN (the same specimen: its own measurement), NORMALIZING (into an atlas), ACROSS (another specimen). UNKNOWN through a frame no one owns. Null without a path. With `placementInvariance`: a length is the specimen's own only WITHIN and from SIMILARITY up"

class LayerPhasorLayer(LayerBase, BaseModel):
    """One axis of a lens -- MICROTIME or SPECTRUM -- reduced per pixel to a phasor and coloured by it: over microtime the phase reads as a fluorescence lifetime, over a spectrum as a spectral centre of mass. Its recipe lives in `phasorRender` rather than in fields, as a label layer's lives in `labelRender`, because a phasor's transfer maps the *reduction's* output -- a (g, s) pair plus a photon count -- and carries a list of cursors. A phasor composited *with* an ordinary intensity channel is still expressible: that is an ImageLayer whose graph carries a `PhasorNode`."""
    typename: Literal['PhasorLayer'] = Field(alias='__typename', default='PhasorLayer', exclude=True)
    lens: LayerLens
    "The array lens this layer draws through: the selection, and the space the data is placed from. Read through the layer's own prefetch rather than the optimizer's, which cannot follow a polymorphic foreign key to the kind"
    phasor_render: LayerPhasorRender | None = Field(default=None, alias='phasorRender')
    'Which axis is reduced to a phasor, at which harmonic, and how the resulting (g, s) becomes color'

class LayerPointLayer(LayerBase, BaseModel):
    """A layer that renders a point cloud (e.g. SMLM localisations, centroids) from a table dataset."""
    typename: Literal['PointLayer'] = Field(alias='__typename', default='PointLayer', exclude=True)
    table_lens: LayerTableLens = Field(alias='tableLens')
    "The table lens this layer draws through: the rows its windows keep, in the table's own space"
    table_dataset: LayerTableDataset = Field(alias='tableDataset')
    'The table dataset the points are drawn from: the container of the lens. Its declared coordinate columns provide the coordinates and its own system provides the placement -- the column fields below are derived from its schema, never stored per layer'
    point_size: float | None = Field(default=None, alias='pointSize')
    colormap: ColorMap | None = Field(default=None)
    active_color_by: int | None = Field(default=None, alias='activeColorBy')
    'Which entry of `colorBys` is drawn, as an index into it. Null means every point takes the flat colour -- the distinction between a position and a measurement drawn at one'
    point_color_bys: tuple[LayerPointColorBys, ...] = Field(alias='pointColorBys')
    "The colourings this layer offers, in the order a picker should show them. Each names a column of a table this layer's ids key into, or one slice of a sparse matrix they index, already checked to be reachable. Empty means there is nothing to pick"
    active_filter_bys: tuple[int, ...] = Field(alias='activeFilterBys')
    'Which entries of `filterBys` are applied, as indices into it. They combine with AND: a point is drawn when every active rule keeps it. Empty applies none of them, so everything draws'
    point_filter_bys: tuple[LayerPointFilterBys, ...] = Field(alias='pointFilterBys')
    "The filters this layer offers, in the order a picker should show them. Each keeps or drops points by a column of a table this layer's ids key into. Empty means nothing is offered and every point draws"

class LayerRgbLayer(LayerBase, BaseModel):
    """Three single-channel lenses, each a crop of `lens`, as the red, green and blue components of one picture -- a photograph, a brightfield slide -- sharing one pair of contrast limits. A renderer can upload this as a single RGB texture in one pass. Its own kind rather than a three-child blend because the two are **indistinguishable as graphs**, and a three-marker fluorescence acquisition coloured red/green/blue is by far the commoner reading of that shape -- so as a graph the authored fact was destroyed at write time. Never inferred, for the same reason. There is no per-channel colormap here and no per-channel visibility: the channel *is* the colour, and the three are components of one picture rather than three signals to hide and reorder separately. Wanting to do that means wanting three layers, or an ImageLayer."""
    typename: Literal['RgbLayer'] = Field(alias='__typename', default='RgbLayer', exclude=True)
    lens: LayerLens
    "The array lens this layer draws through: the selection, and the space the data is placed from. Read through the layer's own prefetch rather than the optimizer's, which cannot follow a polymorphic foreign key to the kind"
    red_lens: LayerRedLens = Field(alias='redLens')
    'The single-channel lens drawn as red: a crop of `lens` with its channel axis at one position'
    green_lens: LayerGreenLens = Field(alias='greenLens')
    'The single-channel lens drawn as green: a crop of `lens` with its channel axis at one position'
    blue_lens: LayerBlueLens = Field(alias='blueLens')
    'The single-channel lens drawn as blue: a crop of `lens` with its channel axis at one position'
    clim_min: float | None = Field(default=None, alias='climMin')
    clim_max: float | None = Field(default=None, alias='climMax')

class LayerTrackLayer(LayerBase, BaseModel):
    """A layer that renders trajectories (e.g. particle/cell tracks) from a table dataset, grouped by its TRACK_ID column."""
    typename: Literal['TrackLayer'] = Field(alias='__typename', default='TrackLayer', exclude=True)
    table_lens: LayerTableLens = Field(alias='tableLens')
    "The table lens this layer draws through: the rows its windows keep, in the table's own space"
    table_dataset: LayerTableDataset = Field(alias='tableDataset')
    'The table dataset the tracks are drawn from: the container of the lens. Its coordinate and TRACK_ID columns provide the trajectories -- the column fields below are derived from its schema, never stored per layer'
    color_by_column: str | None = Field(default=None, alias='colorByColumn')
    line_width: float | None = Field(default=None, alias='lineWidth')
    colormap: ColorMap | None = Field(default=None)
    track_id_column: str | None = Field(default=None, alias='trackIdColumn')
    "The dataset's TRACK_ID column, which groups rows into tracks"

class LayerVectorLayer(LayerBase, BaseModel):
    """A vector-valued lens -- an optical flow, a deformation field, an orientation map -- drawn as glyphs sampled from the grid. The sixth lens-backed kind, and the value domain is what earns it one, for LabelLayer's reason: the lens carries a DISPLACEMENT axis whose positions are the components of a per-point offset, so the axis is read as geometry, and none of the intensity vocabulary (a channel, a gamma, a projection) survives that. Which axis holds the components is derived (`vectorAxis`), never stored -- a per-layer copy could disagree with the axes themselves. What the layer carries is honestly view state: a glyph style, a sampling stride, a magnitude scale and a magnitude colormap window, and two layers over one field may disagree about all of it -- a coarse overview beside a dense inset."""
    typename: Literal['VectorLayer'] = Field(alias='__typename', default='VectorLayer', exclude=True)
    lens: LayerLens
    "The array lens this layer draws through: the selection, and the space the data is placed from. Read through the layer's own prefetch rather than the optimizer's, which cannot follow a polymorphic foreign key to the kind"

class Slice(MikroFetchable, BaseModel):
    """A slice along a named axis, with optional start, stop and step"""
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    step: int | None = Field(default=None)
    'The step size of the slice, or None to use the default step'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Slice"""
        document = 'fragment Slice on Slice {\n  axis\n  start\n  stop\n  step\n  __typename\n}'
        name = 'Slice'
        type = 'Slice'

class Window(MikroFetchable, BaseModel):
    """A value window along a named axis of a container that is not an array: the positions kept, by value, with an open side as null"""
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Window"""
        document = 'fragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}'
        name = 'Window'
        type = 'Window'

class NominalTunable(BaseModel):
    """Spectral window"""
    typename: Literal['Spectrum'] = Field(alias='__typename', default='Spectrum', exclude=True)
    min: Length
    max: Length
    model_config = ConfigDict(frozen=True)

class NominalBands(BaseModel):
    """Spectral window"""
    typename: Literal['Spectrum'] = Field(alias='__typename', default='Spectrum', exclude=True)
    min: Length
    max: Length
    model_config = ConfigDict(frozen=True)

class Nominal(MikroFetchable, BaseModel):
    """What a piece is sold as; only the fields its kind has are ever filled"""
    typename: Literal['Nominal'] = Field(alias='__typename', default='Nominal', exclude=True)
    wavelength: Length | None = Field(default=None)
    "A source's line, e.g. '488 nm'"
    bandwidth: Length | None = Field(default=None)
    'How broad a source is: the full width at half maximum'
    tunable: NominalTunable | None = Field(default=None)
    'The range a source can be tuned over'
    lamp_type: str | None = Field(default=None, alias='lampType')
    "e.g. 'halogen', 'led'"
    focal_length: Length | None = Field(default=None, alias='focalLength')
    "A lens' focal length"
    numerical_aperture: float | None = Field(default=None, alias='numericalAperture')
    'Numerical aperture'
    magnification: float | None = Field(default=None)
    "An objective's engraved magnification, or a camera adapter's"
    design_tube_length: Length | None = Field(default=None, alias='designTubeLength')
    "The tube lens an objective's magnification is engraved for, e.g. '200 mm'"
    immersion: str | None = Field(default=None)
    'The medium an objective is made for'
    working_distance: Length | None = Field(default=None, alias='workingDistance')
    'Working distance'
    bands: tuple[NominalBands, ...] | None = Field(default=None)
    'What a filter lets through'
    reflects: float | None = Field(default=None)
    'The fraction a splitter reflects, 0-1'
    pixel_size: Length | None = Field(default=None, alias='pixelSize')
    "A camera's physical pixel, unbinned"
    width: int | None = Field(default=None)
    'Pixels across'
    height: int | None = Field(default=None)
    'Pixels down'
    retardance: float | None = Field(default=None)
    "Retardance in waves: a waveplate's, or a phase ring's"
    vortex_charge: int | None = Field(default=None, alias='vortexCharge')
    'Turns of phase a vortex plate adds around the axis: 1 makes a doughnut beam'
    line_spacing: Length | None = Field(default=None, alias='lineSpacing')
    'From one line of a grating to the next'
    free_spectral_range: Frequency | None = Field(default=None, alias='freeSpectralRange')
    "After how much an etalon's spectrum repeats"
    elements: int | None = Field(default=None)
    'How many detectors are read as this one: 32 for an Airyscan'
    modes: tuple[DetectorMode, ...] | None = Field(default=None)
    'The modes a detector or camera can work in. One: it can only ever work in that'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Nominal"""
        document = 'fragment Nominal on Nominal {\n  wavelength\n  bandwidth\n  tunable {\n    min\n    max\n    __typename\n  }\n  lampType\n  focalLength\n  numericalAperture\n  magnification\n  designTubeLength\n  immersion\n  workingDistance\n  bands {\n    min\n    max\n    __typename\n  }\n  reflects\n  pixelSize\n  width\n  height\n  retardance\n  vortexCharge\n  lineSpacing\n  freeSpectralRange\n  elements\n  modes\n  __typename\n}'
        name = 'Nominal'
        type = 'Nominal'

class ElementConfigBand(BaseModel):
    """Spectral window"""
    typename: Literal['Spectrum'] = Field(alias='__typename', default='Spectrum', exclude=True)
    min: Length
    max: Length
    model_config = ConfigDict(frozen=True)

class ElementConfigGate(BaseModel):
    """When a detector counted, within each laser period"""
    typename: Literal['DetectorGate'] = Field(alias='__typename', default='DetectorGate', exclude=True)
    delay: Duration | None = Field(default=None)
    'When it opens'
    width: Duration | None = Field(default=None)
    'How long it stays open'
    model_config = ConfigDict(frozen=True)

class ElementConfigPosition(BaseModel):
    """Where the stage was, per axis, as physical lengths"""
    typename: Literal['StageState'] = Field(alias='__typename', default='StageState', exclude=True)
    x: Length | None = Field(default=None)
    y: Length | None = Field(default=None)
    z: Length | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class ElementConfigSettings(BaseModel):
    """One named device setting, exactly one value slot filled"""
    typename: Literal['Setting'] = Field(alias='__typename', default='Setting', exclude=True)
    name: str
    quantity: GenericQuantity | None = Field(default=None)
    number: float | None = Field(default=None)
    text: str | None = Field(default=None)
    flag: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class ElementConfig(MikroFetchable, BaseModel):
    """How an element was set; only the fields its kind has are ever filled"""
    typename: Literal['ElementConfig'] = Field(alias='__typename', default='ElementConfig', exclude=True)
    wavelength: Length | None = Field(default=None)
    'The wavelength emitted'
    power: Power | None = Field(default=None)
    "Output power, e.g. '20 mW'"
    intensity: float | None = Field(default=None)
    'Relative intensity, 0-1'
    repetition_rate: Frequency | None = Field(default=None, alias='repetitionRate')
    'Pulse repetition rate'
    pulse_width: Duration | None = Field(default=None, alias='pulseWidth')
    "How long each pulse is, e.g. '100 ps'"
    pulse_delay: Duration | None = Field(default=None, alias='pulseDelay')
    "When it fires, on the clock a detector's gate counts from"
    band: ElementConfigBand | None = Field(default=None)
    'What a tunable filter let through'
    transmission: float | None = Field(default=None)
    'Fraction let through, 0-1'
    mode: DetectorMode | None = Field(default=None)
    'The mode a detector worked in, of those it has'
    exposure: Duration | None = Field(default=None)
    'Exposure'
    gain: float | None = Field(default=None)
    'Gain'
    offset: float | None = Field(default=None)
    'Offset'
    voltage: ElectricPotential | None = Field(default=None)
    'Detector voltage'
    binning: int | None = Field(default=None)
    'Binning'
    gate: ElementConfigGate | None = Field(default=None)
    'When it counted, within each laser period'
    dead_time: Duration | None = Field(default=None, alias='deadTime')
    'How long it is blind after a photon'
    time_resolution: Duration | None = Field(default=None, alias='timeResolution')
    "How finely a photon's arrival was timed (FLIM)"
    zoom: float | None = Field(default=None)
    'Scan zoom'
    dwell_time: Duration | None = Field(default=None, alias='dwellTime')
    'Pixel dwell time'
    averaging: int | None = Field(default=None)
    'Averages per line or frame'
    bidirectional: bool | None = Field(default=None)
    'Scanned both ways'
    focus: Length | None = Field(default=None)
    'The focus drive, when the objective moves. When the stage does, its `position.z`'
    correction_collar: Length | None = Field(default=None, alias='correctionCollar')
    'Correction collar, as the coverslip thickness'
    iris: Length | None = Field(default=None)
    'Objective iris diameter'
    diameter: Length | None = Field(default=None)
    'Pinhole or aperture diameter'
    inner_diameter: Length | None = Field(default=None, alias='innerDiameter')
    'Up to where a ring stop blocks the light: dark field, phase contrast'
    angle: Angle | None = Field(default=None)
    "Rotation of a polarizer or waveplate, or of a modulator's stripes"
    period: Length | None = Field(default=None)
    'From one stripe of a modulator to the next, at the sample'
    phase: Angle | None = Field(default=None)
    "How far a modulator's stripes are shifted; 360 deg is one period"
    frequency: Frequency | None = Field(default=None)
    'How fast a modulator switches the beam'
    position: ElementConfigPosition | None = Field(default=None)
    'Where the stage was, as it reads'
    temperature: Temperature | None = Field(default=None)
    "Around the sample, e.g. '37 degC'"
    humidity: float | None = Field(default=None)
    'Relative humidity, 0-1'
    co2: float | None = Field(default=None)
    'CO2 fraction, 0-1'
    settings: tuple[ElementConfigSettings, ...] | None = Field(default=None)
    'Named settings of a CUSTOM element'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ElementConfig"""
        document = 'fragment ElementConfig on ElementConfig {\n  wavelength\n  power\n  intensity\n  repetitionRate\n  pulseWidth\n  pulseDelay\n  band {\n    min\n    max\n    __typename\n  }\n  transmission\n  mode\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  gate {\n    delay\n    width\n    __typename\n  }\n  deadTime\n  timeResolution\n  zoom\n  dwellTime\n  averaging\n  bidirectional\n  focus\n  correctionCollar\n  iris\n  diameter\n  innerDiameter\n  angle\n  period\n  phase\n  frequency\n  position {\n    x\n    y\n    z\n    __typename\n  }\n  temperature\n  humidity\n  co2\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}'
        name = 'ElementConfig'
        type = 'ElementConfig'

class ImagingMagnification(BaseModel):
    """One answer, and where it came from"""
    typename: Literal['DerivedNumber'] = Field(alias='__typename', default='DerivedNumber', exclude=True)
    value: float
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class ImagingPixelAtSample(BaseModel):
    """One answer, and where it came from"""
    typename: Literal['DerivedLength'] = Field(alias='__typename', default='DerivedLength', exclude=True)
    value: Length
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class ImagingNumericalAperture(BaseModel):
    """One answer, and where it came from"""
    typename: Literal['DerivedNumber'] = Field(alias='__typename', default='DerivedNumber', exclude=True)
    value: float
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class ImagingResolution(BaseModel):
    """One answer, and where it came from"""
    typename: Literal['DerivedLength'] = Field(alias='__typename', default='DerivedLength', exclude=True)
    value: Length
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class ImagingScanMagnification(BaseModel):
    """One answer, and where it came from"""
    typename: Literal['DerivedNumber'] = Field(alias='__typename', default='DerivedNumber', exclude=True)
    value: float
    'The value'
    source: DerivedSource
    'Where it came from'
    missing: tuple[str, ...]
    'What was not stated and could change it; empty when complete'
    model_config = ConfigDict(frozen=True)

class Imaging(MikroFetchable, BaseModel):
    """What one detector saw, calculated on reading. Every answer there is, the one to trust first; none when nothing says"""
    typename: Literal['Imaging'] = Field(alias='__typename', default='Imaging', exclude=True)
    detector: ID
    "The detector's element id"
    magnification: tuple[ImagingMagnification, ...]
    'From the sample to a camera, adapters and extra zoom included'
    pixel_at_sample: tuple[ImagingPixelAtSample, ...] = Field(alias='pixelAtSample')
    'One pixel, at the sample'
    numerical_aperture: tuple[ImagingNumericalAperture, ...] = Field(alias='numericalAperture')
    "The objective's, or that of the lens used as one"
    resolution: tuple[ImagingResolution, ...]
    'The Rayleigh limit at the middle of the detected band'
    scan_magnification: tuple[ImagingScanMagnification, ...] = Field(alias='scanMagnification')
    "From the intermediate image to a confocal's pinhole"
    contradicts: bool
    'Whether two answers are more than 5 % apart: something stated is wrong or missing'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Imaging"""
        document = 'fragment Imaging on Imaging {\n  detector\n  magnification {\n    value\n    source\n    missing\n    __typename\n  }\n  pixelAtSample {\n    value\n    source\n    missing\n    __typename\n  }\n  numericalAperture {\n    value\n    source\n    missing\n    __typename\n  }\n  resolution {\n    value\n    source\n    missing\n    __typename\n  }\n  scanMagnification {\n    value\n    source\n    missing\n    __typename\n  }\n  contradicts\n  __typename\n}'
        name = 'Imaging'
        type = 'Imaging'

class LineageNodesApp(BaseModel):
    """The app a lineage node was made with: the client its creation was recorded under, and that client's app"""
    typename: Literal['LineageApp'] = Field(alias='__typename', default='LineageApp', exclude=True)
    identifier: str | None = Field(default=None)
    "The app's identifier (e.g. 'openuc'). Null when the client was registered without a release"
    version: str | None = Field(default=None)
    "The app release's version"
    model_config = ConfigDict(frozen=True)

class LineageNodes(BaseModel):
    """One container or file in a lineage"""
    typename: Literal['LineageNode'] = Field(alias='__typename', default='LineageNode', exclude=True)
    key: ID
    "`<kind>:<id>`, unique within the lineage and stable across walks: what the edges' `source` and `target` name"
    kind: LineageNodeKind
    'What this node is'
    id: ID
    'Its ID, as its own query takes it'
    name: str
    "Its name; a mesh or network collection without one is named by its store's key"
    depth: int
    'Hops from the root along the walk: positive downstream (made from the root), negative upstream (the root was made from it), 0 for the root. The nearest, when several paths reach it'
    created_at: datetime | None = Field(default=None, alias='createdAt')
    'When it was created'
    task_id: ID | None = Field(default=None, alias='taskId')
    'The task it was created through, if any: a rekuest task ID. Null for a mesh or network collection, which do not record one'
    has_more_up: bool = Field(alias='hasMoreUp')
    'Whether it was made from something this answer leaves out -- past the depth bound, past the fan-out cap or past the limit. Walk again rooted here to continue'
    has_more_down: bool = Field(alias='hasMoreDown')
    'Whether something made from it is left out of this answer, for the same reasons'
    app: LineageNodesApp | None = Field(default=None)
    "The app it was made with, from its creation's provenance record -- through a task or not (an upload names the app it came from). Null where that record or its client is gone"
    creator: ID | None = Field(default=None)
    'The sub of the user it was made for, from the same record: the assigner of the task it was made through, else the user who wrote it'
    steps: tuple[int, ...]
    '(`derivedLineage`) The steps of the path it matched, counted from 1: empty for a node a path only passes through, and for every node of `lineage`'
    model_config = ConfigDict(frozen=True)

class LineageEdgesAction(BaseModel):
    """The action a lineage step's task ran, as rekuest named it in the task's provenance token"""
    typename: Literal['LineageAction'] = Field(alias='__typename', default='LineageAction', exclude=True)
    hash: str
    "The action's hash: the same function on any rekuest instance. Group by this"
    name: str | None = Field(default=None)
    "The action's name when the task was assigned"
    model_config = ConfigDict(frozen=True)

class LineageEdges(BaseModel):
    """That one node was made from another. Always parent to child, the way provenance reads"""
    typename: Literal['LineageEdge'] = Field(alias='__typename', default='LineageEdge', exclude=True)
    key: ID
    'Unique within the lineage and stable across walks'
    kind: LineageEdgeKind
    'A derivation between containers or out of a shape, an ingest from a file, an export to one, a shape made from a shape, or shapes judged on data'
    source: ID
    "The parent's node key"
    target: ID
    "The child's node key"
    task_id: ID | None = Field(default=None, alias='taskId')
    "The task that made this step, if any: a rekuest task ID. For a file link, the link's own task when it records one; otherwise, and for every derivation, the task that made the child"
    primary: bool
    "(DERIVATION) Whether this is the child's primary parent: the first edge its creator declared, the one that places it"
    action: LineageEdgesAction | None = Field(default=None)
    'The action (function) its task ran. Null without a task, or for a task recorded before rekuest named actions in its tokens'
    model_config = ConfigDict(frozen=True)

class Lineage(MikroFetchable, BaseModel):
    """The directed lineage around one container or file: `up` hops of what it was made from and `down` hops of what was made from it, files included. Unlike `lineageGraph`, which returns the whole undirected derivation component, this never turns sideways -- a node's siblings appear once its parent is walked from"""
    typename: Literal['Lineage'] = Field(alias='__typename', default='Lineage', exclude=True)
    root: ID
    "The root's node key"
    truncated: bool
    'Whether the walk stopped at `limit` before reaching its depth'
    nodes: tuple[LineageNodes, ...]
    'Every node reached, the root included, nearest-upstream first'
    edges: tuple[LineageEdges, ...]
    'Every edge between two of `nodes`'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Lineage"""
        document = 'fragment Lineage on Lineage {\n  root\n  truncated\n  nodes {\n    key\n    kind\n    id\n    name\n    depth\n    createdAt\n    taskId\n    hasMoreUp\n    hasMoreDown\n    app {\n      identifier\n      version\n      __typename\n    }\n    creator\n    steps\n    __typename\n  }\n  edges {\n    key\n    kind\n    source\n    target\n    taskId\n    primary\n    action {\n      hash\n      name\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'Lineage'
        type = 'Lineage'

class RootNode(MikroFetchable, BaseModel):
    """A piece of parentless data: nothing it was made from is recorded, so it is where a lineage starts"""
    typename: Literal['RootNode'] = Field(alias='__typename', default='RootNode', exclude=True)
    key: ID
    '`<kind>:<id>`, the same key `lineage` gives it'
    kind: LineageNodeKind
    'What it is'
    id: ID
    'Its ID, as its own query takes it'
    name: str
    "Its name; a mesh or network collection without one is named by its store's key"
    created_at: datetime | None = Field(default=None, alias='createdAt')
    'When it was created'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for RootNode"""
        document = 'fragment RootNode on RootNode {\n  key\n  kind\n  id\n  name\n  createdAt\n  __typename\n}'
        name = 'RootNode'
        type = 'RootNode'

class PhasorCalibration(MikroFetchable, BaseModel):
    """The instrument-response correction taking a raw phasor to a calibrated one, pinned to a coordinate anchor. An acquisition fact, not a display choice: two layers over one dataset cannot coherently disagree about it. Its absence means the phasor is uncalibrated, which still renders"""
    typename: Literal['PhasorCalibration'] = Field(alias='__typename', default='PhasorCalibration', exclude=True)
    id: ID
    axis: str
    harmonic: int
    phase_offset: float | None = Field(default=None, alias='phaseOffset')
    modulation_factor: float | None = Field(default=None, alias='modulationFactor')
    reference: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for PhasorCalibration"""
        document = 'fragment PhasorCalibration on PhasorCalibration {\n  id\n  axis\n  harmonic\n  phaseOffset\n  modulationFactor\n  reference\n  __typename\n}'
        name = 'PhasorCalibration'
        type = 'PhasorCalibration'

class PhasorHistogram(MikroFetchable, BaseModel):
    """The distribution of a phasor pinned to a coordinate anchor: a 2D (g, s) density plus the summed profile it was computed from. What ValueHistogram is to an intensity channel -- it lets a client pick a sane value range for a phasor overlay without reading the cube"""
    typename: Literal['PhasorHistogram'] = Field(alias='__typename', default='PhasorHistogram', exclude=True)
    id: ID
    axis: str
    harmonic: int
    bins: int
    g_min: float = Field(alias='gMin')
    g_max: float = Field(alias='gMax')
    s_min: float = Field(alias='sMin')
    s_max: float = Field(alias='sMax')
    total: int | None = Field(default=None)
    calibrated: bool
    counts: tuple[float, ...]
    'The flattened bins x bins (g, s) density, row-major with s outermost'
    profile: tuple[float, ...]
    'The summed profile along the phasor axis (a decay for a MICROTIME axis, a spectrum for a SPECTRUM one), one value per bin'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for PhasorHistogram"""
        document = 'fragment PhasorHistogram on PhasorHistogram {\n  id\n  axis\n  harmonic\n  bins\n  gMin\n  gMax\n  sMin\n  sMax\n  total\n  calibrated\n  counts\n  profile\n  __typename\n}'
        name = 'PhasorHistogram'
        type = 'PhasorHistogram'

class SetupFrames(CoordinateSystemTrait, BaseModel):
    """A named coordinate space: a node in the transformation graph. Its axes are ordered, and that order is the order of the array's dimensions"""
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class Setup(MikroFetchable, BaseModel):
    """One physical setup, by the `parts` it has or had (`setSetupParts`), and by instruments grouped in it by hand (`revisions`). A label over content: no instrument's ref changes"""
    typename: Literal['Setup'] = Field(alias='__typename', default='Setup', exclude=True)
    id: ID
    name: str
    'What the facility calls it'
    category: str | None = Field(default=None)
    "What kind of machine it is: 'vibratome', 'confocal'"
    description: str | None = Field(default=None)
    'Free text about it'
    frames: tuple[SetupFrames, ...]
    'Its own frames (its stage, its bore): they hold whatever was mounted'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Setup"""
        document = 'fragment Setup on Setup {\n  id\n  name\n  category\n  description\n  frames {\n    id\n    name\n    __typename\n  }\n  __typename\n}'
        name = 'Setup'
        type = 'Setup'

class Stock(MikroFetchable, BaseModel):
    """An estimate, not a count: what a counted entity probably has left"""
    typename: Literal['Stock'] = Field(alias='__typename', default='Stock', exclude=True)
    unit: str
    'What its kind counts in'
    amount: float | None = Field(default=None)
    'What it had at `since`: its last check, else its starting amount; null, never said'
    since: datetime
    since_check: bool = Field(alias='sinceCheck')
    "Whether `amount` is a stock check's, not its starting amount"
    used: float
    'What the uses since say they took'
    uses: int
    'Its uses since, in events'
    uncounted_uses: int = Field(alias='uncountedUses')
    'Uses that said no amount: the estimate leaves them out'
    leftover: float | None = Field(default=None)
    '`amount` less `used`; null, no amount to start from'
    probably_empty: bool = Field(alias='probablyEmpty')
    'Whether the leftover is gone: check it, it may be wrong'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Stock"""
        document = 'fragment Stock on Stock {\n  unit\n  amount\n  since\n  sinceCheck\n  used\n  uses\n  uncountedUses\n  leftover\n  probablyEmpty\n  __typename\n}'
        name = 'Stock'
        type = 'Stock'

class StockCheckEntity(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class StockCheck(MikroFetchable, BaseModel):
    """How much of a counted entity someone found there, and when: later uses draw from it"""
    typename: Literal['StockCheck'] = Field(alias='__typename', default='StockCheck', exclude=True)
    id: ID
    amount: float
    "In its kind's unit"
    at: datetime
    note: str | None = Field(default=None)
    entity: StockCheckEntity
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for StockCheck"""
        document = 'fragment StockCheck on StockCheck {\n  id\n  amount\n  at\n  note\n  entity {\n    id\n    name\n    __typename\n  }\n  __typename\n}'
        name = 'StockCheck'
        type = 'StockCheck'

class PlannedParticipantEntity(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class PlannedParticipantKind(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class PlannedParticipant(MikroFetchable, BaseModel):
    """What a plan will involve: an entity, or a count of a kind still to be made"""
    typename: Literal['PlannedParticipant'] = Field(alias='__typename', default='PlannedParticipant', exclude=True)
    id: ID
    role: str
    count: int
    entity: PlannedParticipantEntity | None = Field(default=None)
    'One that exists'
    kind: PlannedParticipantKind | None = Field(default=None)
    'Of what still to be made: 4 slices'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for PlannedParticipant"""
        document = 'fragment PlannedParticipant on PlannedParticipant {\n  id\n  role\n  count\n  entity {\n    id\n    name\n    __typename\n  }\n  kind {\n    id\n    key\n    __typename\n  }\n  __typename\n}'
        name = 'PlannedParticipant'
        type = 'PlannedParticipant'

class ScheduleTemplateStepsParticipants(BaseModel):
    """Who or what a schedule step involves"""
    typename: Literal['ScheduleStepParticipant'] = Field(alias='__typename', default='ScheduleStepParticipant', exclude=True)
    role: str
    subject: bool
    'The entity the schedule is applied to'
    kind: ID | None = Field(default=None)
    'Else a kind still to be made, `count` of it'
    count: int
    model_config = ConfigDict(frozen=True)

class ScheduleTemplateSteps(BaseModel):
    """One step of a schedule: a plan, timed after an earlier step or the anchor"""
    typename: Literal['ScheduleStep'] = Field(alias='__typename', default='ScheduleStep', exclude=True)
    key: str
    category: EventCategory
    protocol: ID | None = Field(default=None)
    name: str | None = Field(default=None)
    after: str | None = Field(default=None)
    'The step it follows; null, the anchor (the start, or the event the entity was made by)'
    offset_days: float = Field(alias='offsetDays')
    setup: ID | None = Field(default=None)
    parameters: Any
    participants: tuple[ScheduleTemplateStepsParticipants, ...]
    model_config = ConfigDict(frozen=True)

class ScheduleTemplate(MikroFetchable, BaseModel):
    """A reusable experiment timeline: `applySchedule` makes it each entity's chain of plans"""
    typename: Literal['ScheduleTemplate'] = Field(alias='__typename', default='ScheduleTemplate', exclude=True)
    id: ID
    name: str
    description: str | None = Field(default=None)
    steps: tuple[ScheduleTemplateSteps, ...]
    'Its steps, in order'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ScheduleTemplate"""
        document = 'fragment ScheduleTemplate on ScheduleTemplate {\n  id\n  name\n  description\n  steps {\n    key\n    category\n    protocol\n    name\n    after\n    offsetDays\n    setup\n    parameters\n    participants {\n      role\n      subject\n      kind\n      count\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'ScheduleTemplate'
        type = 'ScheduleTemplate'

class ReadoutPathSteps(BaseModel):
    """One step of a readout's row path: what a node further down must be (the lineage page's steps)"""
    typename: Literal['ReadoutPathStep'] = Field(alias='__typename', default='ReadoutPathStep', exclude=True)
    app: str | None = Field(default=None)
    action: str | None = Field(default=None)
    "An action's hash"
    kinds: tuple[LineageNodeKind, ...] | None = Field(default=None)
    direct: bool
    'The very next hop only'
    model_config = ConfigDict(frozen=True)

class ReadoutPath(MikroFetchable, BaseModel):
    """A readout's rows as a path: from the data measuring each member's feature, down its lineage, to the table its TABLE columns read"""
    typename: Literal['ReadoutPath'] = Field(alias='__typename', default='ReadoutPath', exclude=True)
    feature: str
    protocol: ID | None = Field(default=None)
    steps: tuple[ReadoutPathSteps, ...]
    pick: ReadoutPick
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ReadoutPath"""
        document = 'fragment ReadoutPath on ReadoutPath {\n  feature\n  protocol\n  steps {\n    app\n    action\n    kinds\n    direct\n    __typename\n  }\n  pick\n  __typename\n}'
        name = 'ReadoutPath'
        type = 'ReadoutPath'

class ReadoutCandidateEvent(BaseModel):
    """One thing that happened: a protocol done (PROCEDURE, with its participants), data acquired (MEASUREMENT, its `measured` data), or something no one did (OCCURRENCE: a birth, a death). Edited in place: `versions` and `participantChanges` keep what it was"""
    __identifier__: ClassVar[Literal['@mikro/event']] = '@mikro/event'
    typename: Literal['Event'] = Field(alias='__typename', default='Event', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class ReadoutCandidateTrail(BaseModel):
    """One node on the way down a row's path"""
    typename: Literal['ReadoutTrailNode'] = Field(alias='__typename', default='ReadoutTrailNode', exclude=True)
    kind: LineageNodeKind
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ReadoutCandidate(MikroFetchable, BaseModel):
    """A table a row's path ends at, and the way to it: the measured data first, the table last"""
    typename: Literal['ReadoutCandidate'] = Field(alias='__typename', default='ReadoutCandidate', exclude=True)
    id: ID
    "The table's id"
    name: str
    "The table's name; to a reader blind to the project, `Table n`"
    app: str | None = Field(default=None)
    'The app it was made with; none to a blind reader'
    version: str | None = Field(default=None)
    "That app's release"
    created_at: datetime = Field(alias='createdAt')
    event: ReadoutCandidateEvent | None = Field(default=None)
    'The measurement the data was taken in; none to a blind reader'
    trail: tuple[ReadoutCandidateTrail, ...]
    'The way down, the measured data first; unnamed to a blind reader'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ReadoutCandidate"""
        document = 'fragment ReadoutCandidate on ReadoutCandidate {\n  id\n  name\n  app\n  version\n  createdAt\n  event {\n    id\n    __typename\n  }\n  trail {\n    kind\n    id\n    name\n    __typename\n  }\n  __typename\n}'
        name = 'ReadoutCandidate'
        type = 'ReadoutCandidate'

class PlainAxisValueConstantValue(BaseModel):
    typename: Literal['ConstantValue'] = Field(alias='__typename', default='ConstantValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    quantity: GenericQuantity | None = Field(default=None)
    'With its unit'
    number: float | None = Field(default=None)
    'A number without a unit'
    text: str | None = Field(default=None)
    'A name'
    flag: bool | None = Field(default=None)
    'Yes or no'

class PlainAxisValueLinearValue(BaseModel):
    typename: Literal['LinearValue'] = Field(alias='__typename', default='LinearValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    axis: str
    'The axis it runs along'
    start: GenericQuantity
    'At the first position'
    stop: GenericQuantity | None = Field(default=None)
    'At the last position; null when a `step` was stated'
    step: GenericQuantity | None = Field(default=None)
    'From one position to the next; null when a `stop` was stated'

class PlainAxisValueListValue(BaseModel):
    typename: Literal['ListValue'] = Field(alias='__typename', default='ListValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    axes: tuple[str, ...]
    'The axes it lists, the last one running fastest'
    numbers: tuple[float | None, ...] | None = Field(default=None)
    'The numbers'
    unit: str | None = Field(default=None)
    'Their unit'
    texts: tuple[str | None, ...] | None = Field(default=None)
    'Or the names'
    flags: tuple[bool | None, ...] | None = Field(default=None)
    'Or the yeses and noes'

class PlainAxisValuePiecesValue(BaseModel):
    typename: Literal['PiecesValue'] = Field(alias='__typename', default='PiecesValue', exclude=True)

class PlainAxisValueLookupValue(BaseModel):
    typename: Literal['LookupValue'] = Field(alias='__typename', default='LookupValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    dataset: ID
    "The array dataset's id"
    axes: tuple[str, ...]
    "That dataset's axes"
    unit: str | None = Field(default=None)
    'The unit of its numbers'
    low: float
    'The lowest number in it'
    high: float
    'The highest number in it'

class PlainAxisValueSumValue(BaseModel):
    typename: Literal['SumValue'] = Field(alias='__typename', default='SumValue', exclude=True)
PlainAxisValue = PlainAxisValueConstantValue | PlainAxisValueLinearValue | PlainAxisValueListValue | PlainAxisValuePiecesValue | PlainAxisValueLookupValue | PlainAxisValueSumValue
'What a setting was, over the axes'

class KeptPositions(MikroFetchable, BaseModel):
    """A slice along a named axis, with optional start, stop and step"""
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    step: int | None = Field(default=None)
    'The step size of the slice, or None to use the default step'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for KeptPositions"""
        document = 'fragment KeptPositions on Slice {\n  axis\n  start\n  stop\n  step\n  __typename\n}'
        name = 'KeptPositions'
        type = 'Slice'

class RecordedMrHardwareComponentsBase(BaseModel):
    """One part of an MR scanner"""
    id: ID
    'Its id in the instrument'
    kind: MrComponentKind
    'What it is'
    label: str | None = Field(default=None)
    'A display label'
    manufacturer: str | None = Field(default=None)
    'Its maker'
    model: str | None = Field(default=None)
    "The maker's model name"
    serial_number: str | None = Field(default=None, alias='serialNumber')
    'Its serial number'
    model_config = ConfigDict(frozen=True)

class RecordedMrHardwareComponentsBaseMrCoil(RecordedMrHardwareComponentsBase, BaseModel):
    """A coil that transmits, receives or both"""
    typename: Literal['MrCoil'] = Field(alias='__typename', default='MrCoil', exclude=True)
    coil_type: MrCoilType | None = Field(default=None, alias='coilType')
    transmits: bool | None = Field(default=None)
    receives: bool | None = Field(default=None)
    channels: int | None = Field(default=None)

class RecordedMrHardwareComponentsBaseMrCustomComponent(RecordedMrHardwareComponentsBase, BaseModel):
    """A part no other kind fits. It may have done any step"""
    typename: Literal['MrCustomComponent'] = Field(alias='__typename', default='MrCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')

class RecordedMrHardwareComponentsBaseMrGradient(RecordedMrHardwareComponentsBase, BaseModel):
    """The gradient system"""
    typename: Literal['MrGradient'] = Field(alias='__typename', default='MrGradient', exclude=True)
    max_amplitude: GenericQuantity | None = Field(default=None, alias='maxAmplitude')
    max_slew_rate: GenericQuantity | None = Field(default=None, alias='maxSlewRate')

class RecordedMrHardwareComponentsBaseMrMagnet(RecordedMrHardwareComponentsBase, BaseModel):
    """The static field"""
    typename: Literal['MrMagnet'] = Field(alias='__typename', default='MrMagnet', exclude=True)
    field_strength: MagneticFluxDensity | None = Field(default=None, alias='fieldStrength')
    bore: Length | None = Field(default=None)

class RecordedMrHardwareComponentsBaseMrScanner(RecordedMrHardwareComponentsBase, BaseModel):
    """The system as its maker sells it: where the maker, model and serial number of a header belong"""
    typename: Literal['MrScanner'] = Field(alias='__typename', default='MrScanner', exclude=True)

class RecordedMrHardwareComponentsBaseCatchAll(RecordedMrHardwareComponentsBase, BaseModel):
    """Catch all class for RecordedMrHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class RecordedMrHardware(BaseModel):
    """An MR scanner in typed parts, their wiring and groups"""
    typename: Literal['MrHardware'] = Field(alias='__typename', default='MrHardware', exclude=True)
    components: tuple[Annotated[RecordedMrHardwareComponentsBaseMrCoil | RecordedMrHardwareComponentsBaseMrCustomComponent | RecordedMrHardwareComponentsBaseMrGradient | RecordedMrHardwareComponentsBaseMrMagnet | RecordedMrHardwareComponentsBaseMrScanner, Field(discriminator='typename')] | RecordedMrHardwareComponentsBaseCatchAll, ...]
    model_config = ConfigDict(frozen=True)

class RecordedMrSequencePhaseEncoding(BaseModel):
    """A dataset axis an encoding ran along, and the sense it was traversed in"""
    typename: Literal['MrEncodingAxis'] = Field(alias='__typename', default='MrEncodingAxis', exclude=True)
    axis: str
    "A dataset axis name, e.g. 'y'"
    reversed: bool
    model_config = ConfigDict(frozen=True)

class RecordedMrSequenceSliceEncoding(BaseModel):
    """A dataset axis an encoding ran along, and the sense it was traversed in"""
    typename: Literal['MrEncodingAxis'] = Field(alias='__typename', default='MrEncodingAxis', exclude=True)
    axis: str
    "A dataset axis name, e.g. 'y'"
    reversed: bool
    model_config = ConfigDict(frozen=True)

class RecordedMrSequenceSteps(BaseModel):
    """One step of the sequence: what was done to the spins. When and how strongly is a fact's"""
    typename: Literal['MrPlayedStep'] = Field(alias='__typename', default='MrPlayedStep', exclude=True)
    id: ID
    'Its id in the recording'
    kind: MrStepKind
    'What it does'
    component: str | None = Field(default=None)
    'The part of the hardware that did it, by id'
    inferred: bool
    'True when no header states it and it follows from what one does'
    preparation: MrPreparation | None = Field(default=None)
    'Which preparation. Null for any other kind'
    trajectory: MrTrajectory | None = Field(default=None)
    "A readout's path through k-space"
    partial_fourier: bool | None = Field(default=None, alias='partialFourier')
    'Whether a readout read only part of k-space. Null: not stated'
    spoiling: MrSpoiling | None = Field(default=None)
    'How a spoiler spoiled'
    model_config = ConfigDict(frozen=True)

class RecordedMrSequence(BaseModel):
    """What was played, once per repetition, and how the image was encoded"""
    typename: Literal['MrSequence'] = Field(alias='__typename', default='MrSequence', exclude=True)
    id: ID
    'Its id in the recording'
    name: str | None = Field(default=None)
    'As the scanner named it'
    families: tuple[MrScanningSequence, ...]
    'The sequence families that apply'
    acquisition: MrAcquisitionKind | None = Field(default=None)
    'Slice-by-slice or volume encoding'
    nucleus: MrNucleus | None = Field(default=None)
    'The nucleus imaged'
    steady_state: MrSteadyState | None = Field(default=None, alias='steadyState')
    'Which magnetization was held in a steady state'
    without: tuple[MrPreparation, ...]
    'The preparations stated NOT to have been used'
    phase_encoding: RecordedMrSequencePhaseEncoding | None = Field(default=None, alias='phaseEncoding')
    'The axis phase encoding ran along'
    slice_encoding: RecordedMrSequenceSliceEncoding | None = Field(default=None, alias='sliceEncoding')
    'The axis slices were stacked along'
    steps: tuple[RecordedMrSequenceSteps, ...]
    'The steps, in the order they were played'
    model_config = ConfigDict(frozen=True)

class RecordedMr(MikroFetchable, BaseModel):
    """The MR scanner, and the sequence it played"""
    typename: Literal['MrRecording'] = Field(alias='__typename', default='MrRecording', exclude=True)
    hardware: RecordedMrHardware | None = Field(default=None)
    "The scanner's parts. Null: not known"
    sequence: RecordedMrSequence | None = Field(default=None)
    'What it played. Null: not known'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for RecordedMr"""
        document = 'fragment RecordedMr on MrRecording {\n  hardware {\n    components {\n      id\n      kind\n      label\n      manufacturer\n      model\n      serialNumber\n      ... on MrMagnet {\n        fieldStrength\n        bore\n      }\n      ... on MrGradient {\n        maxAmplitude\n        maxSlewRate\n      }\n      ... on MrCoil {\n        coilType\n        transmits\n        receives\n        channels\n      }\n      ... on MrCustomComponent {\n        customKind\n      }\n      __typename\n    }\n    __typename\n  }\n  sequence {\n    id\n    name\n    families\n    acquisition\n    nucleus\n    steadyState\n    without\n    phaseEncoding {\n      axis\n      reversed\n      __typename\n    }\n    sliceEncoding {\n      axis\n      reversed\n      __typename\n    }\n    steps {\n      id\n      kind\n      component\n      inferred\n      preparation\n      trajectory\n      partialFourier\n      spoiling\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'RecordedMr'
        type = 'MrRecording'

class RecordedEmSpecimen(BaseModel):
    """What was imaged. Its dose, temperature and section thickness are a fact's"""
    typename: Literal['EmSpecimen'] = Field(alias='__typename', default='EmSpecimen', exclude=True)
    id: ID
    'Its id in the recording'
    label: str | None = Field(default=None)
    'A display label'
    sectioning: EmRemovalMethod | None = Field(default=None)
    "How a volume's sections were taken"
    model_config = ConfigDict(frozen=True)

class RecordedEmHardwareComponentsBase(BaseModel):
    """One part of an electron microscope"""
    id: ID
    'Its id in the instrument'
    kind: EmComponentKind
    'What it is'
    label: str | None = Field(default=None)
    'A display label'
    manufacturer: str | None = Field(default=None)
    'Its maker'
    model: str | None = Field(default=None)
    "The maker's model name"
    serial_number: str | None = Field(default=None, alias='serialNumber')
    'Its serial number'
    model_config = ConfigDict(frozen=True)

class RecordedEmHardwareComponentsBaseEmAperture(RecordedEmHardwareComponentsBase, BaseModel):
    """One hole. The holes of a strip are a group, of which one is engaged"""
    typename: Literal['EmAperture'] = Field(alias='__typename', default='EmAperture', exclude=True)
    role: EmLensRole | None = Field(default=None)
    diameter: Length | None = Field(default=None)

class RecordedEmHardwareComponentsBaseEmCorrector(RecordedEmHardwareComponentsBase, BaseModel):
    """What takes a lens's aberrations away"""
    typename: Literal['EmCorrector'] = Field(alias='__typename', default='EmCorrector', exclude=True)
    role: EmLensRole | None = Field(default=None)
    corrects: tuple[EmAberration, ...]

class RecordedEmHardwareComponentsBaseEmCustomComponent(RecordedEmHardwareComponentsBase, BaseModel):
    """A part no other kind fits"""
    typename: Literal['EmCustomComponent'] = Field(alias='__typename', default='EmCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')

class RecordedEmHardwareComponentsBaseEmDetector(RecordedEmHardwareComponentsBase, BaseModel):
    """A detector"""
    typename: Literal['EmDetector'] = Field(alias='__typename', default='EmDetector', exclude=True)
    detector_type: EmDetectorType | None = Field(default=None, alias='detectorType')
    pixel_size: Length | None = Field(default=None, alias='pixelSize')
    modes: tuple[DetectorMode, ...]

class RecordedEmHardwareComponentsBaseEmEnergyFilter(RecordedEmHardwareComponentsBase, BaseModel):
    """What sorts the electrons by the energy they lost"""
    typename: Literal['EmEnergyFilter'] = Field(alias='__typename', default='EmEnergyFilter', exclude=True)
    in_column: bool | None = Field(default=None, alias='inColumn')

class RecordedEmHardwareComponentsBaseEmIonColumn(RecordedEmHardwareComponentsBase, BaseModel):
    """The focused ion beam of a FIB-SEM"""
    typename: Literal['EmIonColumn'] = Field(alias='__typename', default='EmIonColumn', exclude=True)
    species: str | None = Field(default=None)

class RecordedEmHardwareComponentsBaseEmLens(RecordedEmHardwareComponentsBase, BaseModel):
    """A magnetic lens"""
    typename: Literal['EmLens'] = Field(alias='__typename', default='EmLens', exclude=True)
    role: EmLensRole | None = Field(default=None)
    spherical_aberration: Length | None = Field(default=None, alias='sphericalAberration')
    chromatic_aberration: Length | None = Field(default=None, alias='chromaticAberration')
    focal_length: Length | None = Field(default=None, alias='focalLength')

class RecordedEmHardwareComponentsBaseEmMicroscope(RecordedEmHardwareComponentsBase, BaseModel):
    """The system as its maker sells it: where the maker, model and serial number of a header belong"""
    typename: Literal['EmMicroscope'] = Field(alias='__typename', default='EmMicroscope', exclude=True)

class RecordedEmHardwareComponentsBaseEmMonochromator(RecordedEmHardwareComponentsBase, BaseModel):
    """What narrows the beam's energies"""
    typename: Literal['EmMonochromator'] = Field(alias='__typename', default='EmMonochromator', exclude=True)
    energy_spread: GenericQuantity | None = Field(default=None, alias='energySpread')

class RecordedEmHardwareComponentsBaseEmPhasePlate(RecordedEmHardwareComponentsBase, BaseModel):
    """What shifts the phase of the electrons that did not scatter"""
    typename: Literal['EmPhasePlate'] = Field(alias='__typename', default='EmPhasePlate', exclude=True)

class RecordedEmHardwareComponentsBaseEmSource(RecordedEmHardwareComponentsBase, BaseModel):
    """What frees the electrons"""
    typename: Literal['EmSource'] = Field(alias='__typename', default='EmSource', exclude=True)
    emitter: EmEmitterType | None = Field(default=None)
    material: str | None = Field(default=None)
    energy_spread: GenericQuantity | None = Field(default=None, alias='energySpread')

class RecordedEmHardwareComponentsBaseEmStage(RecordedEmHardwareComponentsBase, BaseModel):
    """What holds the specimen"""
    typename: Literal['EmStage'] = Field(alias='__typename', default='EmStage', exclude=True)
    max_tilt: Angle | None = Field(default=None, alias='maxTilt')
    cryo: bool | None = Field(default=None)

class RecordedEmHardwareComponentsBaseCatchAll(RecordedEmHardwareComponentsBase, BaseModel):
    """Catch all class for RecordedEmHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class RecordedEmHardware(BaseModel):
    """An electron microscope in typed parts, their order in the beam and groups"""
    typename: Literal['EmHardware'] = Field(alias='__typename', default='EmHardware', exclude=True)
    components: tuple[Annotated[RecordedEmHardwareComponentsBaseEmAperture | RecordedEmHardwareComponentsBaseEmCorrector | RecordedEmHardwareComponentsBaseEmCustomComponent | RecordedEmHardwareComponentsBaseEmDetector | RecordedEmHardwareComponentsBaseEmEnergyFilter | RecordedEmHardwareComponentsBaseEmIonColumn | RecordedEmHardwareComponentsBaseEmLens | RecordedEmHardwareComponentsBaseEmMicroscope | RecordedEmHardwareComponentsBaseEmMonochromator | RecordedEmHardwareComponentsBaseEmPhasePlate | RecordedEmHardwareComponentsBaseEmSource | RecordedEmHardwareComponentsBaseEmStage, Field(discriminator='typename')] | RecordedEmHardwareComponentsBaseCatchAll, ...]
    model_config = ConfigDict(frozen=True)

class RecordedEm(MikroFetchable, BaseModel):
    """The electron microscope, how its beam met the specimen, and the specimen"""
    typename: Literal['EmRecording'] = Field(alias='__typename', default='EmRecording', exclude=True)
    mode: EmMode | None = Field(default=None)
    'How the beam met the specimen'
    specimen: RecordedEmSpecimen | None = Field(default=None)
    'What was imaged'
    hardware: RecordedEmHardware
    'Its parts, in the order the beam meets them'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for RecordedEm"""
        document = 'fragment RecordedEm on EmRecording {\n  mode\n  specimen {\n    id\n    label\n    sectioning\n    __typename\n  }\n  hardware {\n    components {\n      id\n      kind\n      label\n      manufacturer\n      model\n      serialNumber\n      ... on EmSource {\n        emitter\n        material\n        energySpread\n      }\n      ... on EmLens {\n        role\n        sphericalAberration\n        chromaticAberration\n        focalLength\n      }\n      ... on EmAperture {\n        role\n        diameter\n      }\n      ... on EmCorrector {\n        role\n        corrects\n      }\n      ... on EmMonochromator {\n        energySpread\n      }\n      ... on EmEnergyFilter {\n        inColumn\n      }\n      ... on EmDetector {\n        detectorType\n        pixelSize\n        modes\n      }\n      ... on EmStage {\n        maxTilt\n        cryo\n      }\n      ... on EmIonColumn {\n        species\n      }\n      ... on EmCustomComponent {\n        customKind\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'RecordedEm'
        type = 'EmRecording'

class RecordedCtReconstruction(BaseModel):
    """How the volume was computed. Its kernel and slice thickness are a fact's"""
    typename: Literal['CtReconstruction'] = Field(alias='__typename', default='CtReconstruction', exclude=True)
    id: ID
    'Its id in the recording'
    method: CtReconstructionMethod | None = Field(default=None)
    'Which method'
    model_config = ConfigDict(frozen=True)

class RecordedCtHardwareComponentsBase(BaseModel):
    """One part of a CT scanner"""
    id: ID
    'Its id in the recording'
    kind: CtComponentKind
    'What it is'
    label: str | None = Field(default=None)
    'A display label'
    manufacturer: str | None = Field(default=None)
    'Its maker'
    model: str | None = Field(default=None)
    "The maker's model name"
    serial_number: str | None = Field(default=None, alias='serialNumber')
    'Its serial number'
    model_config = ConfigDict(frozen=True)

class RecordedCtHardwareComponentsBaseCtCustomComponent(RecordedCtHardwareComponentsBase, BaseModel):
    """A part no other kind fits"""
    typename: Literal['CtCustomComponent'] = Field(alias='__typename', default='CtCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')

class RecordedCtHardwareComponentsBaseCtDetector(RecordedCtHardwareComponentsBase, BaseModel):
    """A detector"""
    typename: Literal['CtDetector'] = Field(alias='__typename', default='CtDetector', exclude=True)
    detector_type: CtDetectorType | None = Field(default=None, alias='detectorType')
    rows: int | None = Field(default=None)
    pixel_size: Length | None = Field(default=None, alias='pixelSize')

class RecordedCtHardwareComponentsBaseCtFilter(RecordedCtHardwareComponentsBase, BaseModel):
    """What takes away the soft X-rays"""
    typename: Literal['CtFilter'] = Field(alias='__typename', default='CtFilter', exclude=True)
    material: str | None = Field(default=None)
    thickness: Length | None = Field(default=None)

class RecordedCtHardwareComponentsBaseCtGantry(RecordedCtHardwareComponentsBase, BaseModel):
    """What tube and detector turn on; on a micro-CT, what turns the subject"""
    typename: Literal['CtGantry'] = Field(alias='__typename', default='CtGantry', exclude=True)
    bore: Length | None = Field(default=None)

class RecordedCtHardwareComponentsBaseCtScanner(RecordedCtHardwareComponentsBase, BaseModel):
    """The system as its maker sells it: where the maker, model and serial number of a header belong"""
    typename: Literal['CtScanner'] = Field(alias='__typename', default='CtScanner', exclude=True)

class RecordedCtHardwareComponentsBaseCtTable(RecordedCtHardwareComponentsBase, BaseModel):
    """What moves the subject through"""
    typename: Literal['CtTable'] = Field(alias='__typename', default='CtTable', exclude=True)

class RecordedCtHardwareComponentsBaseCtTube(RecordedCtHardwareComponentsBase, BaseModel):
    """What makes the X-rays"""
    typename: Literal['CtTube'] = Field(alias='__typename', default='CtTube', exclude=True)
    anode: str | None = Field(default=None)

class RecordedCtHardwareComponentsBaseCatchAll(RecordedCtHardwareComponentsBase, BaseModel):
    """Catch all class for RecordedCtHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class RecordedCtHardware(BaseModel):
    """A CT scanner in typed parts and their wiring"""
    typename: Literal['CtHardware'] = Field(alias='__typename', default='CtHardware', exclude=True)
    components: tuple[Annotated[RecordedCtHardwareComponentsBaseCtCustomComponent | RecordedCtHardwareComponentsBaseCtDetector | RecordedCtHardwareComponentsBaseCtFilter | RecordedCtHardwareComponentsBaseCtGantry | RecordedCtHardwareComponentsBaseCtScanner | RecordedCtHardwareComponentsBaseCtTable | RecordedCtHardwareComponentsBaseCtTube, Field(discriminator='typename')] | RecordedCtHardwareComponentsBaseCatchAll, ...]
    model_config = ConfigDict(frozen=True)

class RecordedCt(MikroFetchable, BaseModel):
    """The CT scanner, how it moved, and the reconstruction"""
    typename: Literal['CtRecording'] = Field(alias='__typename', default='CtRecording', exclude=True)
    acquisition: CtAcquisitionKind | None = Field(default=None)
    'How the gantry and table moved'
    contrast_agent: str | None = Field(default=None, alias='contrastAgent')
    'What the subject was given'
    reconstruction: RecordedCtReconstruction | None = Field(default=None)
    'How the volume was computed. Null: it still is projections, or nobody said'
    hardware: RecordedCtHardware
    "The scanner's parts"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for RecordedCt"""
        document = 'fragment RecordedCt on CtRecording {\n  acquisition\n  contrastAgent\n  reconstruction {\n    id\n    method\n    __typename\n  }\n  hardware {\n    components {\n      id\n      kind\n      label\n      manufacturer\n      model\n      serialNumber\n      ... on CtTube {\n        anode\n      }\n      ... on CtFilter {\n        material\n        thickness\n      }\n      ... on CtGantry {\n        bore\n      }\n      ... on CtDetector {\n        detectorType\n        rows\n        pixelSize\n      }\n      ... on CtCustomComponent {\n        customKind\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'RecordedCt'
        type = 'CtRecording'

class RecordedRigHardwareComponentsBase(BaseModel):
    """One part of an electrophysiology rig"""
    id: ID
    'Its id in the recording'
    kind: RigComponentKind
    'What it is'
    label: str | None = Field(default=None)
    'A display label'
    manufacturer: str | None = Field(default=None)
    'Its maker'
    model: str | None = Field(default=None)
    "The maker's model name"
    serial_number: str | None = Field(default=None, alias='serialNumber')
    'Its serial number'
    model_config = ConfigDict(frozen=True)

class RecordedRigHardwareComponentsBaseRigAmplifier(RecordedRigHardwareComponentsBase, BaseModel):
    """An amplifier"""
    typename: Literal['RigAmplifier'] = Field(alias='__typename', default='RigAmplifier', exclude=True)

class RecordedRigHardwareComponentsBaseRigBath(RecordedRigHardwareComponentsBase, BaseModel):
    """What the cells lie in"""
    typename: Literal['RigBath'] = Field(alias='__typename', default='RigBath', exclude=True)

class RecordedRigHardwareComponentsBaseRigCustomComponent(RecordedRigHardwareComponentsBase, BaseModel):
    """A part no other kind fits"""
    typename: Literal['RigCustomComponent'] = Field(alias='__typename', default='RigCustomComponent', exclude=True)
    custom_kind: str = Field(alias='customKind')

class RecordedRigHardwareComponentsBaseRigDigitizer(RecordedRigHardwareComponentsBase, BaseModel):
    """What turns the signal into numbers"""
    typename: Literal['RigDigitizer'] = Field(alias='__typename', default='RigDigitizer', exclude=True)
    bits: int | None = Field(default=None)

class RecordedRigHardwareComponentsBaseRigElectrode(RecordedRigHardwareComponentsBase, BaseModel):
    """What touches the cell, or lies beside it"""
    typename: Literal['RigElectrode'] = Field(alias='__typename', default='RigElectrode', exclude=True)
    electrode_type: RigElectrodeType | None = Field(default=None, alias='electrodeType')
    resistance: ElectricalResistance | None = Field(default=None)
    contacts: int | None = Field(default=None)
    filling: str | None = Field(default=None)

class RecordedRigHardwareComponentsBaseRigHeadstage(RecordedRigHardwareComponentsBase, BaseModel):
    """The first amplification, right at the electrode"""
    typename: Literal['RigHeadstage'] = Field(alias='__typename', default='RigHeadstage', exclude=True)

class RecordedRigHardwareComponentsBaseRigStimulator(RecordedRigHardwareComponentsBase, BaseModel):
    """What sends current through an electrode that does not record"""
    typename: Literal['RigStimulator'] = Field(alias='__typename', default='RigStimulator', exclude=True)

class RecordedRigHardwareComponentsBaseCatchAll(RecordedRigHardwareComponentsBase, BaseModel):
    """Catch all class for RecordedRigHardwareComponentsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class RecordedRigHardwareConnections(BaseModel):
    """A wire between two components"""
    typename: Literal['DeviceConnection'] = Field(alias='__typename', default='DeviceConnection', exclude=True)
    source: ID
    target: ID
    model_config = ConfigDict(frozen=True)

class RecordedRigHardware(BaseModel):
    """An electrophysiology rig in typed parts and their wiring"""
    typename: Literal['RigHardware'] = Field(alias='__typename', default='RigHardware', exclude=True)
    components: tuple[Annotated[RecordedRigHardwareComponentsBaseRigAmplifier | RecordedRigHardwareComponentsBaseRigBath | RecordedRigHardwareComponentsBaseRigCustomComponent | RecordedRigHardwareComponentsBaseRigDigitizer | RecordedRigHardwareComponentsBaseRigElectrode | RecordedRigHardwareComponentsBaseRigHeadstage | RecordedRigHardwareComponentsBaseRigStimulator, Field(discriminator='typename')] | RecordedRigHardwareComponentsBaseCatchAll, ...]
    connections: tuple[RecordedRigHardwareConnections, ...]
    model_config = ConfigDict(frozen=True)

class RecordedRig(MikroFetchable, BaseModel):
    """The electrophysiology rig"""
    typename: Literal['RigRecording'] = Field(alias='__typename', default='RigRecording', exclude=True)
    hardware: RecordedRigHardware
    "The rig's parts"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for RecordedRig"""
        document = 'fragment RecordedRig on RigRecording {\n  hardware {\n    components {\n      id\n      kind\n      label\n      manufacturer\n      model\n      serialNumber\n      ... on RigElectrode {\n        electrodeType\n        resistance\n        contacts\n        filling\n      }\n      ... on RigDigitizer {\n        bits\n      }\n      ... on RigCustomComponent {\n        customKind\n      }\n      __typename\n    }\n    connections {\n      source\n      target\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'RecordedRig'
        type = 'RigRecording'

class SettingAtLookup(BaseModel):
    """A position in an array dataset"""
    typename: Literal['LookupPosition'] = Field(alias='__typename', default='LookupPosition', exclude=True)
    dataset: ID
    "The array dataset's id"
    axes: tuple[str, ...]
    'Its axes'
    indices: tuple[int, ...]
    'The position along each of them'
    model_config = ConfigDict(frozen=True)

class SettingAt(MikroFetchable, BaseModel):
    """What something was at one position. One of its values is filled, unless it `needs` another axis, is held in a `lookup`, or nobody knows"""
    typename: Literal['SettingAt'] = Field(alias='__typename', default='SettingAt', exclude=True)
    name: str
    'The setting, e.g. `power`'
    quantity: GenericQuantity | None = Field(default=None)
    'With its unit'
    number: float | None = Field(default=None)
    'A number without a unit'
    text: str | None = Field(default=None)
    'A name'
    flag: bool | None = Field(default=None)
    'Yes or no'
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    "How it is known. Null when nobody said, or a SUM's parts are known in different ways"
    needs: tuple[str, ...]
    'The axes the position left out and it changes along'
    lookup: SettingAtLookup | None = Field(default=None)
    'Where to read it, when an array dataset holds it'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for SettingAt"""
        document = 'fragment SettingAt on SettingAt {\n  name\n  quantity\n  number\n  text\n  flag\n  knownBy\n  needs\n  lookup {\n    dataset\n    axes\n    indices\n    __typename\n  }\n  __typename\n}'
        name = 'SettingAt'
        type = 'SettingAt'

class ScalarDatasetSupersedes(BaseModel):
    """One value about one thing: a quantity (magnitude + unit) or a code, in a space of its own with no axes. `derivedFrom` names what it was computed from. Immutable: a correction supersedes it"""
    __identifier__: ClassVar[Literal['@mikro/scalardataset']] = '@mikro/scalardataset'
    typename: Literal['ScalarDataset'] = Field(alias='__typename', default='ScalarDataset', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class ScalarDataset(MikroFetchable, BaseModel):
    """One value about one thing: a quantity (magnitude + unit) or a code, in a space of its own with no axes. `derivedFrom` names what it was computed from. Immutable: a correction supersedes it"""
    __identifier__: ClassVar[Literal['@mikro/scalardataset']] = '@mikro/scalardataset'
    typename: Literal['ScalarDataset'] = Field(alias='__typename', default='ScalarDataset', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    key: str
    'What was measured, namespaced by who measured it: `ais_suite/ais_length`, or `org/cluster_count` for what people enter'
    magnitude: float | None = Field(default=None)
    '(quantity) The number, in `unit`'
    unit: str | None = Field(default=None)
    '(quantity) The unit of `magnitude`, as pint reads it'
    code: str | None = Field(default=None)
    '(code) An opaque category a process emitted'
    origin: Origin
    'JUDGED when a person said it (`judgedFrom`), COMPUTED otherwise'
    supersedes: ScalarDatasetSupersedes | None = Field(default=None)
    'The scalar this one corrects'
    created_at: datetime = Field(alias='createdAt')
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ScalarDataset"""
        document = 'fragment ScalarDataset on ScalarDataset {\n  descriptors\n  id\n  name\n  key\n  magnitude\n  unit\n  code\n  origin\n  supersedes {\n    id\n    __typename\n  }\n  createdAt\n  __typename\n}'
        name = 'ScalarDataset'
        type = 'ScalarDataset'

class SparseAxisReferenceReferences(HasParquestStoreTrait, TableDatasetLensTrait, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class SparseAxisReference(MikroFetchable, BaseModel):
    """An axis whose positions are rows of a table. The sparse counterpart of `Column.references` -- the same statement said of an axis, because a matrix has no columns to hang it on -- and what lets a FIELD edge land beside it: a mask supplies one id, so the other axis has to be accounted for by its own identification"""
    typename: Literal['SparseAxisReference'] = Field(alias='__typename', default='SparseAxisReference', exclude=True)
    id: ID
    axis: str
    'The name of the identified axis'
    references: SparseAxisReferenceReferences
    "The table whose rows this axis' positions are. Keyed by its single INDEX coordinate column, which is where a position is looked up"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for SparseAxisReference"""
        document = 'fragment SparseAxisReference on SparseAxisReference {\n  id\n  axis\n  references {\n    id\n    name\n    __typename\n  }\n  __typename\n}'
        name = 'SparseAxisReference'
        type = 'SparseAxisReference'

class ZarrStore(HasZarrStoreAccessor, MikroFetchable, BaseModel):
    """No documentation"""
    __identifier__: ClassVar[Literal['@mikro/zarrstore']] = '@mikro/zarrstore'
    typename: Literal['ZarrStore'] = Field(alias='__typename', default='ZarrStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ZarrStore"""
        document = 'fragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}'
        name = 'ZarrStore'
        type = 'ZarrStore'

class ParquetStore(HasParquetStoreAccesor, MikroFetchable, BaseModel):
    """No documentation"""
    __identifier__: ClassVar[Literal['@mikro/parquetstore']] = '@mikro/parquetstore'
    typename: Literal['ParquetStore'] = Field(alias='__typename', default='ParquetStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ParquetStore"""
        document = 'fragment ParquetStore on ParquetStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}'
        name = 'ParquetStore'
        type = 'ParquetStore'

class BigFileStore(HasDownloadAccessor, MikroFetchable, BaseModel):
    """A BigFileStore represents a large object stored behind the S3 datalayer."""
    __identifier__: ClassVar[Literal['@mikro/bigfilestore']] = '@mikro/bigfilestore'
    typename: Literal['BigFileStore'] = Field(alias='__typename', default='BigFileStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for BigFileStore"""
        document = 'fragment BigFileStore on BigFileStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}'
        name = 'BigFileStore'
        type = 'BigFileStore'

class MediaStore(HasMediaDownloadAccessor, MikroFetchable, BaseModel):
    """No documentation"""
    __identifier__: ClassVar[Literal['@mikro/mediastore']] = '@mikro/mediastore'
    typename: Literal['MediaStore'] = Field(alias='__typename', default='MediaStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for MediaStore"""
        document = 'fragment MediaStore on MediaStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}'
        name = 'MediaStore'
        type = 'MediaStore'

class FabriksStore(MikroFetchable, BaseModel):
    """A fabriks collection stored as a prefix of Parquet files behind the S3 datalayer. Its grid and encoding are read from its own manifest, never declared by a caller."""
    __identifier__: ClassVar[Literal['@mikro/fabriksstore']] = '@mikro/fabriksstore'
    typename: Literal['FabriksStore'] = Field(alias='__typename', default='FabriksStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    spec_version: str | None = Field(default=None, alias='specVersion')
    grid: Any | None = Field(default=None)
    encoding: Any | None = Field(default=None)
    axes: tuple[str, ...] | None = Field(default=None)
    counts: Any | None = Field(default=None)
    files: Any | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for FabriksStore"""
        document = 'fragment FabriksStore on FabriksStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  __typename\n}'
        name = 'FabriksStore'
        type = 'FabriksStore'

class KonnektionStore(MikroFetchable, BaseModel):
    """A konnektion collection stored as a prefix of Parquet files behind the S3 datalayer. Its grid and encoding are read from its own manifest, never declared by a caller."""
    __identifier__: ClassVar[Literal['@mikro/konnektionstore']] = '@mikro/konnektionstore'
    typename: Literal['KonnektionStore'] = Field(alias='__typename', default='KonnektionStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    spec_version: str | None = Field(default=None, alias='specVersion')
    grid: Any | None = Field(default=None)
    encoding: Any | None = Field(default=None)
    axes: tuple[str, ...] | None = Field(default=None)
    counts: Any | None = Field(default=None)
    files: Any | None = Field(default=None)
    attributes: Any | None = Field(default=None)
    "The per-node value columns the manifest declares, each {name, encoding, semantics} -- the vocabulary a network layer's GRAPH picker entries are validated against, `radius` joining off `encoding.radii`. Null on a store filled before attributes existed, which reads the same as declaring none"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for KonnektionStore"""
        document = 'fragment KonnektionStore on KonnektionStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  attributes\n  __typename\n}'
        name = 'KonnektionStore'
        type = 'KonnektionStore'

class SparseStoreLayouts(BaseModel):
    """One stored layout of a sparse matrix: an anndata-spelled group under `layouts/<encoding>`, holding `data`, `indices` and `indptr`. Read it with two requests -- `indptr[i:i+2]` at the position, then the range those two offsets name in `indices` and `data`."""
    typename: Literal['SparseLayout'] = Field(alias='__typename', default='SparseLayout', exclude=True)
    path: str
    "Where this layout sits inside the store's prefix, e.g. `layouts/csr_matrix`. A reader opens the group at this path, not the store root"
    encoding: str
    'The anndata encoding this layout declares: `csr_matrix` or `csc_matrix`. It names which axis `indptr` indexes, which is the whole of what the two layouts differ in'
    encoding_version: str | None = Field(default=None, alias='encodingVersion')
    'The version of that encoding, as the layout declares it'
    indexed_axis: int = Field(alias='indexedAxis')
    "Which axis of the store's `shape` this layout makes contiguous. Ask along an axis no layout compresses and there is no range to read at all, only a scan of everything"
    index_order: tuple[int, ...] = Field(alias='indexOrder')
    'The axes this layout did not compress, in the order `indices` was raveled over them. At rank two it has one member and says nothing; above it, unravel a returned position through this -- it is the one fact in the format that cannot be recovered from the bytes, so a wrong reading does not fail, it reads a different cell'
    nnz: int
    'How many nonzeros this layout holds. Read from the length of `data`, never declared'
    dtype: str
    'The dtype of the stored values'
    chunks: Any | None = Field(default=None)
    'The chunk length of each of `data`, `indices` and `indptr`. What decides the read cost: a chunk is the granularity at which bytes can be fetched, so a slice costs whole chunks -- measured on a 16 um matrix, one slice costs 0.95 ms at 32 768-element chunks and 23.55 ms at 4 Mi ones. Sized for one object-store request, where the cost is round trips rather than bytes and a chunk is also the unit the next lookup along an adjacent slice reuses'
    range_readable: bool = Field(alias='rangeReadable')
    'Whether a slice can be fetched as an exact byte range instead of as whole chunks -- true when every array is one uncompressed chunk, so `indptr` names byte offsets into the raw buffer. False is the ordinary case and not a defect: the default trades bytes for cache reuse, which is the better trade when the cost is requests'
    model_config = ConfigDict(frozen=True)

class SparseStore(MikroFetchable, BaseModel):
    """A sparse matrix stored as an anndata-spelled zarr group behind the S3 datalayer: `data`, `indices` and `indptr`, with the encoding, shape and chunking read from the group itself rather than declared. Its `encoding` says which axis `indptr` indexes, and so which question it answers in one contiguous read -- ask the other and there is no range to read at all."""
    __identifier__: ClassVar[Literal['@mikro/sparsestore']] = '@mikro/sparsestore'
    typename: Literal['SparseStore'] = Field(alias='__typename', default='SparseStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    spec: str | None = Field(default=None)
    'The version of the `sporadik` block this store was accepted under. A spec selects how every byte in the prefix is read, so an unknown one is refused rather than guessed at'
    shape: tuple[int, ...] | None = Field(default=None)
    'The shape of the matrix, as the root block declares it and every layout agrees. Two axes'
    layouts: tuple[SparseStoreLayouts, ...]
    "The stored layouts, one per `layouts/<encoding>` child. Which axis a layout's `indptr` indexes decides which question it answers in one contiguous read, so a store holding one layout offers one capability and a store holding both offers both. Empty while the store is unpopulated, which is the only state in which what it holds is unknown"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for SparseStore"""
        document = 'fragment SparseStore on SparseStore {\n  id\n  key\n  bucket\n  path\n  spec\n  shape\n  layouts {\n    path\n    encoding\n    encodingVersion\n    indexedAxis\n    indexOrder\n    nnz\n    dtype\n    chunks\n    rangeReadable\n    __typename\n  }\n  __typename\n}'
        name = 'SparseStore'
        type = 'SparseStore'

class TransformationPartFieldField(CoordinateSystemTrait, BaseModel):
    """A named coordinate space: a node in the transformation graph. Its axes are ordered, and that order is the order of the array's dimensions"""
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class TransformationPartField(BaseModel):
    """The array a FIELD part reads, as its writer declared it. `values` says what the numbers are -- SCALAR (one value: a time, an id), COORDINATE (positions) or DISPLACEMENT (offsets) -- `spatial` whether it gives a SPACE axis (it bends straight lines, so drawing it needs the field evaluated), and `dereference` whether its values are ids keying the rows of a table rather than positions"""
    typename: Literal['FieldPart'] = Field(alias='__typename', default='FieldPart', exclude=True)
    unit: str | None = Field(default=None)
    "The unit of the values, when stated; they are converted into the output axes' unit when read"
    min: float | None = Field(default=None)
    'The smallest value, as declared by the writer'
    max: float | None = Field(default=None)
    'The largest value, as declared by the writer'
    values: str
    'What the numbers are: SCALAR, COORDINATE or DISPLACEMENT'
    spatial: bool
    'Whether it gives a SPACE axis: no matrix states such a map'
    dereference: bool
    'Whether its values are ids keying the rows of a table, so it places nothing'
    field: TransformationPartFieldField
    "The coordinate system of the array whose values are the map. Equal to the edge's `input` when the array's own pixels are the map, as for a label mask"
    model_config = ConfigDict(frozen=True)

class TransformationPart(MikroFetchable, BaseModel):
    """One part of a BY_DIMENSION: its own input axes onto its own output axes, by one kind. Each kind fills only its own field: `scale`, `translation`, `affine`, or `field` for a FIELD"""
    typename: Literal['TransformationPart'] = Field(alias='__typename', default='TransformationPart', exclude=True)
    kind: PartKind
    'How this part maps its axes'
    input_axes: tuple[str, ...] = Field(alias='inputAxes')
    "The input axes this part maps; for a FIELD, the axes its array is read along, in the array's own order"
    output_axes: tuple[str, ...] = Field(alias='outputAxes')
    'The output axes they map onto; for a FIELD, the axes its values give, in value-axis order'
    scale: tuple[float, ...]
    '(SCALE) One factor per input axis of the part; empty on any other kind'
    translation: tuple[float, ...]
    '(TRANSLATION) One offset per input axis of the part; empty on any other kind'
    affine: tuple[tuple[float, ...], ...]
    '(AFFINE, ROTATION) One row per output axis, one column per input axis plus the offset; empty on any other kind'
    field: TransformationPartField | None = Field(default=None)
    '(FIELD) The array whose values are the map; null on any other kind'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for TransformationPart"""
        document = 'fragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'TransformationPart'
        type = 'TransformationPart'

class LineageExport(MikroFetchable, BaseModel):
    """One signed export of lineage. Each names the export before it, so the organization's exports form a chain"""
    typename: Literal['LineageExport'] = Field(alias='__typename', default='LineageExport', exclude=True)
    id: ID
    sequence: int
    "Its place in the organization's exports, from 1"
    digest: str
    "The signed manifest's digest"
    previous: str | None = Field(default=None)
    'The digest of the export before it'
    roots: tuple[ID, ...]
    'The node keys it was asked for'
    node_count: int = Field(alias='nodeCount')
    'How many nodes it lists, stubs included'
    keyid: str
    'The instance key that signed it, by RFC 7638 thumbprint'
    envelope: Any
    'The DSSE envelope: the manifest as signed, and the signature'
    keys: Any
    "This instance's public key as a JWKS. A check against these proves the bundle is intact, not who made it: for that, compare `keyid` with the hub's published keys"
    created_at: datetime = Field(alias='createdAt')
    'When it was signed'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for LineageExport"""
        document = 'fragment LineageExport on LineageExport {\n  id\n  sequence\n  digest\n  previous\n  roots\n  nodeCount\n  keyid\n  envelope\n  keys\n  createdAt\n  __typename\n}'
        name = 'LineageExport'
        type = 'LineageExport'

class LineageManifestNodes(BaseModel):
    """One node of a lineage manifest: what would be vouched for, and its digest"""
    typename: Literal['LineageManifestNode'] = Field(alias='__typename', default='LineageManifestNode', exclude=True)
    key: ID
    'Its node key, `<kind>:<id>`'
    kind: LineageNodeKind
    'What it is'
    name: str
    'Its name: signed with an export, never part of the digest'
    depth: int
    'Hops from the nearest root: negative above it'
    digest: str | None = Field(default=None)
    'Its digest, over its statement. Null while a digest it rests on is owed, or its kind has no statement yet'
    statement: Any | None = Field(default=None)
    'What is hashed: its kind, fields, byte digests, parents by digest and task'
    parents: tuple[ID, ...]
    'The node keys it was made from'
    problems: tuple[str, ...]
    'Why it cannot be exported as it stands. Empty when it can'
    model_config = ConfigDict(frozen=True)

class LineageManifest(MikroFetchable, BaseModel):
    """Every node an export of some roots would list, parents first. Nothing is signed or stored"""
    typename: Literal['LineageManifest'] = Field(alias='__typename', default='LineageManifest', exclude=True)
    roots: tuple[ID, ...]
    'The node keys asked for'
    exportable: bool
    'Whether every node has a digest and no problem'
    nodes: tuple[LineageManifestNodes, ...]
    'The roots, everything above them and what was asked for below'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for LineageManifest"""
        document = 'fragment LineageManifest on LineageManifest {\n  roots\n  exportable\n  nodes {\n    key\n    kind\n    name\n    depth\n    digest\n    statement\n    parents\n    problems\n    __typename\n  }\n  __typename\n}'
        name = 'LineageManifest'
        type = 'LineageManifest'

class TrustedHub(MikroFetchable, BaseModel):
    """A hub whose instances this organization believes, with the keys an admin pinned for it"""
    typename: Literal['TrustedHub'] = Field(alias='__typename', default='TrustedHub', exclude=True)
    id: ID
    hub: str
    "The hub's id, as its exports name it"
    name: str
    'What the organization calls it'
    keys: Any
    'Its keys, as a JWKS'
    created_at: datetime = Field(alias='createdAt')
    'When it was pinned'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for TrustedHub"""
        document = 'fragment TrustedHub on TrustedHub {\n  id\n  hub\n  name\n  keys\n  createdAt\n  __typename\n}'
        name = 'TrustedHub'
        type = 'TrustedHub'

class ImportReportBundle(BaseModel):
    """One signed bundle taken in: the envelope as it came, and whose key signed it"""
    typename: Literal['LineageImport'] = Field(alias='__typename', default='LineageImport', exclude=True)
    id: ID
    digest: str
    "The signed manifest's digest"
    keyid: str
    'The signing key, by thumbprint'
    created_at: datetime = Field(alias='createdAt')
    'When it was taken in'
    model_config = ConfigDict(frozen=True)

class ImportReportEntries(BaseModel):
    """One node of a bundle, after an import"""
    typename: Literal['ImportedEntry'] = Field(alias='__typename', default='ImportedEntry', exclude=True)
    digest: str
    'Its digest, as signed'
    outcome: ImportOutcome
    'CREATED: made here from the bytes supplied. HELD: a local node already had its bytes. STUB: named, not disclosed. SKIPPED: not made, `reason` says why'
    node: ID | None = Field(default=None)
    '(CREATED, HELD) The local node key'
    name: str | None = Field(default=None)
    'The name its exporter gave it'
    reason: str | None = Field(default=None)
    '(SKIPPED) Why it was not made'
    model_config = ConfigDict(frozen=True)

class ImportReport(MikroFetchable, BaseModel):
    """What an import made of a bundle, node by node"""
    typename: Literal['ImportReport'] = Field(alias='__typename', default='ImportReport', exclude=True)
    bundle: ImportReportBundle
    'The bundle, as recorded'
    entries: tuple[ImportReportEntries, ...]
    "Every node it lists, in the bundle's order"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ImportReport"""
        document = 'fragment ImportReport on ImportReport {\n  bundle {\n    id\n    digest\n    keyid\n    createdAt\n    __typename\n  }\n  entries {\n    digest\n    outcome\n    node\n    name\n    reason\n    __typename\n  }\n  __typename\n}'
        name = 'ImportReport'
        type = 'ImportReport'

class ColumnOptionJoinStepTable(HasParquestStoreTrait, TableDatasetLensTrait, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ColumnOptionJoinStepColumn(BaseModel):
    """One declared column of a table dataset: its name, dtype and role. A COORDINATE column is also an axis of the table's space"""
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    name: str
    model_config = ConfigDict(frozen=True)

class ColumnOptionJoinStep(MikroFetchable, BaseModel):
    """One hop of a join path: the column whose values identify rows of the next table"""
    typename: Literal['ColumnOptionJoinStep'] = Field(alias='__typename', default='ColumnOptionJoinStep', exclude=True)
    table: ColumnOptionJoinStepTable
    'The table this hop stands in'
    column: ColumnOptionJoinStepColumn
    'The column of it whose `references` identifies rows of the next table'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ColumnOptionJoinStep"""
        document = 'fragment ColumnOptionJoinStep on ColumnOptionJoinStep {\n  table {\n    id\n    name\n    __typename\n  }\n  column {\n    name\n    __typename\n  }\n  __typename\n}'
        name = 'ColumnOptionJoinStep'
        type = 'ColumnOptionJoinStep'

class RigState(MikroFetchable, BaseModel):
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
        """Meta class for RigState"""
        document = 'fragment DeviceState on DeviceState {\n  label\n  kind\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment RigState on RigStateGraph {\n  mode\n  holdingPotential\n  holdingCurrent\n  seriesResistance\n  membraneCapacitance\n  temperature\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}'
        name = 'RigState'
        type = 'RigStateGraph'

class CtState(MikroFetchable, BaseModel):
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
        """Meta class for CtState"""
        document = 'fragment DeviceState on DeviceState {\n  label\n  kind\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment CtState on CtStateGraph {\n  tubeVoltage\n  tubeCurrent\n  exposureTime\n  exposure\n  acquisition\n  pitch\n  gantryTilt\n  sliceThickness\n  convolutionKernel\n  focalSpot\n  sourceToDetector\n  sourceToIsocenter\n  projections\n  doseIndex\n  contrastAgent\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}'
        name = 'CtState'
        type = 'CtStateGraph'

class EmStateStage(BaseModel):
    """Where the stage held the specimen"""
    typename: Literal['EmStagePose'] = Field(alias='__typename', default='EmStagePose', exclude=True)
    x: Length | None = Field(default=None)
    y: Length | None = Field(default=None)
    z: Length | None = Field(default=None)
    tilt: Angle | None = Field(default=None)
    second_tilt: Angle | None = Field(default=None, alias='secondTilt')
    rotation: Angle | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class EmStateDetection(BaseModel):
    """What was detected, by which detector, between which angles"""
    typename: Literal['EmDetection'] = Field(alias='__typename', default='EmDetection', exclude=True)
    signal: EmSignal | None = Field(default=None)
    component: str | None = Field(default=None)
    inner_angle: Angle | None = Field(default=None, alias='innerAngle')
    outer_angle: Angle | None = Field(default=None, alias='outerAngle')
    counting: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class EmStateEnergyWindow(BaseModel):
    """The energy loss an energy filter let through"""
    typename: Literal['EmEnergyWindow'] = Field(alias='__typename', default='EmEnergyWindow', exclude=True)
    component: str | None = Field(default=None)
    loss: GenericQuantity | None = Field(default=None)
    width: GenericQuantity | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class EmStateRemoval(BaseModel):
    """What was taken off between one section of a volume and the next"""
    typename: Literal['EmRemoval'] = Field(alias='__typename', default='EmRemoval', exclude=True)
    method: EmRemovalMethod
    thickness: Length | None = Field(default=None)
    component: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class EmState(MikroFetchable, BaseModel):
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
        """Meta class for EmState"""
        document = 'fragment DeviceState on DeviceState {\n  label\n  kind\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment EmState on EmStateGraph {\n  mode\n  accelerationVoltage\n  stageBias\n  beamCurrent\n  convergenceAngle\n  defocus\n  magnification\n  cameraLength\n  workingDistance\n  dose\n  doseRate\n  dwellTime\n  exposureTime\n  frames\n  chamberPressure\n  temperature\n  stage {\n    x\n    y\n    z\n    tilt\n    secondTilt\n    rotation\n    __typename\n  }\n  detection {\n    signal\n    component\n    innerAngle\n    outerAngle\n    counting\n    __typename\n  }\n  energyWindow {\n    component\n    loss\n    width\n    __typename\n  }\n  removal {\n    method\n    thickness\n    component\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}'
        name = 'EmState'
        type = 'EmStateGraph'

class MicroscopeStateBeams(BaseModel):
    """The light on one edge of the instrument"""
    typename: Literal['EdgeBeam'] = Field(alias='__typename', default='EdgeBeam', exclude=True)
    edge: ID
    wavelength: Length | None = Field(default=None)
    power: Power | None = Field(default=None)
    polarization: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class MicroscopeStateStage(BaseModel):
    """Where the stage was, per axis, as physical lengths"""
    typename: Literal['StageState'] = Field(alias='__typename', default='StageState', exclude=True)
    x: Length | None = Field(default=None)
    y: Length | None = Field(default=None)
    z: Length | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class MicroscopeStateScan(BaseModel):
    """How a point scanner swept"""
    typename: Literal['ScanState'] = Field(alias='__typename', default='ScanState', exclude=True)
    dwell_time: Duration | None = Field(default=None, alias='dwellTime')
    zoom: float | None = Field(default=None)
    averaging: int | None = Field(default=None)
    bidirectional: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class MicroscopeStateChannelDetection(BaseModel):
    """Spectral window"""
    typename: Literal['Spectrum'] = Field(alias='__typename', default='Spectrum', exclude=True)
    min: Length
    max: Length
    model_config = ConfigDict(frozen=True)

class MicroscopeStateChannel(BaseModel):
    """What one channel excited and detected"""
    typename: Literal['ChannelSpectrum'] = Field(alias='__typename', default='ChannelSpectrum', exclude=True)
    excitation: Length | None = Field(default=None)
    emission: Length | None = Field(default=None)
    detection: MicroscopeStateChannelDetection | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class MicroscopeState(MikroFetchable, BaseModel):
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
        """Meta class for MicroscopeState"""
        document = 'fragment DeviceState on DeviceState {\n  label\n  kind\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment ElementState on ElementState {\n  element\n  kind\n  engaged\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  on\n  power\n  wavelength\n  repetitionRate\n  intensity\n  open\n  transmission\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  correctionCollar\n  iris\n  focalLength\n  transmittance\n  tiltX\n  tiltY\n  rFraction\n  diameter\n  angle\n  retardance\n  __typename\n}\n\nfragment MicroscopeState on OptikitStateGraph {\n  instrument\n  elements {\n    ...ElementState\n    __typename\n  }\n  beams {\n    edge\n    wavelength\n    power\n    polarization\n    __typename\n  }\n  stage {\n    x\n    y\n    z\n    __typename\n  }\n  focus\n  temperature\n  humidity\n  co2\n  scan {\n    dwellTime\n    zoom\n    averaging\n    bidirectional\n    __typename\n  }\n  channel {\n    excitation\n    emission\n    detection {\n      min\n      max\n      __typename\n    }\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}'
        name = 'MicroscopeState'
        type = 'OptikitStateGraph'

class MrStatePhaseEncoding(BaseModel):
    """A dataset axis an encoding ran along, and the sense it was traversed in"""
    typename: Literal['MrEncodingAxis'] = Field(alias='__typename', default='MrEncodingAxis', exclude=True)
    axis: str
    "A dataset axis name, e.g. 'y'"
    reversed: bool
    model_config = ConfigDict(frozen=True)

class MrStateSliceEncoding(BaseModel):
    """A dataset axis an encoding ran along, and the sense it was traversed in"""
    typename: Literal['MrEncodingAxis'] = Field(alias='__typename', default='MrEncodingAxis', exclude=True)
    axis: str
    "A dataset axis name, e.g. 'y'"
    reversed: bool
    model_config = ConfigDict(frozen=True)

class MrStateDiffusion(BaseModel):
    """The diffusion weighting of one volume"""
    typename: Literal['MrDiffusion'] = Field(alias='__typename', default='MrDiffusion', exclude=True)
    b_value: GenericQuantity = Field(alias='bValue')
    direction: tuple[float, ...] | None = Field(default=None)
    'Unit gradient direction (x, y, z) in scanner space'
    model_config = ConfigDict(frozen=True)

class MrState(MikroFetchable, BaseModel):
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
        """Meta class for MrState"""
        document = 'fragment DeviceState on DeviceState {\n  label\n  kind\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment MrPulseTrain on MrPulseTrain {\n  averages\n  steadyState\n  without\n  steps {\n    __typename\n    kind\n    at\n    duration\n    component\n    inferred\n    ... on MrPrepareStep {\n      preparation\n      flipAngle\n    }\n    ... on MrExciteStep {\n      flipAngle\n      variableFlipAngle\n      thickness\n    }\n    ... on MrRefocusStep {\n      flipAngle\n    }\n    ... on MrDiffuseStep {\n      gradientDuration\n      gradientSeparation\n    }\n    ... on MrReadStep {\n      trajectory\n      pixelBandwidth\n      echoTrainLength\n      partialFourier\n      partialFourierFraction\n    }\n    ... on MrSpoilStep {\n      spoiling\n    }\n  }\n  __typename\n}\n\nfragment MrState on MrStateGraph {\n  fieldStrength\n  imagingFrequency\n  nucleus\n  pulseTrain {\n    ...MrPulseTrain\n    __typename\n  }\n  sequence\n  sequenceName\n  acquisition\n  repetitionTime\n  echoTime\n  inversionTime\n  flipAngle\n  phaseEncoding {\n    axis\n    reversed\n    __typename\n  }\n  sliceEncoding {\n    axis\n    reversed\n    __typename\n  }\n  totalReadoutTime\n  inPlaneAcceleration\n  multibandFactor\n  diffusion {\n    bValue\n    direction\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}'
        name = 'MrState'
        type = 'MrStateGraph'

class AnimationWaypoint(MikroFetchable, BaseModel):
    """One camera pose in a tour, and how the viewer travels to it"""
    typename: Literal['AnimationWaypoint'] = Field(alias='__typename', default='AnimationWaypoint', exclude=True)
    id: ID
    order: int
    "The pose's index in the tour. Written by enumeration when the tour is authored, so it always runs 0, 1, 2 ... with no gaps"
    name: str
    "What this stop shows, e.g. 'the nucleus'"
    duration_ms: int = Field(alias='durationMs')
    'How long the viewer takes to travel TO this pose, in milliseconds. Ignored for the first pose, which is where the tour starts'
    easing: Easing
    'How the viewer eases the camera along that travel'
    camera: CameraState
    "Where the camera is: a position keyed by the world's axis names, plus the flat and volumetric views of it"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for AnimationWaypoint"""
        document = 'fragment CameraState on CameraState {\n  position\n  crossSectionOrientation\n  crossSectionScale\n  projectionOrientation\n  projectionScale\n  __typename\n}\n\nfragment AnimationWaypoint on AnimationWaypoint {\n  id\n  order\n  name\n  durationMs\n  easing\n  camera {\n    ...CameraState\n    __typename\n  }\n  __typename\n}'
        name = 'AnimationWaypoint'
        type = 'AnimationWaypoint'

class CommentThread(Comment, MikroFetchable, BaseModel):
    """A remark on an object; a thread is the comments on one object, replies under what they answer."""
    typename: Literal['Comment'] = Field(alias='__typename', default='Comment', exclude=True)
    replies: tuple[Comment, ...]
    'The comments answering it, oldest first'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for CommentThread"""
        document = 'fragment Comment on Comment {\n  id\n  identifier\n  object\n  descendants\n  text\n  author\n  mentions\n  parent\n  createdAt\n  editedAt\n  resolvedAt\n  resolvedBy\n  __typename\n}\n\nfragment CommentThread on Comment {\n  ...Comment\n  replies {\n    ...Comment\n    __typename\n  }\n  __typename\n}'
        name = 'CommentThread'
        type = 'Comment'

class CoordinateSystem(CoordinateSystemTrait, MikroFetchable, BaseModel):
    """A named coordinate space: a node in the transformation graph. Its axes are ordered, and that order is the order of the array's dimensions"""
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    epoch: datetime | None = Field(default=None)
    "The wall-clock instant this system's time axis has its origin at: `wall_clock = epoch + t * unit`. A property of the space, not of any composition over it. Meaningful only for a unit-carrying system with a TIME axis (a shared world space); null when the clock is unanchored -- the time axis is still a perfectly composable relative coordinate"
    reference: str | None = Field(default=None)
    "The frame this space is, by which callers find it again instead of minting a second one: a URI (`nifti:mni152`) names a frame shared by everyone in the organization, a plain key (`stage`) one of `referenceApp`'s own. The spatial counterpart of `epoch`, an identity rather than a value. Null for a space nobody needs to find again"
    reference_app: str | None = Field(default=None, alias='referenceApp')
    'The identifier of the app an app-scoped `reference` belongs to; null for a URI reference, which belongs to nobody'
    axes: tuple[Axis, ...]
    "The system's axes, in the order the data has them: for a system backed by an array, its store's dimension order; for a table, its coordinate columns as declared. No ordering by type is imposed on either. What matters downstream is that the *spatial* axes are in array order, which is what the render axes are derived from"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for CoordinateSystem"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}'
        name = 'CoordinateSystem'
        type = 'CoordinateSystem'

class KindShapeSymbol(BaseModel):
    """What a kind or a protocol is drawn as: a LOGO blok"""
    typename: Literal['KindSymbol'] = Field(alias='__typename', default='KindSymbol', exclude=True)
    source: str
    'The blok in BSX'
    model_config = ConfigDict(frozen=True)

class KindShapeMeasures(BaseModel):
    """One measure of a readout (or a kind's default): what it reads, on which feature, and how it makes one value"""
    typename: Literal['ReadoutMeasure'] = Field(alias='__typename', default='ReadoutMeasure', exclude=True)
    key: str
    feature: str
    model_config = ConfigDict(frozen=True)

class KindShapeBehaviours(BaseModel):
    """One thing a kind does: FLUORESCES (its peaks), STAINS (its absorbance, stain vector), BINDS or BEARS a `target` kind, EXPIRES (on a day), STORABLE (how kept), ORDERABLE (an `offer`); the same for every one of its entities, or different for each, when `attribute` names the column holding each one's own"""
    typename: Literal['KindBehaviour'] = Field(alias='__typename', default='KindBehaviour', exclude=True)
    id: ID
    type: BehaviourType
    model_config = ConfigDict(frozen=True)

class KindShapeContains(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    model_config = ConfigDict(frozen=True)

class KindShape(MikroFetchable, BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    category: KindCategory
    symbol: KindShapeSymbol | None = Field(default=None)
    'What it is drawn as; null: drawn by its name or category'
    features: tuple[KindFeature, ...]
    'Its features, `general` (the whole thing) first: the parts a link names, `soma`, `ais.start`'
    measures: tuple[KindShapeMeasures, ...]
    "Its default measures: what a project's readout of it starts from"
    behaviours: tuple[KindShapeBehaviours, ...]
    'What it does: fluoresces, stains, binds a kind, bears a kind (channel labelling walks these); expires, carries (fields of its entities)'
    contains: tuple[KindShapeContains, ...]
    'The structure kinds its things may hold, as declared (walked through them when offering features)'
    contains_mode: RuleMode = Field(alias='containsMode')
    'SUGGESTION: what it contains is offered first. RULE: nothing else may be part of its things'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for KindShape"""
        document = 'fragment KindFeature on KindFeature {\n  key\n  label\n  description\n  cardinality\n  linkables {\n    identifier\n    requires {\n      key\n      operator\n      value\n      __typename\n    }\n    __typename\n  }\n  symbol {\n    source\n    __typename\n  }\n  when {\n    mode\n    conditions {\n      protocol {\n        id\n        name\n        __typename\n      }\n      appliedKinds {\n        id\n        key\n        label\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment KindShape on EntityKind {\n  id\n  key\n  label\n  category\n  symbol {\n    source\n    __typename\n  }\n  features {\n    ...KindFeature\n    __typename\n  }\n  measures {\n    key\n    feature\n    __typename\n  }\n  behaviours {\n    id\n    type\n    __typename\n  }\n  contains {\n    id\n    key\n    label\n    __typename\n  }\n  containsMode\n  __typename\n}'
        name = 'KindShape'
        type = 'EntityKind'

class EntityKindBinds(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class EntityKindBears(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class EntityKindSymbol(BaseModel):
    """What a kind or a protocol is drawn as: a LOGO blok"""
    typename: Literal['KindSymbol'] = Field(alias='__typename', default='KindSymbol', exclude=True)
    hash: str
    '`sha256:` of what it draws: keep a drawing under it'
    model_config = ConfigDict(frozen=True)

class EntityKindIdentifiers(BaseModel):
    """A kind's entry in a public database"""
    typename: Literal['KindIdentifier'] = Field(alias='__typename', default='KindIdentifier', exclude=True)
    source: KindSource
    accession: str
    'The entry: a PubChem CID, a UniProt accession, an FPbase slug, an RRID number'
    url: str
    "The entry's page"
    model_config = ConfigDict(frozen=True)

class EntityKindBehavioursTarget(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class EntityKindBehavioursOffer(BaseModel):
    """A vendor's offer: who sells it, under which number, in which pack"""
    typename: Literal['Offer'] = Field(alias='__typename', default='Offer', exclude=True)
    vendor: str
    catalog_number: str | None = Field(default=None, alias='catalogNumber')
    "The vendor's catalogue number"
    pack_size: str | None = Field(default=None, alias='packSize')
    'What one order brings: `100 µl`, `5 x 1 mg`'
    url: str | None = Field(default=None)
    'Its shop page'
    model_config = ConfigDict(frozen=True)

class EntityKindBehaviours(BaseModel):
    """One thing a kind does: FLUORESCES (its peaks), STAINS (its absorbance, stain vector), BINDS or BEARS a `target` kind, EXPIRES (on a day), STORABLE (how kept), ORDERABLE (an `offer`); the same for every one of its entities, or different for each, when `attribute` names the column holding each one's own"""
    typename: Literal['KindBehaviour'] = Field(alias='__typename', default='KindBehaviour', exclude=True)
    id: ID
    type: BehaviourType
    target: EntityKindBehavioursTarget | None = Field(default=None)
    'BINDS, BEARS: the kind it binds or bears'
    excitation: Length | None = Field(default=None)
    'FLUORESCES: its excitation peak'
    emission: Length | None = Field(default=None)
    'FLUORESCES: its emission peak'
    absorbance: Length | None = Field(default=None)
    'STAINS: its absorbance peak'
    stain_vector: tuple[float, ...] | None = Field(default=None, alias='stainVector')
    'STAINS: its reference RGB optical density, unit length'
    offer: EntityKindBehavioursOffer | None = Field(default=None)
    "ORDERABLE: the vendor's offer"
    model_config = ConfigDict(frozen=True)

class EntityKind(MikroFetchable, BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    key: str
    label: str
    description: str | None = Field(default=None)
    category: KindCategory
    measurable: bool
    "Whether data may MEASURE its entities: a SPECIMEN. Others are MARKED in their specimen's data"
    binds: tuple[EntityKindBinds, ...]
    "What it binds by affinity (its BINDS behaviours): an antigen, a species' IgG, DNA"
    bears: tuple[EntityKindBears, ...]
    "What it bears covalently (its BEARS behaviours): a conjugate's dye, an antibody's IgG"
    smiles: str | None = Field(default=None)
    'Its structure as SMILES, for a small molecule; formula and weight follow from it'
    symbol: EntityKindSymbol | None = Field(default=None)
    'What it is drawn as; null: drawn by its name or category'
    identifiers: tuple[EntityKindIdentifiers, ...]
    'Its entries in public databases: PubChem, UniProt, FPbase, Antibody Registry'
    fluoresces: bool
    'Whether it fluoresces: a channel can detect it'
    stains: bool
    'Whether it stains: a transmitted-light channel shows it'
    behaviours: tuple[EntityKindBehaviours, ...]
    'What it does: fluoresces, stains, binds a kind, bears a kind (channel labelling walks these); expires, carries (fields of its entities)'
    attributes: tuple[Parameter, ...]
    'What its entities record: genotype, sex'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for EntityKind"""
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment EntityKind on EntityKind {\n  descriptors\n  id\n  key\n  label\n  description\n  category\n  measurable\n  binds {\n    id\n    key\n    __typename\n  }\n  bears {\n    id\n    key\n    __typename\n  }\n  smiles\n  symbol {\n    hash\n    __typename\n  }\n  identifiers {\n    source\n    accession\n    url\n    __typename\n  }\n  fluoresces\n  stains\n  behaviours {\n    id\n    type\n    target {\n      id\n      key\n      __typename\n    }\n    excitation\n    emission\n    absorbance\n    stainVector\n    offer {\n      vendor\n      catalogNumber\n      packSize\n      url\n      __typename\n    }\n    __typename\n  }\n  attributes {\n    ...Parameter\n    __typename\n  }\n  __typename\n}'
        name = 'EntityKind'
        type = 'EntityKind'

class ProtocolSymbol(BaseModel):
    """What a kind or a protocol is drawn as: a LOGO blok"""
    typename: Literal['KindSymbol'] = Field(alias='__typename', default='KindSymbol', exclude=True)
    hash: str
    '`sha256:` of what it draws: keep a drawing under it'
    source: str
    'The blok in BSX'
    model_config = ConfigDict(frozen=True)

class ProtocolRolesKinds(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    model_config = ConfigDict(frozen=True)

class ProtocolRoles(BaseModel):
    """A role a protocol's events fill"""
    typename: Literal['ProtocolRole'] = Field(alias='__typename', default='ProtocolRole', exclude=True)
    key: str
    direction: RoleDirection
    made_from: tuple[str, ...] = Field(alias='madeFrom')
    '(OUT, THROUGH) the roles it is made from, by key'
    kinds: tuple[ProtocolRolesKinds, ...]
    'The kinds it admits; with `categories` empty, any'
    categories: tuple[KindCategory, ...]
    min: int
    max: int | None = Field(default=None)
    parameters: tuple[Parameter, ...]
    'What each of its participants carries (a volume)'
    model_config = ConfigDict(frozen=True)

class ProtocolVersion(BaseModel):
    """A protocol as it read after one save: what an event that pinned it followed"""
    typename: Literal['ProtocolVersion'] = Field(alias='__typename', default='ProtocolVersion', exclude=True)
    id: ID
    "The history row's id"
    number: int
    '1 for the protocol as made, then one up per save'
    model_config = ConfigDict(frozen=True)

class Protocol(MikroFetchable, BaseModel):
    """A procedure: the roles its events fill, the parameters they carry, its written steps. Edited in place: every save is a version, and each event pins the version it followed"""
    __identifier__: ClassVar[Literal['@mikro/protocol']] = '@mikro/protocol'
    typename: Literal['Protocol'] = Field(alias='__typename', default='Protocol', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    symbol: ProtocolSymbol | None = Field(default=None)
    'What it is drawn as, as a kind is; null: drawn by its name'
    description: str | None = Field(default=None)
    document: Descendants | None = Field(default=None)
    'The written procedure: a rich-text document (Plate nodes); `description` holds its text'
    action: str | None = Field(default=None)
    roles: tuple[ProtocolRoles, ...]
    'The roles its events fill'
    parameters: tuple[Parameter, ...]
    'The parameters each event carries'
    version: ProtocolVersion
    'Its current version: what an event recorded now follows'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Protocol"""
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment Protocol on Protocol {\n  descriptors\n  id\n  name\n  symbol {\n    hash\n    source\n    __typename\n  }\n  description\n  document\n  action\n  roles {\n    key\n    direction\n    madeFrom\n    kinds {\n      id\n      key\n      label\n      __typename\n    }\n    categories\n    min\n    max\n    parameters {\n      ...Parameter\n      __typename\n    }\n    __typename\n  }\n  parameters {\n    ...Parameter\n    __typename\n  }\n  version {\n    id\n    number\n    __typename\n  }\n  __typename\n}'
        name = 'Protocol'
        type = 'Protocol'

class SubjectVia(BaseModel):
    """A lineage node, named"""
    typename: Literal['LineageRef'] = Field(alias='__typename', default='LineageRef', exclude=True)
    key: ID
    '`<kind>:<id>`, the key `lineage` gives it'
    kind: LineageNodeKind
    'What it is'
    id: ID
    'Its ID, as its own query takes it'
    name: str
    'Its name'
    model_config = ConfigDict(frozen=True)

class Subject(MikroFetchable, BaseModel):
    """An entity some data is about: a MEASURES mention of the data itself, or (`depth` > 0) of something it was made from, named in `via`"""
    typename: Literal['Subject'] = Field(alias='__typename', default='Subject', exclude=True)
    mention: InstanceMention
    'The MEASURES mention: the entity, which of its features, the measurement that acquired it'
    depth: int
    '0 when the data itself says it; else how many lineage hops up the container saying it is'
    via: SubjectVia | None = Field(default=None)
    'The container the mention is of, when it is not the data itself: the image a mask was segmented from, the image a shape is drawn over'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Subject"""
        document = 'fragment InstanceMention on InstanceMention {\n  id\n  verb\n  entity {\n    id\n    name\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  scalar {\n    id\n    __typename\n  }\n  measurement {\n    id\n    start\n    __typename\n  }\n  __typename\n}\n\nfragment Subject on Subject {\n  mention {\n    ...InstanceMention\n    __typename\n  }\n  depth\n  via {\n    key\n    kind\n    id\n    name\n    __typename\n  }\n  __typename\n}'
        name = 'Subject'
        type = 'Subject'

class EventProtocol(BaseModel):
    """A procedure: the roles its events fill, the parameters they carry, its written steps. Edited in place: every save is a version, and each event pins the version it followed"""
    __identifier__: ClassVar[Literal['@mikro/protocol']] = '@mikro/protocol'
    typename: Literal['Protocol'] = Field(alias='__typename', default='Protocol', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class EventProtocolVersion(BaseModel):
    """A protocol as it read after one save: what an event that pinned it followed"""
    typename: Literal['ProtocolVersion'] = Field(alias='__typename', default='ProtocolVersion', exclude=True)
    id: ID
    "The history row's id"
    number: int
    '1 for the protocol as made, then one up per save'
    model_config = ConfigDict(frozen=True)

class EventSetup(BaseModel):
    """One physical setup, by the `parts` it has or had (`setSetupParts`), and by instruments grouped in it by hand (`revisions`). A label over content: no instrument's ref changes"""
    typename: Literal['Setup'] = Field(alias='__typename', default='Setup', exclude=True)
    id: ID
    name: str
    'What the facility calls it'
    category: str | None = Field(default=None)
    "What kind of machine it is: 'vibratome', 'confocal'"
    model_config = ConfigDict(frozen=True)

class Event(MikroFetchable, BaseModel):
    """One thing that happened: a protocol done (PROCEDURE, with its participants), data acquired (MEASUREMENT, its `measured` data), or something no one did (OCCURRENCE: a birth, a death). Edited in place: `versions` and `participantChanges` keep what it was"""
    __identifier__: ClassVar[Literal['@mikro/event']] = '@mikro/event'
    typename: Literal['Event'] = Field(alias='__typename', default='Event', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    category: EventCategory
    name: str | None = Field(default=None)
    "What it was: Head CT, Death; null, its protocol's name"
    protocol: EventProtocol | None = Field(default=None)
    'The recipe it followed: a procedure always has one, an occurrence never'
    protocol_version: EventProtocolVersion | None = Field(default=None, alias='protocolVersion')
    'The version of its protocol it followed, pinned when it was recorded'
    start: datetime | None = Field(default=None)
    'When it began; null when no one knows'
    end: datetime | None = Field(default=None)
    note: str | None = Field(default=None)
    revision: int
    'One up per edit: send it with an edit, which is refused if it moved'
    parameters: Any
    'Its parameter values, keyed as the protocol declares them; empty for a user blind to what was used'
    setup: EventSetup | None = Field(default=None)
    'The machine it happened on: the vibratome, the confocal'
    participants: tuple[Participant, ...]
    'Who took part, in which role (never in a measurement); IN roles withheld from a user blind to what was used'
    measured: tuple[InstanceMention, ...]
    '(MEASUREMENT) The data it acquired, of what and where: its MEASURES mentions'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Event"""
        document = 'fragment InstanceMention on InstanceMention {\n  id\n  verb\n  entity {\n    id\n    name\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  scalar {\n    id\n    __typename\n  }\n  measurement {\n    id\n    start\n    __typename\n  }\n  __typename\n}\n\nfragment Participant on Participant {\n  id\n  role\n  direction\n  parameters\n  amount\n  entity {\n    id\n    name\n    __typename\n  }\n  madeFrom {\n    id\n    role\n    entity {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Event on Event {\n  descriptors\n  id\n  category\n  name\n  protocol {\n    id\n    name\n    __typename\n  }\n  protocolVersion {\n    id\n    number\n    __typename\n  }\n  start\n  end\n  note\n  revision\n  parameters\n  setup {\n    id\n    name\n    category\n    __typename\n  }\n  participants {\n    ...Participant\n    __typename\n  }\n  measured {\n    ...InstanceMention\n    __typename\n  }\n  __typename\n}'
        name = 'Event'
        type = 'Event'

class ProjectDesignLayoutKinds(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    label: str
    model_config = ConfigDict(frozen=True)

class ProjectDesignLayoutMembers(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class ProjectDesignLayout(BaseModel):
    """A slot of a project's layout: which kinds go in, how many, and whom a rule brings in"""
    typename: Literal['ProjectSlot'] = Field(alias='__typename', default='ProjectSlot', exclude=True)
    key: str
    label: str | None = Field(default=None)
    kinds: tuple[ProjectDesignLayoutKinds, ...]
    'The kinds that go in; with `categories` empty, any'
    categories: tuple[KindCategory, ...]
    min: int
    max: int | None = Field(default=None)
    include: EventRule | None = Field(default=None)
    'Who joins by rule, without being added'
    members: tuple[ProjectDesignLayoutMembers, ...]
    'Its members: added, then joined by rule'
    included: tuple[ID, ...]
    'Which of them joined by rule'
    model_config = ConfigDict(frozen=True)

class ProjectDesignGroupsMembers(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class ProjectDesignGroups(BaseModel):
    """An experimental group: the subjects a recorded event sorted into it"""
    typename: Literal['ProjectGroup'] = Field(alias='__typename', default='ProjectGroup', exclude=True)
    key: str
    label: str | None = Field(default=None)
    slot: str | None = Field(default=None)
    'The slot whose members it sorts; the first if unset'
    rule: EventRule
    members: tuple[ProjectDesignGroupsMembers, ...]
    model_config = ConfigDict(frozen=True)

class ProjectDesignAllocationEntity(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class ProjectDesignAllocation(BaseModel):
    """One subject of the groups and the groups it fell in"""
    typename: Literal['GroupAllocation'] = Field(alias='__typename', default='GroupAllocation', exclude=True)
    entity: ProjectDesignAllocationEntity
    groups: tuple[str, ...]
    status: AllocationStatus
    model_config = ConfigDict(frozen=True)

class ProjectDesignBlindToProtocol(BaseModel):
    """A procedure: the roles its events fill, the parameters they carry, its written steps. Edited in place: every save is a version, and each event pins the version it followed"""
    __identifier__: ClassVar[Literal['@mikro/protocol']] = '@mikro/protocol'
    typename: Literal['Protocol'] = Field(alias='__typename', default='Protocol', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ProjectDesignBlindTo(BaseModel):
    """A protocol blinded users are kept from: USED hides its values and what was applied (and `roles`), ALL its events"""
    typename: Literal['BlindTo'] = Field(alias='__typename', default='BlindTo', exclude=True)
    protocol: ProjectDesignBlindToProtocol
    hide: BlindHide
    roles: tuple[str, ...]
    model_config = ConfigDict(frozen=True)

class ProjectDesignBlindAttributesKind(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ProjectDesignBlindAttributes(BaseModel):
    """Attributes of a kind blinded users are kept from, on the project's members and their parts"""
    typename: Literal['BlindAttributes'] = Field(alias='__typename', default='BlindAttributes', exclude=True)
    kind: ProjectDesignBlindAttributesKind
    attributes: tuple[str, ...]
    model_config = ConfigDict(frozen=True)

class ProjectDesign(MikroFetchable, BaseModel):
    """One piece of work, such as a study: the entities added to it, and everything they are made of"""
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    id: ID
    name: str
    blinded: bool
    'Whether you are blind to it: you see its members by code, and not its groups'
    owned: bool
    'Whether you own it: only its owner blinds and unblinds'
    code_names: bool = Field(alias='codeNames')
    'Whether its blinded users see its members by code'
    layout: tuple[ProjectDesignLayout, ...]
    'Its layout: the slots that decide what may be in it, with their members'
    groups: tuple[ProjectDesignGroups, ...]
    'Its experimental groups, decided by recorded events; empty for a user blind to it'
    allocation: tuple[ProjectDesignAllocation, ...]
    'Every subject of the groups: ASSIGNED to one, UNASSIGNED, or in CONFLICT between several; empty for a user blind to it'
    blind_to: tuple[ProjectDesignBlindTo, ...] = Field(alias='blindTo')
    'What its blinded users are kept from'
    blind_attributes: tuple[ProjectDesignBlindAttributes, ...] = Field(alias='blindAttributes')
    'The attributes its blinded users are kept from'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ProjectDesign"""
        document = 'fragment EventRule on EventRule {\n  protocol\n  role\n  where {\n    parameter\n    equals\n    __typename\n  }\n  has {\n    attribute\n    equals\n    __typename\n  }\n  withKind {\n    id\n    key\n    label\n    __typename\n  }\n  withEntity\n  after\n  before\n  __typename\n}\n\nfragment ProjectDesign on Project {\n  id\n  name\n  blinded\n  owned\n  codeNames\n  layout {\n    key\n    label\n    kinds {\n      id\n      key\n      label\n      __typename\n    }\n    categories\n    min\n    max\n    include {\n      ...EventRule\n      __typename\n    }\n    members {\n      id\n      name\n      __typename\n    }\n    included\n    __typename\n  }\n  groups {\n    key\n    label\n    slot\n    rule {\n      ...EventRule\n      __typename\n    }\n    members {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n  allocation {\n    entity {\n      id\n      name\n      __typename\n    }\n    groups\n    status\n    __typename\n  }\n  blindTo {\n    protocol {\n      id\n      name\n      __typename\n    }\n    hide\n    roles\n    __typename\n  }\n  blindAttributes {\n    kind {\n      id\n      key\n      __typename\n    }\n    attributes\n    __typename\n  }\n  __typename\n}'
        name = 'ProjectDesign'
        type = 'Project'

class ArchivedProject(Project, MikroFetchable, BaseModel):
    """One piece of work, such as a study: the entities added to it, and everything they are made of"""
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    archive: Archive | None = Field(default=None)
    'The archiving holding it: who archived it, when and why. Null while it is active'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ArchivedProject"""
        document = 'fragment Archive on Archive {\n  id\n  reason\n  contents\n  createdAt\n  unarchivedAt\n  user {\n    sub\n    __typename\n  }\n  __typename\n}\n\nfragment Project on Project {\n  descriptors\n  id\n  name\n  description\n  __typename\n}\n\nfragment ArchivedProject on Project {\n  ...Project\n  archive {\n    ...Archive\n    __typename\n  }\n  __typename\n}'
        name = 'ArchivedProject'
        type = 'Project'

class EntityGraph(MikroFetchable, BaseModel):
    """Entities, events and the data about them, around a start: `entityGraph`"""
    typename: Literal['EntityGraph'] = Field(alias='__typename', default='EntityGraph', exclude=True)
    roots: tuple[ID, ...]
    "The start's node keys: a project's members, the nodes unfolded"
    truncated: bool
    'Whether the walk stopped at `limit`'
    nodes: tuple[EntityGraphNode, ...]
    edges: tuple[EntityGraphEdge, ...]
    "Every edge between two of `nodes`; an unfold's may end at a node it was told to `exclude`"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for EntityGraph"""
        document = 'fragment EntityGraphEdge on EntityGraphEdge {\n  key\n  kind\n  source\n  target\n  label\n  inverseLabel\n  relationType\n  sourceFeature\n  targetFeature\n  role\n  sourceRole\n  entity\n  direction\n  verb\n  event\n  __typename\n}\n\nfragment EntityGraphNode on EntityGraphNode {\n  key\n  kind\n  id\n  name\n  depth\n  hasMore\n  more {\n    kind\n    count\n    __typename\n  }\n  lineageKind\n  entityKind {\n    id\n    key\n    label\n    category\n    symbol {\n      hash\n      source\n      __typename\n    }\n    __typename\n  }\n  coded\n  category\n  start\n  end\n  setup\n  setupName\n  protocol {\n    id\n    name\n    symbol {\n      hash\n      source\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment EntityGraph on EntityGraph {\n  roots\n  truncated\n  nodes {\n    ...EntityGraphNode\n    __typename\n  }\n  edges {\n    ...EntityGraphEdge\n    __typename\n  }\n  __typename\n}'
        name = 'EntityGraph'
        type = 'EntityGraph'

class InstrumentGraphElementsBase(BaseModel):
    """Common interface for all optical elements"""
    id: ID
    "The element's id, authored and unique within its instrument"
    label: str
    'Element label'
    kind: ElementKind
    'Element kind'
    manufacturer: str | None = Field(default=None)
    model: str | None = Field(default=None)
    serial_number: str | None = Field(default=None, alias='serialNumber')
    part_key: str | None = Field(default=None, alias='partKey')
    'The part it is, as its converter keyed it; `Instrument.parts` holds the parts'
    asset: str | None = Field(default=None)
    'What the element looks like: a kulisse model by content (`sha256:<hex>`), matched against `KulisseStore.ref`. It may name a model not uploaded yet; `Instrument.assets` holds those that are'
    model_config = ConfigDict(frozen=True)

class InstrumentGraphElementsBaseApertureElement(InstrumentGraphElementsBase, BaseModel):
    """A stop: a hole of some diameter. A pinhole with no confocal claim attached"""
    typename: Literal['ApertureElement'] = Field(alias='__typename', default='ApertureElement', exclude=True)

class InstrumentGraphElementsBaseBeamSplitterElement(InstrumentGraphElementsBase, BaseModel):
    """Beam splitter"""
    typename: Literal['BeamSplitterElement'] = Field(alias='__typename', default='BeamSplitterElement', exclude=True)

class InstrumentGraphElementsBaseCCDElement(InstrumentGraphElementsBase, BaseModel):
    """Detector"""
    typename: Literal['CCDElement'] = Field(alias='__typename', default='CCDElement', exclude=True)

class InstrumentGraphElementsBaseCustomElement(InstrumentGraphElementsBase, BaseModel):
    """An element no other kind fits, named by what it is"""
    typename: Literal['CustomElement'] = Field(alias='__typename', default='CustomElement', exclude=True)

class InstrumentGraphElementsBaseDetectorElement(InstrumentGraphElementsBase, BaseModel):
    """Detector"""
    typename: Literal['DetectorElement'] = Field(alias='__typename', default='DetectorElement', exclude=True)

class InstrumentGraphElementsBaseFilterElement(InstrumentGraphElementsBase, BaseModel):
    """A filter"""
    typename: Literal['FilterElement'] = Field(alias='__typename', default='FilterElement', exclude=True)

class InstrumentGraphElementsBaseLampElement(InstrumentGraphElementsBase, BaseModel):
    """Light source"""
    typename: Literal['LampElement'] = Field(alias='__typename', default='LampElement', exclude=True)

class InstrumentGraphElementsBaseLaserElement(InstrumentGraphElementsBase, BaseModel):
    """Light source"""
    typename: Literal['LaserElement'] = Field(alias='__typename', default='LaserElement', exclude=True)

class InstrumentGraphElementsBaseLensElement(InstrumentGraphElementsBase, BaseModel):
    """A lens"""
    typename: Literal['LensElement'] = Field(alias='__typename', default='LensElement', exclude=True)

class InstrumentGraphElementsBaseMirrorElement(InstrumentGraphElementsBase, BaseModel):
    """Mirror"""
    typename: Literal['MirrorElement'] = Field(alias='__typename', default='MirrorElement', exclude=True)

class InstrumentGraphElementsBaseObjectiveElement(InstrumentGraphElementsBase, BaseModel):
    """Microscope objective"""
    typename: Literal['ObjectiveElement'] = Field(alias='__typename', default='ObjectiveElement', exclude=True)

class InstrumentGraphElementsBaseOtherElement(InstrumentGraphElementsBase, BaseModel):
    """An element no kind names"""
    typename: Literal['OtherElement'] = Field(alias='__typename', default='OtherElement', exclude=True)

class InstrumentGraphElementsBaseOtherSourceElement(InstrumentGraphElementsBase, BaseModel):
    """Light source"""
    typename: Literal['OtherSourceElement'] = Field(alias='__typename', default='OtherSourceElement', exclude=True)

class InstrumentGraphElementsBasePinholeElement(InstrumentGraphElementsBase, BaseModel):
    """Pinhole"""
    typename: Literal['PinholeElement'] = Field(alias='__typename', default='PinholeElement', exclude=True)

class InstrumentGraphElementsBasePolarizerElement(InstrumentGraphElementsBase, BaseModel):
    """A polarization filter, at an angle"""
    typename: Literal['PolarizerElement'] = Field(alias='__typename', default='PolarizerElement', exclude=True)

class InstrumentGraphElementsBaseSampleElement(InstrumentGraphElementsBase, BaseModel):
    """The sample"""
    typename: Literal['SampleElement'] = Field(alias='__typename', default='SampleElement', exclude=True)

class InstrumentGraphElementsBaseShutterElement(InstrumentGraphElementsBase, BaseModel):
    """A blocker: open or closed. An AOTF or EOM used purely as a gate is one of these"""
    typename: Literal['ShutterElement'] = Field(alias='__typename', default='ShutterElement', exclude=True)

class InstrumentGraphElementsBaseWaveplateElement(InstrumentGraphElementsBase, BaseModel):
    """A retarder: a fraction of a wave, at an angle"""
    typename: Literal['WaveplateElement'] = Field(alias='__typename', default='WaveplateElement', exclude=True)

class InstrumentGraphElementsBaseCatchAll(InstrumentGraphElementsBase, BaseModel):
    """Catch all class for InstrumentGraphElementsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class InstrumentGraphEdges(BaseModel):
    """Directed edge connecting two ports"""
    typename: Literal['LightEdge'] = Field(alias='__typename', default='LightEdge', exclude=True)
    id: ID
    source_element_id: ID = Field(alias='sourceElementId')
    source_port_id: ID = Field(alias='sourcePortId')
    target_element_id: ID = Field(alias='targetElementId')
    target_port_id: ID = Field(alias='targetPortId')
    model_config = ConfigDict(frozen=True)

class InstrumentGraphGroups(BaseModel):
    """Elements of which at most one is engaged at a time: a turret, a filter wheel, a slider"""
    typename: Literal['ElementGroup'] = Field(alias='__typename', default='ElementGroup', exclude=True)
    name: str
    elements: tuple[ID, ...]
    model_config = ConfigDict(frozen=True)

class InstrumentGraph(BaseModel):
    """Optical elements and the edges between their ports: a whole instrument, or the part of it a state engaged"""
    typename: Literal['LightpathGraph'] = Field(alias='__typename', default='LightpathGraph', exclude=True)
    elements: tuple[Annotated[InstrumentGraphElementsBaseApertureElement | InstrumentGraphElementsBaseBeamSplitterElement | InstrumentGraphElementsBaseCCDElement | InstrumentGraphElementsBaseCustomElement | InstrumentGraphElementsBaseDetectorElement | InstrumentGraphElementsBaseFilterElement | InstrumentGraphElementsBaseLampElement | InstrumentGraphElementsBaseLaserElement | InstrumentGraphElementsBaseLensElement | InstrumentGraphElementsBaseMirrorElement | InstrumentGraphElementsBaseObjectiveElement | InstrumentGraphElementsBaseOtherElement | InstrumentGraphElementsBaseOtherSourceElement | InstrumentGraphElementsBasePinholeElement | InstrumentGraphElementsBasePolarizerElement | InstrumentGraphElementsBaseSampleElement | InstrumentGraphElementsBaseShutterElement | InstrumentGraphElementsBaseWaveplateElement, Field(discriminator='typename')] | InstrumentGraphElementsBaseCatchAll, ...]
    edges: tuple[InstrumentGraphEdges, ...]
    groups: tuple[InstrumentGraphGroups, ...]
    model_config = ConfigDict(frozen=True)

class Instrument(MikroFetchable, BaseModel):
    """An instrument, stored once by content. OPTICAL: a microscope's light path, every element (alternatives included), the edges light can take and the groups of which one is engaged (`graph`). MR, CT, EM, RIG: a scanner's, electron microscope's or rig's components, their wiring and groups (`deviceGraph`). The content is immutable, the name is a label; a state of its modality names it by `ref` and says how it was set"""
    typename: Literal['Instrument'] = Field(alias='__typename', default='Instrument', exclude=True)
    id: ID
    ref: str
    '`sha256:` of its canonical JSON: the same hardware always gets the same ref'
    name: str | None = Field(default=None)
    'What the facility calls it (`updateInstrument`). Not part of its content'
    modality: InstrumentModality
    'OPTICAL (a light path, `graph`), or MR, CT, EM, RIG (components, `deviceGraph`)'
    created_at: datetime = Field(alias='createdAt')
    'When it was first stored'
    mr_hardware: MrHardware | None = Field(default=None, alias='mrHardware')
    '(MR) Its typed parts: scanner, magnet, gradients, coils. Null when it was stored in free-form parts, which `deviceGraph` holds'
    em_hardware: EmHardware | None = Field(default=None, alias='emHardware')
    '(EM) Its typed parts: source, lenses, apertures, energy filter, detectors, stage. Null when it was stored in free-form parts, which `deviceGraph` holds'
    graph: InstrumentGraph
    'Its light path: elements, edges and groups. Empty unless OPTICAL'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Instrument"""
        document = 'fragment EmHardware on EmHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on EmSource {\n      emitter\n      material\n      energySpread\n    }\n    ... on EmLens {\n      role\n      sphericalAberration\n      chromaticAberration\n      focalLength\n    }\n    ... on EmAperture {\n      role\n      diameter\n    }\n    ... on EmCorrector {\n      role\n      corrects\n    }\n    ... on EmMonochromator {\n      energySpread\n    }\n    ... on EmEnergyFilter {\n      inColumn\n    }\n    ... on EmDetector {\n      detectorType\n      pixelSize\n    }\n    ... on EmStage {\n      maxTilt\n      cryo\n    }\n    ... on EmIonColumn {\n      species\n    }\n    ... on EmCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}\n\nfragment MrHardware on MrHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on MrMagnet {\n      fieldStrength\n      bore\n    }\n    ... on MrGradient {\n      maxAmplitude\n      maxSlewRate\n    }\n    ... on MrCoil {\n      coilType\n      transmits\n      receives\n      channels\n      nuclei\n    }\n    ... on MrCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}\n\nfragment Instrument on Instrument {\n  id\n  ref\n  name\n  modality\n  createdAt\n  mrHardware {\n    ...MrHardware\n    __typename\n  }\n  emHardware {\n    ...EmHardware\n    __typename\n  }\n  graph {\n    elements {\n      id\n      label\n      kind\n      manufacturer\n      model\n      serialNumber\n      partKey\n      asset\n      __typename\n    }\n    edges {\n      id\n      sourceElementId\n      sourcePortId\n      targetElementId\n      targetPortId\n      __typename\n    }\n    groups {\n      name\n      elements\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'Instrument'
        type = 'Instrument'

class TableLensTableDataset(HasParquestStoreTrait, TableDatasetLensTrait, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class TableLens(MikroFetchable, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    table_dataset: TableLensTableDataset = Field(alias='tableDataset')
    windows: tuple[Window, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for TableLens"""
        document = 'fragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment TableLens on TableLens {\n  descriptors\n  id\n  name\n  kind\n  tableDataset {\n    id\n    name\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}'
        name = 'TableLens'
        type = 'TableLens'

class SparseLensSparseDataset(SparseDatasetTrait, BaseModel):
    """A sparse matrix over two enumerated axes -- objects on one, features on the other -- stored as anndata-spelled zarr groups. It exists because a colouring names one *column*, so a colourable measurement is a column of a table: right for a few hundred features and impossible for a transcriptome, where a feature stops being a schema fact and becomes a data one. **Each axis is identified exactly once**, by its own `identifiedBy` -- a source whose contents are the ids, or the table whose rows the positions are. Its stores, axes and coordinate system are fixed at creation; a recomputation is a new dataset"""
    __identifier__: ClassVar[Literal['@mikro/sparsedataset']] = '@mikro/sparsedataset'
    typename: Literal['SparseDataset'] = Field(alias='__typename', default='SparseDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class SparseLens(MikroFetchable, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    sparse_dataset: SparseLensSparseDataset = Field(alias='sparseDataset')
    windows: tuple[Window, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    spec: tuple[SparseDatasetSpec, ...]
    "What this selection structurally is: its matrix's `spec` vocabulary, read over what its windows leave free. Materialized when the lens is made, and what the `sparseSpec` filter reads. An axis a window pins to one position (min == max) no longer counts, so one feature of a MATRIX is a VECTOR -- and a SLICE when it pins exactly the axes the matrix identifies itself by and a layout makes the read contiguous, which is what a SPARSE colour or filter picker entry accepts"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for SparseLens"""
        document = 'fragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment SparseLens on SparseLens {\n  descriptors\n  id\n  name\n  kind\n  sparseDataset {\n    id\n    name\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  spec\n  __typename\n}'
        name = 'SparseLens'
        type = 'SparseLens'

class MeshLensMeshCollection(MeshCollectionTrait, BaseModel):
    """An immutable collection of meshes, stored as one fabriks prefix. Ask its `store` for an access grant and query the Parquet directly (e.g. with DuckDB) rather than paginating meshes through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/meshcollection']] = '@mikro/meshcollection'
    typename: Literal['MeshCollection'] = Field(alias='__typename', default='MeshCollection', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class MeshLens(MikroFetchable, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    mesh_collection: MeshLensMeshCollection = Field(alias='meshCollection')
    windows: tuple[Window, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for MeshLens"""
        document = 'fragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment MeshLens on MeshLens {\n  descriptors\n  id\n  name\n  kind\n  meshCollection {\n    id\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}'
        name = 'MeshLens'
        type = 'MeshLens'

class NetworkLensNetworkCollection(NetworkCollectionTrait, BaseModel):
    """An immutable collection of networks, stored as one konnektion prefix. Ask its `store` for an access grant and query the Parquet directly (e.g. with DuckDB) rather than paginating nodes through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/networkcollection']] = '@mikro/networkcollection'
    typename: Literal['NetworkCollection'] = Field(alias='__typename', default='NetworkCollection', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class NetworkLens(MikroFetchable, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    network_collection: NetworkLensNetworkCollection = Field(alias='networkCollection')
    windows: tuple[Window, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for NetworkLens"""
        document = 'fragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment NetworkLens on NetworkLens {\n  descriptors\n  id\n  name\n  kind\n  networkCollection {\n    id\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}'
        name = 'NetworkLens'
        type = 'NetworkLens'

class FixtureLensFixture(BaseModel):
    """A piece of hardware around the sample -- a coverslip, a dish, a holder -- stored as one binary glTF. Ask its `store` for an `accessGrant` and load the file whole; its space's axes carry the units its vertices are in"""
    __identifier__: ClassVar[Literal['@mikro/fixture']] = '@mikro/fixture'
    typename: Literal['Fixture'] = Field(alias='__typename', default='Fixture', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class FixtureLens(MikroFetchable, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    fixture: FixtureLensFixture
    'The fixture this lens selects over'
    windows: tuple[Window, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for FixtureLens"""
        document = 'fragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment FixtureLens on FixtureLens {\n  descriptors\n  id\n  name\n  kind\n  fixture {\n    id\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}'
        name = 'FixtureLens'
        type = 'FixtureLens'

class AnnotationLensAnnotationCollection(BaseModel):
    """A named set of human-drawn annotations, owning the coordinate system they are drawn in. The CRUD counterpart of a table dataset's machine-produced rows: shapes a person draws and edits, sharing one drawing space and one registration story"""
    __identifier__: ClassVar[Literal['@mikro/annotationcollection']] = '@mikro/annotationcollection'
    typename: Literal['AnnotationCollection'] = Field(alias='__typename', default='AnnotationCollection', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AnnotationLens(MikroFetchable, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    annotation_collection: AnnotationLensAnnotationCollection = Field(alias='annotationCollection')
    windows: tuple[Window, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for AnnotationLens"""
        document = 'fragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment AnnotationLens on AnnotationLens {\n  descriptors\n  id\n  name\n  kind\n  annotationCollection {\n    id\n    name\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}'
        name = 'AnnotationLens'
        type = 'AnnotationLens'

class PathPieceIdentifiers(BaseModel):
    """Names a part: `app` is held to `value` being unique within `scope`"""
    typename: Literal['PartIdentifier'] = Field(alias='__typename', default='PartIdentifier', exclude=True)
    app: str
    'The app whose name it is'
    scope: PartScope
    'How much `value` names'
    value: str
    'The serial number, article number or design name'
    model_config = ConfigDict(frozen=True)

class PathPiece(MikroFetchable, BaseModel):
    """One thing the light met"""
    typename: Literal['LightPathElement'] = Field(alias='__typename', default='LightPathElement', exclude=True)
    id: ID
    'Unique within the path'
    kind: PathElementKind
    'How it acts on the light'
    subkind: PathElementSubkind | None = Field(default=None)
    '(MODULATOR) What sort of it; null when not stated'
    label: str | None = Field(default=None)
    'Its display name'
    behaviour: str | None = Field(default=None)
    "The vendor's own kind"
    custom_kind: str | None = Field(default=None, alias='customKind')
    '(CUSTOM) What it is'
    identifiers: tuple[PathPieceIdentifiers, ...]
    'Which part it is, by `app`, `scope` and `key`'
    nominal: Nominal | None = Field(default=None)
    'What it is sold as: from its part, else as the file said'
    config: ElementConfig | None = Field(default=None)
    'How it was set'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for PathPiece"""
        document = 'fragment ElementConfig on ElementConfig {\n  wavelength\n  power\n  intensity\n  repetitionRate\n  pulseWidth\n  pulseDelay\n  band {\n    min\n    max\n    __typename\n  }\n  transmission\n  mode\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  gate {\n    delay\n    width\n    __typename\n  }\n  deadTime\n  timeResolution\n  zoom\n  dwellTime\n  averaging\n  bidirectional\n  focus\n  correctionCollar\n  iris\n  diameter\n  innerDiameter\n  angle\n  period\n  phase\n  frequency\n  position {\n    x\n    y\n    z\n    __typename\n  }\n  temperature\n  humidity\n  co2\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment Nominal on Nominal {\n  wavelength\n  bandwidth\n  tunable {\n    min\n    max\n    __typename\n  }\n  lampType\n  focalLength\n  numericalAperture\n  magnification\n  designTubeLength\n  immersion\n  workingDistance\n  bands {\n    min\n    max\n    __typename\n  }\n  reflects\n  pixelSize\n  width\n  height\n  retardance\n  vortexCharge\n  lineSpacing\n  freeSpectralRange\n  elements\n  modes\n  __typename\n}\n\nfragment PathPiece on LightPathElement {\n  id\n  kind\n  subkind\n  label\n  behaviour\n  customKind\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  nominal {\n    ...Nominal\n    __typename\n  }\n  config {\n    ...ElementConfig\n    __typename\n  }\n  __typename\n}'
        name = 'PathPiece'
        type = 'LightPathElement'

class PlannedEventProtocol(BaseModel):
    """A procedure: the roles its events fill, the parameters they carry, its written steps. Edited in place: every save is a version, and each event pins the version it followed"""
    __identifier__: ClassVar[Literal['@mikro/protocol']] = '@mikro/protocol'
    typename: Literal['Protocol'] = Field(alias='__typename', default='Protocol', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class PlannedEventSetup(BaseModel):
    """One physical setup, by the `parts` it has or had (`setSetupParts`), and by instruments grouped in it by hand (`revisions`). A label over content: no instrument's ref changes"""
    typename: Literal['Setup'] = Field(alias='__typename', default='Setup', exclude=True)
    id: ID
    name: str
    'What the facility calls it'
    model_config = ConfigDict(frozen=True)

class PlannedEventAssignee(BaseModel):
    """A user account. The sub is the stable subject identifier from the identity provider; creator and assigner fields across the API reference this type."""
    typename: Literal['User'] = Field(alias='__typename', default='User', exclude=True)
    id: ID
    sub: str
    model_config = ConfigDict(frozen=True)

class PlannedEventEvent(BaseModel):
    """One thing that happened: a protocol done (PROCEDURE, with its participants), data acquired (MEASUREMENT, its `measured` data), or something no one did (OCCURRENCE: a birth, a death). Edited in place: `versions` and `participantChanges` keep what it was"""
    __identifier__: ClassVar[Literal['@mikro/event']] = '@mikro/event'
    typename: Literal['Event'] = Field(alias='__typename', default='Event', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class PlannedEventAfterPlan(BaseModel):
    """An event still to happen, on the lab calendar. Recording an event with `plan` does it"""
    typename: Literal['PlannedEvent'] = Field(alias='__typename', default='PlannedEvent', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class PlannedEventAfterEvent(BaseModel):
    """One thing that happened: a protocol done (PROCEDURE, with its participants), data acquired (MEASUREMENT, its `measured` data), or something no one did (OCCURRENCE: a birth, a death). Edited in place: `versions` and `participantChanges` keep what it was"""
    __identifier__: ClassVar[Literal['@mikro/event']] = '@mikro/event'
    typename: Literal['Event'] = Field(alias='__typename', default='Event', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class PlannedEvent(MikroFetchable, BaseModel):
    """An event still to happen, on the lab calendar. Recording an event with `plan` does it"""
    typename: Literal['PlannedEvent'] = Field(alias='__typename', default='PlannedEvent', exclude=True)
    id: ID
    category: EventCategory
    status: PlanStatus
    name: str | None = Field(default=None)
    start: datetime
    end: datetime | None = Field(default=None)
    parameters: Any
    'Values its event will start from'
    note: str | None = Field(default=None)
    reason: str | None = Field(default=None)
    'Why it was skipped or cancelled'
    series: ID | None = Field(default=None)
    'Shared by the plans of one repeat'
    offset_days: float | None = Field(default=None, alias='offsetDays')
    'Days after what it follows it starts'
    overdue: bool
    'Still to do, and its time is past'
    protocol: PlannedEventProtocol | None = Field(default=None)
    setup: PlannedEventSetup | None = Field(default=None)
    'The machine it is booked on'
    assignee: PlannedEventAssignee | None = Field(default=None)
    'Who will do it'
    event: PlannedEventEvent | None = Field(default=None)
    'The event that did it'
    after_plan: PlannedEventAfterPlan | None = Field(default=None, alias='afterPlan')
    'The plan it follows: it starts `offsetDays` after that one (its event, once done); null for a user blind to its protocol'
    after_event: PlannedEventAfterEvent | None = Field(default=None, alias='afterEvent')
    'The event it follows: it starts `offsetDays` after'
    participants: tuple[PlannedParticipant, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for PlannedEvent"""
        document = 'fragment PlannedParticipant on PlannedParticipant {\n  id\n  role\n  count\n  entity {\n    id\n    name\n    __typename\n  }\n  kind {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nfragment PlannedEvent on PlannedEvent {\n  id\n  category\n  status\n  name\n  start\n  end\n  parameters\n  note\n  reason\n  series\n  offsetDays\n  overdue\n  protocol {\n    id\n    name\n    __typename\n  }\n  setup {\n    id\n    name\n    __typename\n  }\n  assignee {\n    id\n    sub\n    __typename\n  }\n  event {\n    id\n    __typename\n  }\n  afterPlan {\n    id\n    __typename\n  }\n  afterEvent {\n    id\n    __typename\n  }\n  participants {\n    ...PlannedParticipant\n    __typename\n  }\n  __typename\n}'
        name = 'PlannedEvent'
        type = 'PlannedEvent'

class ReadoutMeasure(MikroFetchable, BaseModel):
    """One measure of a readout (or a kind's default): what it reads, on which feature, and how it makes one value"""
    typename: Literal['ReadoutMeasure'] = Field(alias='__typename', default='ReadoutMeasure', exclude=True)
    key: str
    label: str | None = Field(default=None)
    feature: str
    source: ReadoutSource
    source_key: str | None = Field(default=None, alias='sourceKey')
    "The scalars' key (`ais_suite/ais_length`) or the attribute's"
    protocol: ID | None = Field(default=None)
    'Only data recorded by a measurement following it'
    unit: str | None = Field(default=None)
    aggregate: ReadoutAggregate
    path: ReadoutPath | None = Field(default=None)
    "(SCALAR, TABLE) Where its value lies, down from the data measuring its feature; none: about the feature itself, or (TABLE) the rows' table, row by row"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ReadoutMeasure"""
        document = 'fragment ReadoutPath on ReadoutPath {\n  feature\n  protocol\n  steps {\n    app\n    action\n    kinds\n    direct\n    __typename\n  }\n  pick\n  __typename\n}\n\nfragment ReadoutMeasure on ReadoutMeasure {\n  key\n  label\n  feature\n  source\n  sourceKey\n  protocol\n  unit\n  aggregate\n  path {\n    ...ReadoutPath\n    __typename\n  }\n  __typename\n}'
        name = 'ReadoutMeasure'
        type = 'ReadoutMeasure'

class ReadoutRowPlanColumns(BaseModel):
    """One TABLE column in a member's plan: result columns `v{index}` (DOUBLE) and `c{index}` (its text)"""
    typename: Literal['ReadoutPlanColumn'] = Field(alias='__typename', default='ReadoutPlanColumn', exclude=True)
    measure: str
    "The measure's key"
    column: str
    "The table's column"
    factor: float
    '`v * factor` is the value in `unit`'
    unit: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class ReadoutRowPlan(MikroFetchable, BaseModel):
    """What a client runs for a member's TABLE columns: `sql` over the table's Parquet, its URL the one parameter. One result row per row of the table -- `k` its key, then `v{i}`, `c{i}` -- and each is a row of the readout, the member's own values repeated"""
    typename: Literal['ReadoutRowPlan'] = Field(alias='__typename', default='ReadoutRowPlan', exclude=True)
    found: ReadoutCandidate
    store: ID
    "The table's Parquet store, for an access grant"
    sql: str
    columns: tuple[ReadoutRowPlanColumns, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ReadoutRowPlan"""
        document = 'fragment ReadoutCandidate on ReadoutCandidate {\n  id\n  name\n  app\n  version\n  createdAt\n  event {\n    id\n    __typename\n  }\n  trail {\n    kind\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment ReadoutRowPlan on ReadoutRowPlan {\n  found {\n    ...ReadoutCandidate\n    __typename\n  }\n  store\n  sql\n  columns {\n    measure\n    column\n    factor\n    unit\n    __typename\n  }\n  __typename\n}'
        name = 'ReadoutRowPlan'
        type = 'ReadoutRowPlan'

class ReadoutCellPlan(MikroFetchable, BaseModel):
    """What a client runs for one member's TABLE column down its own path: `sql` over the table's Parquet, its URL the one parameter; one result row, `v0` the value (`v0 * factor` in `unit`), `c0` its text, `n` the rows read"""
    typename: Literal['ReadoutCellPlan'] = Field(alias='__typename', default='ReadoutCellPlan', exclude=True)
    found: ReadoutCandidate
    store: ID
    sql: str
    column: str
    factor: float
    unit: str | None = Field(default=None)
    aggregate: ReadoutAggregate
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ReadoutCellPlan"""
        document = 'fragment ReadoutCandidate on ReadoutCandidate {\n  id\n  name\n  app\n  version\n  createdAt\n  event {\n    id\n    __typename\n  }\n  trail {\n    kind\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment ReadoutCellPlan on ReadoutCellPlan {\n  found {\n    ...ReadoutCandidate\n    __typename\n  }\n  store\n  sql\n  column\n  factor\n  unit\n  aggregate\n  __typename\n}'
        name = 'ReadoutCellPlan'
        type = 'ReadoutCellPlan'

class AddedAxisValuePiecesWhere(BaseModel):
    """A slice along a named axis, with optional start, stop and step"""
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    model_config = ConfigDict(frozen=True)

class AddedAxisValuePieces(BaseModel):
    """One part of the dataset, and what a setting was there"""
    typename: Literal['Piece'] = Field(alias='__typename', default='Piece', exclude=True)
    where: tuple[AddedAxisValuePiecesWhere, ...]
    'Which part'
    value: PlainAxisValue
    'What it was there, counted through the part'
    model_config = ConfigDict(frozen=True)

class AddedAxisValueConstantValue(PlainAxisValueConstantValue, BaseModel):
    typename: Literal['ConstantValue'] = Field(alias='__typename', default='ConstantValue', exclude=True)

class AddedAxisValueLinearValue(PlainAxisValueLinearValue, BaseModel):
    typename: Literal['LinearValue'] = Field(alias='__typename', default='LinearValue', exclude=True)

class AddedAxisValueListValue(PlainAxisValueListValue, BaseModel):
    typename: Literal['ListValue'] = Field(alias='__typename', default='ListValue', exclude=True)

class AddedAxisValuePiecesValue(PlainAxisValuePiecesValue, BaseModel):
    typename: Literal['PiecesValue'] = Field(alias='__typename', default='PiecesValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    pieces: tuple[AddedAxisValuePieces, ...]
    'The parts'

class AddedAxisValueLookupValue(PlainAxisValueLookupValue, BaseModel):
    typename: Literal['LookupValue'] = Field(alias='__typename', default='LookupValue', exclude=True)

class AddedAxisValueSumValue(PlainAxisValueSumValue, BaseModel):
    typename: Literal['SumValue'] = Field(alias='__typename', default='SumValue', exclude=True)
AddedAxisValue = AddedAxisValueConstantValue | AddedAxisValueLinearValue | AddedAxisValueListValue | AddedAxisValuePiecesValue | AddedAxisValueLookupValue | AddedAxisValueSumValue
'What a setting was, over the axes'

class PieceAxisValueConstantValue(PlainAxisValueConstantValue, BaseModel):
    typename: Literal['ConstantValue'] = Field(alias='__typename', default='ConstantValue', exclude=True)

class PieceAxisValueLinearValue(PlainAxisValueLinearValue, BaseModel):
    typename: Literal['LinearValue'] = Field(alias='__typename', default='LinearValue', exclude=True)

class PieceAxisValueListValue(PlainAxisValueListValue, BaseModel):
    typename: Literal['ListValue'] = Field(alias='__typename', default='ListValue', exclude=True)

class PieceAxisValuePiecesValue(PlainAxisValuePiecesValue, BaseModel):
    typename: Literal['PiecesValue'] = Field(alias='__typename', default='PiecesValue', exclude=True)

class PieceAxisValueLookupValue(PlainAxisValueLookupValue, BaseModel):
    typename: Literal['LookupValue'] = Field(alias='__typename', default='LookupValue', exclude=True)

class PieceAxisValueSumValue(PlainAxisValueSumValue, BaseModel):
    typename: Literal['SumValue'] = Field(alias='__typename', default='SumValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    values: tuple[AddedAxisValue, ...]
    'What is added'
PieceAxisValue = PieceAxisValueConstantValue | PieceAxisValueLinearValue | PieceAxisValueListValue | PieceAxisValuePiecesValue | PieceAxisValueLookupValue | PieceAxisValueSumValue
'What a setting was, over the axes'

class AxisValuePiecesWhere(BaseModel):
    """A slice along a named axis, with optional start, stop and step"""
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    model_config = ConfigDict(frozen=True)

class AxisValuePieces(BaseModel):
    """One part of the dataset, and what a setting was there"""
    typename: Literal['Piece'] = Field(alias='__typename', default='Piece', exclude=True)
    where: tuple[AxisValuePiecesWhere, ...]
    'Which part'
    value: PieceAxisValue
    'What it was there, counted through the part'
    model_config = ConfigDict(frozen=True)

class AxisValueConstantValue(PlainAxisValueConstantValue, BaseModel):
    typename: Literal['ConstantValue'] = Field(alias='__typename', default='ConstantValue', exclude=True)

class AxisValueLinearValue(PlainAxisValueLinearValue, BaseModel):
    typename: Literal['LinearValue'] = Field(alias='__typename', default='LinearValue', exclude=True)

class AxisValueListValue(PlainAxisValueListValue, BaseModel):
    typename: Literal['ListValue'] = Field(alias='__typename', default='ListValue', exclude=True)

class AxisValuePiecesValue(PlainAxisValuePiecesValue, BaseModel):
    typename: Literal['PiecesValue'] = Field(alias='__typename', default='PiecesValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    pieces: tuple[AxisValuePieces, ...]
    'The parts'

class AxisValueLookupValue(PlainAxisValueLookupValue, BaseModel):
    typename: Literal['LookupValue'] = Field(alias='__typename', default='LookupValue', exclude=True)

class AxisValueSumValue(PlainAxisValueSumValue, BaseModel):
    typename: Literal['SumValue'] = Field(alias='__typename', default='SumValue', exclude=True)
    known_by: KnownBy | None = Field(default=None, alias='knownBy')
    'How it is known, for every part that does not say so itself. Null: nobody said'
    values: tuple[AddedAxisValue, ...]
    'What is added'
AxisValue = AxisValueConstantValue | AxisValueLinearValue | AxisValueListValue | AxisValuePiecesValue | AxisValueLookupValue | AxisValueSumValue
'What a setting was, over the axes'

class File(FileTrait, MikroFetchable, BaseModel):
    """A file in its original format (e.g. a microscopy vendor file), stored in a BigFileStore. Files are the raw bytes that array datasets, table datasets and mesh collections are converted from."""
    __identifier__: ClassVar[Literal['@mikro/file']] = '@mikro/file'
    typename: Literal['File'] = Field(alias='__typename', default='File', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    store: BigFileStore
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for File"""
        document = 'fragment BigFileStore on BigFileStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment File on File {\n  descriptors\n  id\n  name\n  store {\n    ...BigFileStore\n    __typename\n  }\n  __typename\n}'
        name = 'File'
        type = 'File'

class SparseArray(MikroFetchable, BaseModel):
    """One stored layout of a sparse matrix: a store, and which axis its `indptr` indexes. The `DataArray` of this world and deliberately thinner -- two layouts are the same space holding the same values in a different order, so unlike a pyramid level there is no coordinate system and no edge, because there is nothing spatial to state"""
    typename: Literal['SparseArray'] = Field(alias='__typename', default='SparseArray', exclude=True)
    id: ID
    indexed_axis: int = Field(alias='indexedAxis')
    "Which axis of the dataset this layout's `indptr` indexes, as a position in the declared axis order. Selecting one position along it is a single contiguous read; selecting along the other axis is a scan of everything, which is why a dataset that must answer both questions holds two of these"
    indexed_axis_name: str | None = Field(default=None, alias='indexedAxisName')
    "The name of the axis this layout indexes, from the dataset's declared order"
    path: str
    "Where this layout sits inside the store's prefix, e.g. `layouts/csr_matrix`. Open the group at this path, not at the store root"
    store: SparseStore
    'The store holding this layout. Both layouts of one matrix share it -- one matrix is one upload -- so `path` is what says which of them this is. Ask the store for an access grant and read the three arrays directly'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for SparseArray"""
        document = 'fragment SparseStore on SparseStore {\n  id\n  key\n  bucket\n  path\n  spec\n  shape\n  layouts {\n    path\n    encoding\n    encodingVersion\n    indexedAxis\n    indexOrder\n    nnz\n    dtype\n    chunks\n    rangeReadable\n    __typename\n  }\n  __typename\n}\n\nfragment SparseArray on SparseArray {\n  id\n  indexedAxis\n  indexedAxisName\n  path\n  store {\n    ...SparseStore\n    __typename\n  }\n  __typename\n}'
        name = 'SparseArray'
        type = 'SparseArray'

class ImportPlanEntries(BaseModel):
    """One node of a bundle, against what is held here"""
    typename: Literal['ImportPlanEntry'] = Field(alias='__typename', default='ImportPlanEntry', exclude=True)
    digest: str
    'Its digest'
    state: ImportState
    'HELD: a local node has exactly its bytes. NEW: none does. STUB: the bundle names it without disclosing it'
    kind: LineageNodeKind | None = Field(default=None)
    'What it is, unless a stub or a kind unknown here'
    name: str | None = Field(default=None)
    'The name its exporter gave it'
    held: tuple[ID, ...]
    '(HELD) The local node keys holding its bytes: where what was made from it would attach'
    model_config = ConfigDict(frozen=True)

class ImportPlan(MikroFetchable, BaseModel):
    """A bundle checked against the organization's trusted hubs. Nothing is imported"""
    typename: Literal['ImportPlan'] = Field(alias='__typename', default='ImportPlan', exclude=True)
    hub: TrustedHub
    'The trusted hub whose key signed it'
    service: str
    'The service instance that signed it'
    organization: str | None = Field(default=None)
    'The organization it was exported for'
    signer: str
    'The signing key, by thumbprint'
    created_at: str = Field(alias='createdAt')
    'When it says it was signed'
    digest: str
    "The manifest's digest"
    entries: tuple[ImportPlanEntries, ...]
    'Every node it lists, parents first'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ImportPlan"""
        document = 'fragment TrustedHub on TrustedHub {\n  id\n  hub\n  name\n  keys\n  createdAt\n  __typename\n}\n\nfragment ImportPlan on ImportPlan {\n  hub {\n    ...TrustedHub\n    __typename\n  }\n  service\n  organization\n  signer\n  createdAt\n  digest\n  entries {\n    digest\n    state\n    kind\n    name\n    held\n    __typename\n  }\n  __typename\n}'
        name = 'ImportPlan'
        type = 'ImportPlan'

class ColorByOptionTable(HasParquestStoreTrait, TableDatasetLensTrait, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ColorByOptionSparseDataset(SparseDatasetTrait, BaseModel):
    """A sparse matrix over two enumerated axes -- objects on one, features on the other -- stored as anndata-spelled zarr groups. It exists because a colouring names one *column*, so a colourable measurement is a column of a table: right for a few hundred features and impossible for a transcriptome, where a feature stops being a schema fact and becomes a data one. **Each axis is identified exactly once**, by its own `identifiedBy` -- a source whose contents are the ids, or the table whose rows the positions are. Its stores, axes and coordinate system are fixed at creation; a recomputation is a new dataset"""
    __identifier__: ClassVar[Literal['@mikro/sparsedataset']] = '@mikro/sparsedataset'
    typename: Literal['SparseDataset'] = Field(alias='__typename', default='SparseDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class ColorByOptionColumn(BaseModel):
    """One declared column of a table dataset: its name, dtype and role. A COORDINATE column is also an axis of the table's space"""
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    id: ID
    name: str
    dtype: str
    role: ColumnRole
    unit: Unit | None = Field(default=None)
    long_name: str | None = Field(default=None, alias='longName')
    description: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class ColorByOption(MikroFetchable, BaseModel):
    """One column a layer may be coloured or filtered by, and how it is reached. Both pickers read the same options: `colorBys` and `filterBys` turn on the same measure-vs-categorical split, so two lists would be two copies of one answer. Every option returned is one the mutation that publishes the picker accepts -- `createMeshLayer` over a collection, `createLabelLayer` over a lens -- and every column it omits is one that mutation refuses; that invariant is why this exists rather than a client filtering `attributePlans`, which walks a different set"""
    typename: Literal['ColorByOption'] = Field(alias='__typename', default='ColorByOption', exclude=True)
    table: ColorByOptionTable | None = Field(default=None)
    "The table the value is read from. With an empty `joinPath` this is a table the source's ids key directly"
    sparse_dataset: ColorByOptionSparseDataset | None = Field(default=None, alias='sparseDataset')
    '(SPARSE) The matrix one slice of which is read, instead of a table column. Present exactly when `table` and `column` are null -- an option is one or the other, never both'
    axes: tuple[str, ...]
    "(SPARSE) The axes a position is named along -- the ones the matrix identifies itself, never the one the source's ids index. **Name a position along every one of them**: a rank-two matrix has one, a rank-three matrix two, and a lens that pins a different set is refused. **One option per matrix, never per position**: a matrix with 19 059 features has 19 059 of those, and the picker offers the axes while the client picks the positions out of the tables they reference, which it already holds access grants for. Offered when at least one of these axes has a stored layout, which is what makes the read one contiguous slice rather than a scan"
    graph_attribute: str | None = Field(default=None, alias='graphAttribute')
    "(GRAPH, network collections only) A per-node value the collection itself carries: a name its manifest declares -- strahler, degree, depth, component, a writer's own column -- or `radius` when the encoding carries one. Present exactly when `table`, `column` and `sparseDataset` are all null. Pass it back as `colorBys[].attribute` with `kind: GRAPH`; always MEASURE, and the one option kind whose values are per node rather than per object"
    target: GraphTarget | None = Field(default=None)
    "(network collections only) Which row set this option's values belong to. Null is per-object -- every option every other source offers. NODE/EDGE on a graph attribute or on a column of a table whose axes are node-identified (`NETWORK_COLLECTION_NODES`), where it is derived from the table's own shape -- one node axis is per-node, two are per-edge. Informational on the way back in: the mutation re-derives and stamps it, so a caller never sends it on a COLUMN entry"
    column: ColorByOptionColumn | None = Field(default=None)
    'The column holding the value. Its `name` is what `colorBys`/`filterBys` take, and its `role`, `unit` and `dtype` are declared on the table'
    control: ColumnControl
    'Which control this column admits, derived from its role by the same rule the write path enforces: MEASURE takes a colormap and a `min`/`max` range, CATEGORICAL an explicit colour map and a `values` set'
    join_path: tuple[ColumnOptionJoinStep, ...] = Field(alias='joinPath')
    "The `references` hops from the table the source's ids land in to `table`. Empty is the direct case. Pass it back verbatim as `colorBys[].joinPath` to select this option"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ColorByOption"""
        document = 'fragment ColumnOptionJoinStep on ColumnOptionJoinStep {\n  table {\n    id\n    name\n    __typename\n  }\n  column {\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment ColorByOption on ColorByOption {\n  table {\n    id\n    name\n    __typename\n  }\n  sparseDataset {\n    id\n    name\n    __typename\n  }\n  axes\n  graphAttribute\n  target\n  column {\n    id\n    name\n    dtype\n    role\n    unit\n    longName\n    description\n    __typename\n  }\n  control\n  joinPath {\n    ...ColumnOptionJoinStep\n    __typename\n  }\n  __typename\n}'
        name = 'ColorByOption'
        type = 'ColorByOption'

class FilterByOptionTable(HasParquestStoreTrait, TableDatasetLensTrait, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class FilterByOptionSparseDataset(SparseDatasetTrait, BaseModel):
    """A sparse matrix over two enumerated axes -- objects on one, features on the other -- stored as anndata-spelled zarr groups. It exists because a colouring names one *column*, so a colourable measurement is a column of a table: right for a few hundred features and impossible for a transcriptome, where a feature stops being a schema fact and becomes a data one. **Each axis is identified exactly once**, by its own `identifiedBy` -- a source whose contents are the ids, or the table whose rows the positions are. Its stores, axes and coordinate system are fixed at creation; a recomputation is a new dataset"""
    __identifier__: ClassVar[Literal['@mikro/sparsedataset']] = '@mikro/sparsedataset'
    typename: Literal['SparseDataset'] = Field(alias='__typename', default='SparseDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class FilterByOptionColumn(BaseModel):
    """One declared column of a table dataset: its name, dtype and role. A COORDINATE column is also an axis of the table's space"""
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    id: ID
    name: str
    dtype: str
    role: ColumnRole
    unit: Unit | None = Field(default=None)
    long_name: str | None = Field(default=None, alias='longName')
    description: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class FilterByOption(MikroFetchable, BaseModel):
    """One column a layer may be filtered by, and how it is reached. The same set the colour-options query returns, under the name that reads right where a rule is being authored: both pickers turn on the same measure-vs-categorical split, so the candidates are one answer and this is the second way to ask for it. Every option returned is one the mutation that publishes the picker accepts -- `createMeshLayer(filterBys:)` over a collection, `createLabelLayer(render: {filterBys: ...})` over a lens"""
    typename: Literal['FilterByOption'] = Field(alias='__typename', default='FilterByOption', exclude=True)
    table: FilterByOptionTable | None = Field(default=None)
    "The table the value is read from. With an empty `joinPath` this is a table the source's ids key directly"
    sparse_dataset: FilterByOptionSparseDataset | None = Field(default=None, alias='sparseDataset')
    '(SPARSE) The matrix one slice of which is read, instead of a table column. Present exactly when `table` and `column` are null -- an option is one or the other, never both'
    axes: tuple[str, ...]
    "(SPARSE) The axes a position is named along -- the ones the matrix identifies itself, never the one the source's ids index. **Name a position along every one of them**: a rank-two matrix has one, a rank-three matrix two, and a lens that pins a different set is refused. **One option per matrix, never per position**: a matrix with 19 059 features has 19 059 of those, and the picker offers the axes while the client picks the positions out of the tables they reference, which it already holds access grants for. Offered when at least one of these axes has a stored layout, which is what makes the read one contiguous slice rather than a scan"
    graph_attribute: str | None = Field(default=None, alias='graphAttribute')
    '(GRAPH, network collections only) A per-node value the collection itself carries, exactly as on `ColorByOption`. Present exactly when `table`, `column` and `sparseDataset` are all null. Pass it back as `filterBys[].attribute` with `kind: GRAPH`; always MEASURE, so the rule is `min`/`max` bounds, and it hides individual nodes and segments rather than whole objects'
    column: FilterByOptionColumn | None = Field(default=None)
    'The column the rule is written against. Its `name` is what `filterBys` takes, and its `unit` is the unit a `min`/`max` bound is stated in'
    control: ColumnControl
    'Which rule this column admits, derived from its role by the same rule the write path enforces: MEASURE takes a `min`/`max` bound, CATEGORICAL an explicit `values` set. Passing the wrong one is refused at the boundary'
    join_path: tuple[ColumnOptionJoinStep, ...] = Field(alias='joinPath')
    'The `references` hops from the table the ids land in to `table`. Empty is the direct case. Pass it back verbatim as `filterBys[].joinPath` to write a rule against this column'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for FilterByOption"""
        document = 'fragment ColumnOptionJoinStep on ColumnOptionJoinStep {\n  table {\n    id\n    name\n    __typename\n  }\n  column {\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment FilterByOption on FilterByOption {\n  table {\n    id\n    name\n    __typename\n  }\n  sparseDataset {\n    id\n    name\n    __typename\n  }\n  axes\n  graphAttribute\n  column {\n    id\n    name\n    dtype\n    role\n    unit\n    longName\n    description\n    __typename\n  }\n  control\n  joinPath {\n    ...ColumnOptionJoinStep\n    __typename\n  }\n  __typename\n}'
        name = 'FilterByOption'
        type = 'FilterByOption'

class AnnotationCoordinates(BaseModel):
    """A discrete coordinate an annotation is pinned to, e.g. a timepoint or a channel"""
    typename: Literal['Coordinate'] = Field(alias='__typename', default='Coordinate', exclude=True)
    name: str
    "The name of the coordinate, e.g. 't' or 'c'"
    value: int
    'The value along that coordinate'
    model_config = ConfigDict(frozen=True)

class AnnotationIntrinsicBbox(BaseModel):
    """An axis-aligned bounding box, as a min and a max corner"""
    typename: Literal['BoundingBox'] = Field(alias='__typename', default='BoundingBox', exclude=True)
    min: tuple[float, ...]
    'The lower corner, in the coordinate order of the coordinate system'
    max: tuple[float, ...]
    'The upper corner, in the coordinate order of the coordinate system'
    model_config = ConfigDict(frozen=True)

class AnnotationJudgedOnBase(BaseModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    id: ID
    model_config = ConfigDict(frozen=True)

class AnnotationJudgedOnBaseAnnotationLens(AnnotationJudgedOnBase, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class AnnotationJudgedOnBaseArrayLens(AnnotationJudgedOnBase, Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class AnnotationJudgedOnBaseFixtureLens(AnnotationJudgedOnBase, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class AnnotationJudgedOnBaseMeshLens(AnnotationJudgedOnBase, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class AnnotationJudgedOnBaseNetworkLens(AnnotationJudgedOnBase, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class AnnotationJudgedOnBaseSparseLens(AnnotationJudgedOnBase, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class AnnotationJudgedOnBaseTableLens(AnnotationJudgedOnBase, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class AnnotationJudgedOnBaseCatchAll(AnnotationJudgedOnBase, BaseModel):
    """Catch all class for AnnotationJudgedOnBase"""
    typename: str = Field(alias='__typename', exclude=True)

class Annotation(AnnotationTrait, MikroFetchable, BaseModel):
    """A human-drawn shape in an annotation collection's coordinate system. It belongs to the collection, not to a scene: delete the scene and the annotation survives"""
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    index: int | None = Field(default=None)
    "The shape's index in its collection: positive, unique there, never handed out twice. A table keyed by the collection is looked up by it, never by `id`. Null only for a shape no mutation drew"
    name: str
    kind: AnnotationKind
    vectors: tuple[tuple[float, ...], ...]
    coordinates: tuple[AnnotationCoordinates, ...]
    'The discrete coordinates this annotation is pinned to. A coordinate the annotation does not pin is one it spans'
    coordinate_system: CoordinateSystem | None = Field(default=None, alias='coordinateSystem')
    "The coordinate system this annotation's vectors are expressed in: its collection's own system"
    intrinsic_bbox: AnnotationIntrinsicBbox | None = Field(default=None, alias='intrinsicBbox')
    "The annotation's bounding box in the nearest intrinsic space its collection's chain reaches, derived from every corner of its geometry (an affine-transformed box is not a box: min/max alone gives a strictly too-small answer under rotation or shear). Intrinsic, not world: world is scene-owned, and one collection can sit in two scenes under two registrations. **Not always a dataset's pixel grid**: a registration, or a derivation that changes rank, is not something a box can be pushed across -- it says nothing about the axes it does not name, so there is no extent to give them -- and the box then stays in the collection's own drawing space. Boxes compare only within one frame, which is why the spatial filters require a collection or coordinate system alongside"
    stroke_color: tuple[int, ...] | None = Field(default=None, alias='strokeColor')
    'The stroke (outline) color of the geometry, as RGBA'
    fill_color: tuple[int, ...] | None = Field(default=None, alias='fillColor')
    'The fill color of the geometry, as RGBA, or null for no fill'
    stroke_width: float = Field(alias='strokeWidth')
    "The stroke width of the geometry, in the drawing space's units. One number for every direction, so it is a well-defined length only where that space's axes share a scale"
    filled: bool
    'Whether the geometry is filled with fill_color'
    source_ids: tuple[ID, ...] = Field(alias='sourceIds')
    "The ids of the shapes this one was made from, in declared order: `derivedFrom` without the links, cheap enough for every shape of a scene's list. Empty for a shape drawn from nothing. What a viewer reads to tell a refinement from the shape it refines"
    origin: Origin
    'JUDGED: a person drew it, looking at `judgedOn` (and any `derivedFrom` shapes). COMPUTED: a function made it'
    judged_on: tuple[Annotated[AnnotationJudgedOnBaseAnnotationLens | AnnotationJudgedOnBaseArrayLens | AnnotationJudgedOnBaseFixtureLens | AnnotationJudgedOnBaseMeshLens | AnnotationJudgedOnBaseNetworkLens | AnnotationJudgedOnBaseSparseLens | AnnotationJudgedOnBaseTableLens, Field(discriminator='typename')] | AnnotationJudgedOnBaseCatchAll, ...] = Field(alias='judgedOn')
    "(JUDGED shapes) The lenses the person judged the shape on, in declared order: the channels or layers they looked at, e.g. the marker a neurite was traced in. Metadata only: it neither pins the shape (`coordinates`) nor places it (the collection's own edges)"
    collection: AnnotationCollectionRef
    "The collection this annotation belongs to; its vectors are expressed in the collection's own coordinate system"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Annotation"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Annotation on Annotation {\n  descriptors\n  id\n  index\n  name\n  kind\n  vectors\n  coordinates {\n    name\n    value\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  intrinsicBbox {\n    min\n    max\n    __typename\n  }\n  strokeColor\n  fillColor\n  strokeWidth\n  filled\n  sourceIds\n  origin\n  judgedOn {\n    id\n    __typename\n  }\n  collection {\n    ...AnnotationCollectionRef\n    __typename\n  }\n  __typename\n}'
        name = 'Annotation'
        type = 'Annotation'

class ArrayDatasetDataArrays(DataArrayTrait, BaseModel):
    """One level of a dataset's resolution pyramid: a zarr-backed array, with its own voxel-index coordinate system and a stored edge into the dataset's intrinsic space"""
    typename: Literal['DataArray'] = Field(alias='__typename', default='DataArray', exclude=True)
    id: ID
    level: int
    shape: tuple[int, ...]
    chunk_shape: tuple[int, ...] = Field(alias='chunkShape')
    store: ZarrStore
    model_config = ConfigDict(frozen=True)

class ArrayDataset(DatasetTrait, MikroFetchable, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    key: DerivationKey
    'What the app that made it calls this output (`mask`); `root` on a root. See `DerivationKey`'
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    axis_names: tuple[str, ...] = Field(alias='axisNames')
    "The dataset's axis names, in array order. Derived from the axes of its intrinsic coordinate system"
    shape: tuple[int, ...]
    "The dataset's shape: that of its level-0 array"
    multiscale: bool
    'Whether this dataset carries a resolution pyramid. Derived: true when it has more than one level'
    acquisition_start: datetime | None = Field(default=None, alias='acquisitionStart')
    'Derived from the coordinate anchors by core.logic.acquisition.start: The earliest moment its recording or anchors say it was acquired at. Null when no anchor states it, or when they disagree'
    acquisition_end: datetime | None = Field(default=None, alias='acquisitionEnd')
    'Derived from the coordinate anchors by core.logic.acquisition.end: The latest moment its recording or anchors say it was acquired at. Null when no anchor states it, or when they disagree'
    intrinsic_system: CoordinateSystem | None = Field(default=None, alias='intrinsicSystem')
    "The dataset's INTRINSIC coordinate system: its level-0 pixel grid, the space every pyramid level and lens maps into and the space ROIs resolve against. Structural and unit-independent"
    data_arrays: tuple[ArrayDatasetDataArrays, ...] = Field(alias='dataArrays')
    'The multiscale data arrays belonging to this dataset'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ArrayDataset"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayDataset on ArrayDataset {\n  key\n  descriptors\n  id\n  name\n  axisNames\n  shape\n  multiscale\n  acquisitionStart\n  acquisitionEnd\n  intrinsicSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  dataArrays {\n    id\n    level\n    shape\n    chunkShape\n    store {\n      ...ZarrStore\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'ArrayDataset'
        type = 'ArrayDataset'

class ChartLayersBase(BaseModel):
    """A layer drawn in a chart. It carries view state only. A placed layer's position along the chart's axis -- `pathToWorld`, `asAffine`, `alongAxis`, `placement`, `placementValidity`, `placementInvariance` -- is derived from the graph on read and stored nowhere, so refining one registration moves every layer that looks through it. A value layer is placed the same way -- its rows into the chart's world, which says they are the same rows as the others' -- and drawn at the values of the columns it names. The concrete kind says what the layer reads: TraceChartLayer an array, SeriesChartLayer a table's value column, AnnotationChartLayer drawn marks -- along the chart's axis -- and PointsChartLayer and DistributionChartLayer a table's columns, by their values -- the kind says which, and one chart may hold both"""
    model_config = ConfigDict(frozen=True)

class ChartLayersBaseAnnotationChartLayer(ChartLayerAnnotationChartLayer, ChartLayersBase, BaseModel):
    """A layer that draws an annotation collection's marks in a chart. One layer per collection: per-mark styling lives on the annotations themselves"""
    typename: Literal['AnnotationChartLayer'] = Field(alias='__typename', default='AnnotationChartLayer', exclude=True)

class ChartLayersBaseDistributionChartLayer(ChartLayerDistributionChartLayer, ChartLayersBase, BaseModel):
    """A layer that summarises the values of one column of a table lens' rows: a HISTOGRAM (`bins`) or a BOX, over every row or once per value of `groupColumn` -- a condition, a cluster, a long-form channel. The rows are placed in the chart's world; their values are the horizontal axis. Example: the `area` of nuclei, one histogram per `condition`"""
    typename: Literal['DistributionChartLayer'] = Field(alias='__typename', default='DistributionChartLayer', exclude=True)

class ChartLayersBasePointsChartLayer(ChartLayerPointsChartLayer, ChartLayersBase, BaseModel):
    """A layer that draws a table lens' rows at the values of its columns: each row a point at (`xColumn`, `yColumn`), and at `zColumn` too for depth -- a scatter. The rows are placed in the chart's world -- whose rows -- and drawn at their values: the position is the measurement, read from the row. A row with a null in a named column is not drawn. MARKERS, or a LINE through the rows sorted along x. Example: nuclei at (`area`, `volume`), through a lens that keeps `area >= 50`"""
    typename: Literal['PointsChartLayer'] = Field(alias='__typename', default='PointsChartLayer', exclude=True)

class ChartLayersBaseSeriesChartLayer(ChartLayerSeriesChartLayer, ChartLayersBase, BaseModel):
    """A layer that reads one numeric column of a table against a coordinate column. The value column is the layer's; the coordinate column is the graph's -- whichever of the table's coordinate columns its registration lays along the chart's axis"""
    typename: Literal['SeriesChartLayer'] = Field(alias='__typename', default='SeriesChartLayer', exclude=True)

class ChartLayersBaseTraceChartLayer(ChartLayerTraceChartLayer, ChartLayersBase, BaseModel):
    """A layer that reads an array along one axis. Its lens leaves one metric axis free -- `alongAxis`, laid along the chart -- and optionally one enumerating axis, `seriesAxis`, drawn as one line per position. Whether it is drawn as a line, markers, both or steps is `mark`"""
    typename: Literal['TraceChartLayer'] = Field(alias='__typename', default='TraceChartLayer', exclude=True)

class ChartLayersBaseCatchAll(ChartLayerCatch, ChartLayersBase, BaseModel):
    """Catch all class for ChartLayersBase"""
    typename: str = Field(alias='__typename', exclude=True)

class Chart(ChartTrait, MikroFetchable, BaseModel):
    """A composition that shows **how much**: values drawn as position. The counterpart of a scene, which shows **where**: in a scene every screen axis is a world axis, data is placed by the graph's edges and values are drawn as appearance (a colour, a size); in a chart at most one axis is drawn from the world and every other position is a value. Every chart has a world -- the domain its layers' rows live in -- and every layer is placed into it. An **AXIS** chart draws its world, one metric axis with a unit, and lays TRACE, SERIES and ANNOTATION layers along it: a timelapse's intensity against `t`. A **VALUES** chart does not draw its world, which says whose rows -- a table's space, usually its INDEX axis -- and its POINTS and DISTRIBUTION layers draw those rows at the values of the columns they name: nuclei at `area` against `volume`, a histogram of `area` per `condition`. Two layers in one VALUES world are about the same rows (a table and the PCA derived from it). The same table lens may be drawn as a scene, at its `(y, x)` coloured by `area`, and as a chart at `(area, volume)`. A chart names data through lenses and owns none of it; if rotating its view would mix units, it is a chart, and if it would not, a scene"""
    __identifier__: ClassVar[Literal['@mikro/chart']] = '@mikro/chart'
    typename: Literal['Chart'] = Field(alias='__typename', default='Chart', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    description: str | None = Field(default=None)
    layout: ChartLayout
    'How the layers share the screen, remembered with the chart: STACKED (one row or panel each), SHARED (overlaid where they read their axes alike) or OVERLAY (every along-axis layer in one plot)'
    axis: Axis | None = Field(default=None)
    "The one measured axis this chart's along-axis layers (TRACE, SERIES, ANNOTATION) are laid along: its name, its type and its unit -- the world's only axis, repeated so a client need not unwrap a list of one. Null when the world is not one measured axis, and then only value layers can be drawn here. A renderer reads it to know whether an axis panel exists before any layer does"
    world_coordinate_system: CoordinateSystem = Field(alias='worldCoordinateSystem')
    "The domain this chart's layers live in: one measured axis its along-axis layers are laid along (`axis`), the space whose rows its value layers draw (a table's), or both at once (a table framed by `t`). Never owned by the chart: several charts can share it, it outlives each of them, and deleting a chart never deletes it. Ask it for `placedSystems` to learn what could be drawn here"
    layers: tuple[Annotated[ChartLayersBaseAnnotationChartLayer | ChartLayersBaseDistributionChartLayer | ChartLayersBasePointsChartLayer | ChartLayersBaseSeriesChartLayer | ChartLayersBaseTraceChartLayer, Field(discriminator='typename')] | ChartLayersBaseCatchAll, ...]
    'The layers drawn in this chart, back to front (a heterogeneous list of layer kinds)'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Chart"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Chart on Chart {\n  descriptors\n  id\n  name\n  description\n  layout\n  axis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  layers {\n    ...ChartLayer\n    __typename\n  }\n  __typename\n}'
        name = 'Chart'
        type = 'Chart'

class GridGridLayersBase(BaseModel):
    """A layer drawn in a grid: a lens placed in the grid's world, covering its rows and columns, each cell coloured by a value. It carries view state only; where its data sits (`asAffine`, `placement`) is derived from the graph on read. The concrete kind says what it reads: HeatmapGridLayer an array or a sparse matrix, CellsGridLayer a table's rows"""
    model_config = ConfigDict(frozen=True)

class GridGridLayersBaseCellsGridLayer(GridLayerCellsGridLayer, GridGridLayersBase, BaseModel):
    """A layer that draws a table's rows as cells: each row at its position along the grid's axes (the table's frame), coloured by the value of `valueColumn`. Example: a long-form `(cell, c, mean)` table, cells against channels coloured by `mean`; a plate's `(row, column)` wells coloured by a readout"""
    typename: Literal['CellsGridLayer'] = Field(alias='__typename', default='CellsGridLayer', exclude=True)

class GridGridLayersBaseHeatmapGridLayer(GridLayerHeatmapGridLayer, GridGridLayersBase, BaseModel):
    """A layer that draws an array or a sparse matrix as a heatmap: its lens leaves free exactly the grid's axes, and each position is a cell coloured by the value there. Example: a sparse matrix of genes against cells, read through its whole lens"""
    typename: Literal['HeatmapGridLayer'] = Field(alias='__typename', default='HeatmapGridLayer', exclude=True)

class GridGridLayersBaseCatchAll(GridLayerCatch, GridGridLayersBase, BaseModel):
    """Catch all class for GridGridLayersBase"""
    typename: str = Field(alias='__typename', exclude=True)

class Grid(GridTrait, MikroFetchable, BaseModel):
    """A composition that shows **which**: its rows and columns are the members of its world's one or two enumerating axes (INDEX, CHANNEL, CATEGORY), in order and with no distance between them, and a value is drawn as a cell's colour. Beside a scene, which shows *where* (screen axes a place), and a chart, which shows *how much* (values as position): row 3 of a grid comes after row 2, it is not one unit from it. Examples: a sparse matrix of genes against cells as a heatmap; a long-form table's mean per cell and channel; a plate's wells. It adopts its world -- the space whose members it lays out -- names data through lenses and owns none of it"""
    __identifier__: ClassVar[Literal['@mikro/grid']] = '@mikro/grid'
    typename: Literal['Grid'] = Field(alias='__typename', default='Grid', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    description: str | None = Field(default=None)
    row_axis: Axis = Field(alias='rowAxis')
    "The axis whose members are the rows: the world's first axis"
    column_axis: Axis | None = Field(default=None, alias='columnAxis')
    "The axis whose members are the columns: the world's second axis. Null for a grid of one axis, a single column of rows"
    world_coordinate_system: CoordinateSystem = Field(alias='worldCoordinateSystem')
    'The space whose members this grid lays out: one or two enumerating axes, rows then columns. Never owned by the grid: several compositions can share it, and deleting a grid never deletes it'
    grid_layers: tuple[Annotated[GridGridLayersBaseCellsGridLayer | GridGridLayersBaseHeatmapGridLayer, Field(discriminator='typename')] | GridGridLayersBaseCatchAll, ...] = Field(alias='gridLayers')
    'The layers drawn in this grid, back to front (a heterogeneous list of layer kinds)'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Grid"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment GridLayer on GridLayer {\n  id\n  kind\n  name\n  grid {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  colormap\n  min\n  max\n  placement\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    __typename\n  }\n  ... on HeatmapGridLayer {\n    heatmapLens: lens {\n      id\n      name\n    }\n  }\n  ... on CellsGridLayer {\n    cellsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    cellsTable: tableDataset {\n      id\n      name\n    }\n    valueColumn\n    valueUnit\n  }\n  __typename\n}\n\nfragment Grid on Grid {\n  descriptors\n  id\n  name\n  description\n  rowAxis {\n    ...Axis\n    __typename\n  }\n  columnAxis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  gridLayers: layers {\n    ...GridLayer\n    __typename\n  }\n  __typename\n}'
        name = 'Grid'
        type = 'Grid'

class ArrayLensDatasetDataArrays(DataArrayTrait, BaseModel):
    """One level of a dataset's resolution pyramid: a zarr-backed array, with its own voxel-index coordinate system and a stored edge into the dataset's intrinsic space"""
    typename: Literal['DataArray'] = Field(alias='__typename', default='DataArray', exclude=True)
    id: ID
    level: int
    store: ZarrStore
    model_config = ConfigDict(frozen=True)

class ArrayLensDataset(DatasetTrait, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    axis_names: tuple[str, ...] = Field(alias='axisNames')
    "The dataset's axis names, in array order. Derived from the axes of its intrinsic coordinate system"
    data_arrays: tuple[ArrayLensDatasetDataArrays, ...] = Field(alias='dataArrays')
    'The multiscale data arrays belonging to this dataset'
    model_config = ConfigDict(frozen=True)

class ArrayLensVoxelSize(BaseModel):
    """How far one step along a lens axis reaches in a physical space: the voxel size along that axis"""
    typename: Literal['AxisVoxelSize'] = Field(alias='__typename', default='AxisVoxelSize', exclude=True)
    axis: str
    'The lens axis'
    size: float
    "How far one step along it reaches, in `unit`. A stepped lens' step is its own: `step: 2` reaches twice its dataset's voxel"
    unit: str
    'The unit of `size`: the unit of the physical axis it mostly lands on'
    type: AxisType
    "That physical axis' kind. A calibration scales a time step or a spectral bin as well; a voxel's spatial size is the SPACE entries"
    model_config = ConfigDict(frozen=True)

class ArrayLens(Lensable, MikroFetchable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    label: str
    'What to call this lens in a list on one line, never empty: its `title`, its `origin` when the title is not already it, and its `detail` (`GFP · cells.zarr · y[0:32]`); a whole lens is called by its container. The title comes first because a row is cut at its end. A reader that lays the parts out itself asks for them instead'
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    dataset: ArrayLensDataset
    shape: tuple[int, ...]
    "The shape this lens' slices cut out of its dataset"
    axis_names: tuple[str, ...] = Field(alias='axisNames')
    "The lens' axis names, in array order. A selection never drops or reorders an axis"
    voxel_size: tuple[ArrayLensVoxelSize, ...] = Field(alias='voxelSize')
    "This lens' voxel size: how far one step along each of its axes reaches, read along the edges to the first space with units. The `canonical` one of `voxelSizes` -- decided by the edges' validity, so a person's calibration outranks the pixel size a converter read from the file. Empty when the lens reaches no physical space, or none by a sane route. Every axis the route scales is listed (a time step too); a voxel's spatial size is the SPACE entries. Never raises, so it is the form to put in a fragment"
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    "The coordinate system the lens' selection is expressed in. A sliced array lens owns one (the space its slices cut out, with the derived edge recording the shift); every other lens selects within its container's own space and resolves to it"
    slices: tuple[Slice, ...]
    'The slices, in the one normalized spelling: dataset axis order, explicit ints, a step always present. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ArrayLens"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Slice on Slice {\n  axis\n  start\n  stop\n  step\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayLens on ArrayLens {\n  descriptors\n  id\n  name\n  label\n  kind\n  dataset {\n    id\n    axisNames\n    dataArrays {\n      id\n      level\n      store {\n        ...ZarrStore\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  shape\n  axisNames\n  voxelSize {\n    axis\n    size\n    unit\n    type\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  slices {\n    ...Slice\n    __typename\n  }\n  __typename\n}'
        name = 'ArrayLens'
        type = 'ArrayLens'

class ScaleRelativeScale(BaseModel):
    """How much one step along an axis spans, measured against another grid's steps"""
    typename: Literal['AxisScaleFactor'] = Field(alias='__typename', default='AxisScaleFactor', exclude=True)
    axis: str
    'The axis, by name'
    factor: float
    'How many steps of the other grid one step along this axis spans'
    model_config = ConfigDict(frozen=True)

class Scale(DataArrayTrait, MikroFetchable, BaseModel):
    """One level of a dataset's resolution pyramid: a zarr-backed array, with its own voxel-index coordinate system and a stored edge into the dataset's intrinsic space"""
    typename: Literal['DataArray'] = Field(alias='__typename', default='DataArray', exclude=True)
    id: ID
    level: int
    shape: tuple[int, ...]
    chunk_shape: tuple[int, ...] = Field(alias='chunkShape')
    scale_method: ScaleMethod | None = Field(default=None, alias='scaleMethod')
    "How this level's voxels were computed from the level above it. Null for level 0, which was downsampled from nothing, and null for a level whose writer did not say. Over a dataset whose values are object ids only NEAREST and MODE are honest -- see `ArrayDataset.pyramidIsLabelCompliant`"
    store: ZarrStore
    relative_scale: tuple[ScaleRelativeScale, ...] | None = Field(default=None, alias='relativeScale')
    'How many level-0 voxels one voxel of this level spans, per axis of this level, read off `toParent`: 4.0 on y and x for a level downsampled by four, 1.0 on an axis it keeps. Every 1.0 for level 0. Null when the edge does not condense into an affine map, which a stored level edge always does'
    coordinate_system: CoordinateSystem | None = Field(default=None, alias='coordinateSystem')
    "The coordinate system this level's voxels live in. Level 0 owns none: the dataset's INTRINSIC system IS the level-0 pixel grid, so this resolves to it. Higher levels own an ARRAY (voxel index) system"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Scale"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Scale on DataArray {\n  id\n  level\n  shape\n  chunkShape\n  scaleMethod\n  store {\n    ...ZarrStore\n    __typename\n  }\n  relativeScale {\n    axis\n    factor\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}'
        name = 'Scale'
        type = 'DataArray'

class Scene(SceneTrait, MikroFetchable, BaseModel):
    """A composition that shows **where**: every screen axis is an axis of its world -- a place, with a time or space axis -- and each layer is placed there by the graph's edges, so refining a registration moves what is drawn. Values are drawn as appearance: an image's intensity as colour, a table's `area` as the colour or size of its points. The counterpart of a chart, which shows *how much*: there values are drawn as position. The same table lens may be drawn both ways -- nuclei at their `(y, x)` on the image here, at `(area, volume)` in a VALUES chart. If rotating the view makes sense, it is a scene. The scene carries no units of its own -- they are per-axis, on the axes of its world system"""
    __identifier__: ClassVar[Literal['@mikro/scene']] = '@mikro/scene'
    typename: Literal['Scene'] = Field(alias='__typename', default='Scene', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    name: str
    id: ID
    preferred_view: PreferredView = Field(alias='preferredView')
    'How a viewer should open this scene: flat, volumetric, or its own choice. A preference, not a constraint -- nothing server-side reads it, and a viewer that cannot render volumes is not wrong to show the slice view'
    background_color: tuple[float, ...] | None = Field(default=None, alias='backgroundColor')
    'The viewer background, as RGBA. Null lets the viewer use its own'
    world_coordinate_system: CoordinateSystem = Field(alias='worldCoordinateSystem')
    'The shared space this scene composes its layers over. Never owned by the scene: many scenes can share it, it outlives each of them, and deleting a scene never deletes it'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Scene"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}'
        name = 'Scene'
        type = 'Scene'

class TransformationSelector(BaseModel):
    """Where along one axis a transformation applies"""
    typename: Literal['Selector'] = Field(alias='__typename', default='Selector', exclude=True)
    axis: str
    'The axis of the input system this edge is scoped to'
    index: int
    'The position along that axis at which this map holds'
    model_config = ConfigDict(frozen=True)

class TransformationRegion(BaseModel):
    """The boundary an edge holds inside"""
    typename: Literal['EdgeRegion'] = Field(alias='__typename', default='EdgeRegion', exclude=True)
    annotation: ID | None = Field(default=None)
    'The area annotation bounding the edge'
    mask: ID | None = Field(default=None)
    'The label mask bounding the edge'
    label: int | None = Field(default=None)
    'With `mask`: the label whose pixels the edge holds on'
    model_config = ConfigDict(frozen=True)

class TransformationSteps(BaseModel):
    """One step of a SEQUENCE transformation: a kind and its parameters, in the axis order of the sequence's input. A step is not an edge -- it has no endpoints, no id and no history of its own -- so it is read here and refined nowhere: the sequence is the ingest's statement of a crop or a pyramid level, derived from the data's own shapes"""
    typename: Literal['TransformationStep'] = Field(alias='__typename', default='TransformationStep', exclude=True)
    kind: TransformKind
    'The kind of this step, which fixes which of the parameters below is read'
    scale: tuple[float, ...]
    "(SCALE) The per-axis factors, in the axis order of the sequence's input; empty on any other kind"
    translation: tuple[float, ...]
    "(TRANSLATION) The per-axis offsets, in the axis order of the sequence's input; empty on any other kind"
    affine: tuple[tuple[float, ...], ...]
    '(AFFINE / ROTATION) The matrix, M x (N+1), rows outermost; empty on any other kind'
    reason: str | None = Field(default=None)
    '(UNMAPPABLE) Why nothing corresponds, if the author said'
    model_config = ConfigDict(frozen=True)

class TransformationBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    id: ID
    kind: TransformKind
    name: str | None = Field(default=None)
    version: int
    "How many times this edge has been written, counting the row that created it -- so a new edge reads 1. Only comparison is meaningful: this and the edge's `id` together are the cache key for anything derived from the edge, and a change means refetch. It counts the same provenance rows `provenanceEntries` lists, so the audit trail and the token cannot disagree; a rename moves it too, which errs towards refetching something that did not change rather than trusting something that did"
    frame_relation: FrameRelation | None = Field(default=None, alias='frameRelation')
    "Who this edge keeps, from the owners of its two ends (a specimen at a time, a setup, an atlas): WITHIN one owner, MOUNTING, NORMALIZING, CROSSWALK, or ACROSS two specimens. An end with no owner (a grid, a lens) sits in the other's frame, so placements and derivations are WITHIN. Null for a key. Stored: set on save and when an end's owner changes"
    validity: PlacementValidity
    "How much this map is actually known: VALIDATED for a map the server derived (or one someone checked), INFERRED for numbers read from metadata, MANUAL for an authored registration, UNKNOWN for one its author marked as a guess. A layer's validity is the weakest edge on its path to world"
    selector: TransformationSelector | None = Field(default=None)
    'Where along one axis this edge applies, or null for an edge that holds everywhere -- which is almost every edge. A per-channel correction is scoped to {axis: "c", index: 2}; several such edges over one axis are one piecewise map. A path query crosses a scoped edge only when it fixes that coordinate with `at`'
    region: TransformationRegion | None = Field(default=None)
    'Where in the input system this edge holds, or null when it is not bounded by a region: an area annotation, or one label of a mask. A path query crosses a bounded edge only when it stands inside with `within`'
    input: CoordinateSystem
    'The system this edge maps from'
    output: CoordinateSystem
    'The system this edge maps to'

class TransformationCatch(TransformationBase):
    """Catch all class for TransformationBase"""
    typename: str = Field(alias='__typename', exclude=True)
    'A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters'
    id: ID
    kind: TransformKind
    name: str | None = Field(default=None)
    version: int
    "How many times this edge has been written, counting the row that created it -- so a new edge reads 1. Only comparison is meaningful: this and the edge's `id` together are the cache key for anything derived from the edge, and a change means refetch. It counts the same provenance rows `provenanceEntries` lists, so the audit trail and the token cannot disagree; a rename moves it too, which errs towards refetching something that did not change rather than trusting something that did"
    frame_relation: FrameRelation | None = Field(default=None, alias='frameRelation')
    "Who this edge keeps, from the owners of its two ends (a specimen at a time, a setup, an atlas): WITHIN one owner, MOUNTING, NORMALIZING, CROSSWALK, or ACROSS two specimens. An end with no owner (a grid, a lens) sits in the other's frame, so placements and derivations are WITHIN. Null for a key. Stored: set on save and when an end's owner changes"
    validity: PlacementValidity
    "How much this map is actually known: VALIDATED for a map the server derived (or one someone checked), INFERRED for numbers read from metadata, MANUAL for an authored registration, UNKNOWN for one its author marked as a guess. A layer's validity is the weakest edge on its path to world"
    selector: TransformationSelector | None = Field(default=None)
    'Where along one axis this edge applies, or null for an edge that holds everywhere -- which is almost every edge. A per-channel correction is scoped to {axis: "c", index: 2}; several such edges over one axis are one piecewise map. A path query crosses a scoped edge only when it fixes that coordinate with `at`'
    region: TransformationRegion | None = Field(default=None)
    'Where in the input system this edge holds, or null when it is not bounded by a region: an area annotation, or one label of a mask. A path query crosses a bounded edge only when it stands inside with `within`'
    input: CoordinateSystem
    'The system this edge maps from'
    output: CoordinateSystem
    'The system this edge maps to'

class TransformationAffineTransformation(TransformationBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)
    affine: tuple[tuple[float, ...], ...]
    'The affine matrix, M x (N+1), rows outermost. The last column is the translation'

class TransformationByDimensionTransformation(TransformationBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)
    input_axes: tuple[str, ...] = Field(alias='inputAxes')
    "The names of the input axes this edge's parameters are ordered by. `scale`, `translation` and the columns of `affine` follow this order -- which is the input system's axis order, NOT the reading layer's axis names, and the two differ often enough that indexing the arrays against them silently misplaces them. A BY_DIMENSION's are its parts' input axes, in part order; an axis it does not name is one it says nothing about"
    output_axes: tuple[str, ...] = Field(alias='outputAxes')
    "The names of the output axes this edge produces. A BY_DIMENSION's are its parts' output axes, in part order: placing a (c,y,x) dataset into a (t,z,y,x) world names y and x, and says nothing about t and z"
    parts: tuple[TransformationPart, ...]
    'The parts, in order: each maps its own axes by one kind'

class TransformationIdentityTransformation(TransformationBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class TransformationMapAxisTransformation(TransformationBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)
    input_axes: tuple[str, ...] = Field(alias='inputAxes')
    'The names of the input axes, positionally matched to `outputAxes`'
    output_axes: tuple[str, ...] = Field(alias='outputAxes')
    'The names of the output axes, positionally matched to `inputAxes`'

class TransformationRotationTransformation(TransformationBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)
    affine: tuple[tuple[float, ...], ...]
    'The rotation matrix'

class TransformationScaleTransformation(TransformationBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)
    scale: tuple[float, ...]
    "The per-axis scale factors, in the axis order of the input system, expressed in the units of the output system's axes (dimensionless between pixel systems, e.g. within a pyramid). Absolute, not relative to another level"

class TransformationSequenceTransformation(TransformationBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)
    steps: tuple[TransformationSteps, ...]
    "The steps, applied first to last, each in the axis order of this edge's input. Composing them is composing the edge"

class TransformationTranslationTransformation(TransformationBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)
    translation: tuple[float, ...]
    'The per-axis offsets, in the axis order of the input system'

class TransformationUnmappableTransformation(TransformationBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class EntityPartOf(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class EntitySample(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class EntitySubject(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class Entity(MikroFetchable, BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    reference: str | None = Field(default=None)
    'Withheld while blind'
    kind: EntityKind
    part_of: EntityPartOf | None = Field(default=None, alias='partOf')
    'The one thing this is part of'
    sample: EntitySample | None = Field(default=None)
    'The nearest thing it is part of that is a SPECIMEN: the slice a cell lies in; null when none'
    subject: EntitySubject | None = Field(default=None)
    'The outermost thing it is part of: the animal a slice was cut from; null when none'
    attributes: Any
    'Its values of what its kind declares; those you are blind to left out'
    withheld_attributes: tuple[str, ...] = Field(alias='withheldAttributes')
    'The attributes you are blind to: kept from you by a project it is in'
    created_at: datetime = Field(alias='createdAt')
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Entity"""
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment EntityKind on EntityKind {\n  descriptors\n  id\n  key\n  label\n  description\n  category\n  measurable\n  binds {\n    id\n    key\n    __typename\n  }\n  bears {\n    id\n    key\n    __typename\n  }\n  smiles\n  symbol {\n    hash\n    __typename\n  }\n  identifiers {\n    source\n    accession\n    url\n    __typename\n  }\n  fluoresces\n  stains\n  behaviours {\n    id\n    type\n    target {\n      id\n      key\n      __typename\n    }\n    excitation\n    emission\n    absorbance\n    stainVector\n    offer {\n      vendor\n      catalogNumber\n      packSize\n      url\n      __typename\n    }\n    __typename\n  }\n  attributes {\n    ...Parameter\n    __typename\n  }\n  __typename\n}\n\nfragment Entity on Entity {\n  descriptors\n  id\n  name\n  reference\n  kind {\n    ...EntityKind\n    __typename\n  }\n  partOf {\n    id\n    name\n    __typename\n  }\n  sample {\n    id\n    name\n    __typename\n  }\n  subject {\n    id\n    name\n    __typename\n  }\n  attributes\n  withheldAttributes\n  createdAt\n  __typename\n}'
        name = 'Entity'
        type = 'Entity'

class LightPathIdentifiers(BaseModel):
    """Names a part: `app` is held to `value` being unique within `scope`"""
    typename: Literal['PartIdentifier'] = Field(alias='__typename', default='PartIdentifier', exclude=True)
    app: str
    'The app whose name it is'
    scope: PartScope
    'How much `value` names'
    value: str
    'The serial number, article number or design name'
    model_config = ConfigDict(frozen=True)

class LightPathElementsSlots(BaseModel):
    """One slot of a turret, wheel or slider"""
    typename: Literal['ChangerSlot'] = Field(alias='__typename', default='ChangerSlot', exclude=True)
    name: str
    'What the machine calls it'
    holds: PathPiece | None = Field(default=None)
    'What is in it; null for an empty slot'
    model_config = ConfigDict(frozen=True)

class LightPathElements(PathPiece, BaseModel):
    """One thing the light met"""
    typename: Literal['LightPathElement'] = Field(alias='__typename', default='LightPathElement', exclude=True)
    slot: str | None = Field(default=None)
    '(CHANGER) The slot it was at'
    slots: tuple[LightPathElementsSlots, ...] | None = Field(default=None)
    '(CHANGER) Every slot the dataset used, in `Recording.lightPath`. Null at a position: `slot` and `active` say which'
    empty: bool
    '(CHANGER) The slot was empty'
    active: PathPiece | None = Field(default=None)
    '(CHANGER) What that slot had in the beam'
    holds: PathPiece | None = Field(default=None)
    '(STAGE) The sample on it'
    model_config = ConfigDict(frozen=True)

class LightPathEdges(BaseModel):
    """Light going from one element of the path to the next"""
    typename: Literal['LightPathEdge'] = Field(alias='__typename', default='LightPathEdge', exclude=True)
    source: ID
    'Where it came from'
    target: ID
    'Where it went'
    roles: tuple[LightRole, ...]
    'What this light is for'
    photons: int | None = Field(default=None)
    'How many photons the sample absorbs at once: 2 for two-photon'
    via: PathVia | None = Field(default=None)
    'How it left the source'
    distance: Length | None = Field(default=None)
    'How far'
    focused: bool
    'As far as focusing put it'
    medium: str | None = Field(default=None)
    'What it went through'
    field: Length | None = Field(default=None)
    'How wide it lights the sample'
    thickness: Length | None = Field(default=None)
    'How thick a sheet it lights the sample with'
    incidence: Angle | None = Field(default=None)
    'At what angle to the optical axis it arrived, in `medium`'
    model_config = ConfigDict(frozen=True)

class LightPathStated(BaseModel):
    """A value the machine stated and the path can be calculated to"""
    typename: Literal['StatedValue'] = Field(alias='__typename', default='StatedValue', exclude=True)
    kind: StatedKind
    'What is stated, and which fields are read: PIXEL_SIZE detector/x/y; PINHOLE_AIRY pinhole/airy/wavelength'
    trust: StatedTrust
    'Whether it wins over the calculated value'
    basis: StatedBasis | None = Field(default=None)
    'How the machine came by it; null when unknown'
    detector: ID | None = Field(default=None)
    'The detector whose pixel it is'
    x: Length | None = Field(default=None)
    'The pixel along x, at the sample'
    y: Length | None = Field(default=None)
    'The pixel along y; null when square'
    pinhole: ID | None = Field(default=None)
    'The pinhole'
    airy: float | None = Field(default=None)
    'Its diameter in Airy units'
    wavelength: Length | None = Field(default=None)
    'The wavelength those Airy units are for'
    model_config = ConfigDict(frozen=True)

class LightPath(MikroFetchable, BaseModel):
    """What the light of an image went through, and how each piece was set"""
    typename: Literal['LightPath'] = Field(alias='__typename', default='LightPath', exclude=True)
    identifiers: tuple[LightPathIdentifiers, ...]
    'Which microscope: its serial, its design'
    elements: tuple[LightPathElements, ...]
    'What the light met'
    edges: tuple[LightPathEdges, ...]
    'Which way it went'
    stated: tuple[LightPathStated, ...]
    'What the machine said it comes to'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for LightPath"""
        document = 'fragment ElementConfig on ElementConfig {\n  wavelength\n  power\n  intensity\n  repetitionRate\n  pulseWidth\n  pulseDelay\n  band {\n    min\n    max\n    __typename\n  }\n  transmission\n  mode\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  gate {\n    delay\n    width\n    __typename\n  }\n  deadTime\n  timeResolution\n  zoom\n  dwellTime\n  averaging\n  bidirectional\n  focus\n  correctionCollar\n  iris\n  diameter\n  innerDiameter\n  angle\n  period\n  phase\n  frequency\n  position {\n    x\n    y\n    z\n    __typename\n  }\n  temperature\n  humidity\n  co2\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment Nominal on Nominal {\n  wavelength\n  bandwidth\n  tunable {\n    min\n    max\n    __typename\n  }\n  lampType\n  focalLength\n  numericalAperture\n  magnification\n  designTubeLength\n  immersion\n  workingDistance\n  bands {\n    min\n    max\n    __typename\n  }\n  reflects\n  pixelSize\n  width\n  height\n  retardance\n  vortexCharge\n  lineSpacing\n  freeSpectralRange\n  elements\n  modes\n  __typename\n}\n\nfragment PathPiece on LightPathElement {\n  id\n  kind\n  subkind\n  label\n  behaviour\n  customKind\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  nominal {\n    ...Nominal\n    __typename\n  }\n  config {\n    ...ElementConfig\n    __typename\n  }\n  __typename\n}\n\nfragment LightPath on LightPath {\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  elements {\n    ...PathPiece\n    slot\n    slots {\n      name\n      holds {\n        ...PathPiece\n        __typename\n      }\n      __typename\n    }\n    empty\n    active {\n      ...PathPiece\n      __typename\n    }\n    holds {\n      ...PathPiece\n      __typename\n    }\n    __typename\n  }\n  edges {\n    source\n    target\n    roles\n    photons\n    via\n    distance\n    focused\n    medium\n    field\n    thickness\n    incidence\n    __typename\n  }\n  stated {\n    kind\n    trust\n    basis\n    detector\n    x\n    y\n    pinhole\n    airy\n    wavelength\n    __typename\n  }\n  __typename\n}'
        name = 'LightPath'
        type = 'LightPath'

class ReadoutPageReadout(BaseModel):
    """One version of a project's readout: its rows (a slot's members) and its measures. Values are read, never stored"""
    typename: Literal['ProjectReadout'] = Field(alias='__typename', default='ProjectReadout', exclude=True)
    id: ID
    version: int
    slot: str | None = Field(default=None)
    measures: tuple[ReadoutMeasure, ...]
    path: ReadoutPath | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class ReadoutPageRowsEntityKind(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ReadoutPageRowsEntity(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    kind: ReadoutPageRowsEntityKind
    model_config = ConfigDict(frozen=True)

class ReadoutPageRowsCells(BaseModel):
    """One measure's value for one row, with what is wrong with it"""
    typename: Literal['ReadoutCell'] = Field(alias='__typename', default='ReadoutCell', exclude=True)
    measure: str
    "The measure's key"
    value: float | None = Field(default=None)
    'Its number, in `unit`'
    unit: str | None = Field(default=None)
    code: str | None = Field(default=None)
    'Its code, where it is one'
    count: int
    'How many values were found'
    warnings: tuple[str, ...]
    'Why it has no value or one to doubt: several where it takes one, a unit that does not convert, outside the plausible range'
    plan: ReadoutCellPlan | None = Field(default=None)
    '(A TABLE column down its own path) What the client runs for its value'
    model_config = ConfigDict(frozen=True)

class ReadoutPageRows(BaseModel):
    """One member of a readout and its values; a TABLE cell stays empty until the client runs the row's plan"""
    typename: Literal['ReadoutRow'] = Field(alias='__typename', default='ReadoutRow', exclude=True)
    entity: ReadoutPageRowsEntity
    groups: tuple[str, ...]
    'The groups it fell in'
    cells: tuple[ReadoutPageRowsCells, ...]
    plan: ReadoutRowPlan | None = Field(default=None)
    '(A path) What the client runs for the TABLE columns'
    candidates: tuple[ReadoutCandidate, ...]
    '(A path) Every table its path ends at, oldest first, the planned one included'
    warnings: tuple[str, ...]
    '(A path) Why it reads no table, or one to doubt'
    model_config = ConfigDict(frozen=True)

class ReadoutPage(MikroFetchable, BaseModel):
    """A project's readout read now: one row per member, one cell per measure. Paged by entity id, as an export reads it"""
    typename: Literal['ReadoutTable'] = Field(alias='__typename', default='ReadoutTable', exclude=True)
    total: int
    'How many members it reads in all'
    coded: bool
    'Whether you are blind to the project: its members come coded and in code order, without groups, and columns reading what the blinding hides come withheld; the values stay'
    measures: tuple[ReadoutMeasure, ...]
    "The measures read, in column order: the version's, or the draft's as checked"
    path: ReadoutPath | None = Field(default=None)
    'The row path read'
    readout: ReadoutPageReadout | None = Field(default=None)
    'The version read; none when the project has no readout yet, or a draft was read'
    rows: tuple[ReadoutPageRows, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ReadoutPage"""
        document = 'fragment ReadoutCandidate on ReadoutCandidate {\n  id\n  name\n  app\n  version\n  createdAt\n  event {\n    id\n    __typename\n  }\n  trail {\n    kind\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment ReadoutCellPlan on ReadoutCellPlan {\n  found {\n    ...ReadoutCandidate\n    __typename\n  }\n  store\n  sql\n  column\n  factor\n  unit\n  aggregate\n  __typename\n}\n\nfragment ReadoutMeasure on ReadoutMeasure {\n  key\n  label\n  feature\n  source\n  sourceKey\n  protocol\n  unit\n  aggregate\n  path {\n    ...ReadoutPath\n    __typename\n  }\n  __typename\n}\n\nfragment ReadoutPath on ReadoutPath {\n  feature\n  protocol\n  steps {\n    app\n    action\n    kinds\n    direct\n    __typename\n  }\n  pick\n  __typename\n}\n\nfragment ReadoutRowPlan on ReadoutRowPlan {\n  found {\n    ...ReadoutCandidate\n    __typename\n  }\n  store\n  sql\n  columns {\n    measure\n    column\n    factor\n    unit\n    __typename\n  }\n  __typename\n}\n\nfragment ReadoutPage on ReadoutTable {\n  total\n  coded\n  measures {\n    ...ReadoutMeasure\n    __typename\n  }\n  path {\n    ...ReadoutPath\n    __typename\n  }\n  readout {\n    id\n    version\n    slot\n    measures {\n      ...ReadoutMeasure\n      __typename\n    }\n    path {\n      ...ReadoutPath\n      __typename\n    }\n    __typename\n  }\n  rows {\n    entity {\n      id\n      name\n      kind {\n        id\n        key\n        __typename\n      }\n      __typename\n    }\n    groups\n    cells {\n      measure\n      value\n      unit\n      code\n      count\n      warnings\n      plan {\n        ...ReadoutCellPlan\n        __typename\n      }\n      __typename\n    }\n    plan {\n      ...ReadoutRowPlan\n      __typename\n    }\n    candidates {\n      ...ReadoutCandidate\n      __typename\n    }\n    warnings\n    __typename\n  }\n  __typename\n}'
        name = 'ReadoutPage'
        type = 'ReadoutTable'

class StatedSettingsSettings(BaseModel):
    """One setting of a part, as a block held it"""
    typename: Literal['StatedSetting'] = Field(alias='__typename', default='StatedSetting', exclude=True)
    name: str
    'The setting, e.g. `power`'
    value: AxisValue
    'What it was'
    model_config = ConfigDict(frozen=True)

class StatedSettings(MikroFetchable, BaseModel):
    """One part's settings, as a block held them"""
    typename: Literal['HeldSettings'] = Field(alias='__typename', default='HeldSettings', exclude=True)
    part: ID
    "The part's id in `recordedWith`"
    kind: SettingsKind
    'What kind of part it is'
    settings: tuple[StatedSettingsSettings, ...]
    'How it was set. Empty: only that it was used, a laser that was on'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for StatedSettings"""
        document = 'fragment AddedAxisValue on AxisValue {\n  ...PlainAxisValue\n  ... on PiecesValue {\n    knownBy\n    pieces {\n      where {\n        axis\n        start\n        stop\n      }\n      value {\n        ...PlainAxisValue\n      }\n    }\n  }\n  __typename\n}\n\nfragment PieceAxisValue on AxisValue {\n  ...PlainAxisValue\n  ... on SumValue {\n    knownBy\n    values {\n      ...AddedAxisValue\n    }\n  }\n  __typename\n}\n\nfragment PlainAxisValue on AxisValue {\n  ... on ConstantValue {\n    knownBy\n    quantity\n    number\n    text\n    flag\n  }\n  ... on LinearValue {\n    knownBy\n    axis\n    start\n    stop\n    step\n  }\n  ... on ListValue {\n    knownBy\n    axes\n    numbers\n    unit\n    texts\n    flags\n  }\n  ... on LookupValue {\n    knownBy\n    dataset\n    axes\n    unit\n    low\n    high\n  }\n  __typename\n}\n\nfragment AxisValue on AxisValue {\n  ...PlainAxisValue\n  ... on SumValue {\n    knownBy\n    values {\n      ...AddedAxisValue\n    }\n  }\n  ... on PiecesValue {\n    knownBy\n    pieces {\n      where {\n        axis\n        start\n        stop\n      }\n      value {\n        ...PieceAxisValue\n      }\n    }\n  }\n  __typename\n}\n\nfragment StatedSettings on HeldSettings {\n  part\n  kind\n  settings {\n    name\n    value {\n      ...AxisValue\n      __typename\n    }\n    __typename\n  }\n  __typename\n}'
        name = 'StatedSettings'
        type = 'HeldSettings'

class RecordedBlockBase(BaseModel):
    """One block of a recording. They are listed as they were said, each before what is in it. A client that does not know a block's type says that there is something it cannot show"""
    index: int
    'Its place in the list'
    parent: int | None = Field(default=None)
    'The place of the block it is in. Null for the outermost'
    kind: BlockKind
    'What sort of block'
    where: tuple[KeptPositions, ...]
    'Only at these positions; empty: at all'
    at: AxisValue | None = Field(default=None)
    "When it began, counted from the start of what is around it. Of an MR sequence's pulses and readouts, the middle. Null: nobody said"

class RecordedBlockCatch(RecordedBlockBase):
    """Catch all class for RecordedBlockBase"""
    typename: str = Field(alias='__typename', exclude=True)
    "One block of a recording. They are listed as they were said, each before what is in it. A client that does not know a block's type says that there is something it cannot show"
    index: int
    'Its place in the list'
    parent: int | None = Field(default=None)
    'The place of the block it is in. Null for the outermost'
    kind: BlockKind
    'What sort of block'
    where: tuple[KeptPositions, ...]
    'Only at these positions; empty: at all'
    at: AxisValue | None = Field(default=None)
    "When it began, counted from the start of what is around it. Of an MR sequence's pulses and readouts, the middle. Null: nobody said"

class RecordedBlockRecordedGroup(RecordedBlockBase, BaseModel):
    """Several blocks as one"""
    typename: Literal['RecordedGroup'] = Field(alias='__typename', default='RecordedGroup', exclude=True)
    how: BlockOrder
    'How the blocks in it ran'
    combined: Combination | None = Field(default=None)
    'How the reads in it that made the same data became one value. Null: nobody said, or none did'

class RecordedBlockRecordedHold(RecordedBlockBase, BaseModel):
    """Settings that were kept, for a `duration` or while everything in it ran"""
    typename: Literal['RecordedHold'] = Field(alias='__typename', default='RecordedHold', exclude=True)
    how: BlockOrder
    'How the blocks in it ran'
    combined: Combination | None = Field(default=None)
    'How the reads in it that made the same data became one value. Null: nobody said, or none did'
    role: LightRole | None = Field(default=None)
    'What the light was for'
    settings: tuple[StatedSettings, ...]
    'What was held'
    duration: AxisValue | None = Field(default=None)
    'For how long. Null: as long as what is in it'

class RecordedBlockRecordedLoop(RecordedBlockBase, BaseModel):
    """Repeats what is in it"""
    typename: Literal['RecordedLoop'] = Field(alias='__typename', default='RecordedLoop', exclude=True)
    how: BlockOrder
    'How the blocks in it ran'
    combined: Combination | None = Field(default=None)
    'How the reads in it that made the same data became one value. Null: nobody said, or none did'
    over: tuple[KeptPositions, ...]
    'The axes it runs over, the slowest first. Empty for a loop the data does not show'
    name: str | None = Field(default=None)
    'What a loop the data does not show is called; values in it can follow it'
    times: int | None = Field(default=None)
    'How often a loop the data does not show ran'
    ordered: bool
    'Whether it went from the first position to the last. False: nobody said'
    every: AxisValue | None = Field(default=None)
    'From the start of one turn to the start of the next'
    starts: AxisValue | None = Field(default=None)
    "When each turn began, counted from the loop's start"

class RecordedBlockRecordedRead(RecordedBlockBase, BaseModel):
    """A detector making data"""
    typename: Literal['RecordedRead'] = Field(alias='__typename', default='RecordedRead', exclude=True)
    part: ID | None = Field(default=None)
    'The id in `recordedWith` of what made the data. Null: nobody said'
    gives: tuple[str, ...]
    'The axes one readout makes at once'
    into: tuple[KeptPositions, ...]
    'Which positions it made'
    settings: tuple[StatedSettings, ...]
    'How it was set itself'
    duration: AxisValue | None = Field(default=None)
    'How long it took'
    measured_at: AxisValue | None = Field(default=None, alias='measuredAt')
    "When each readout really began, counted from the recording's `startedAt`"

class SparseDataset(SparseDatasetTrait, MikroFetchable, BaseModel):
    """A sparse matrix over two enumerated axes -- objects on one, features on the other -- stored as anndata-spelled zarr groups. It exists because a colouring names one *column*, so a colourable measurement is a column of a table: right for a few hundred features and impossible for a transcriptome, where a feature stops being a schema fact and becomes a data one. **Each axis is identified exactly once**, by its own `identifiedBy` -- a source whose contents are the ids, or the table whose rows the positions are. Its stores, axes and coordinate system are fixed at creation; a recomputation is a new dataset"""
    __identifier__: ClassVar[Literal['@mikro/sparsedataset']] = '@mikro/sparsedataset'
    typename: Literal['SparseDataset'] = Field(alias='__typename', default='SparseDataset', exclude=True)
    key: DerivationKey
    'What the app that made it calls this output (`mask`); `root` on a root. See `DerivationKey`'
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    description: str | None = Field(default=None)
    axis_names: tuple[str, ...] = Field(alias='axisNames')
    "The matrix's axis names, in the order its stores' `shape` is written"
    shape: tuple[int, ...]
    'The shape of the matrix, read off its stores rather than declared. Every layout of one dataset holds the same shape'
    indexable_axes: tuple[str, ...] = Field(alias='indexableAxes')
    'The axes this dataset can select a single position along in one contiguous read -- one per stored layout. An axis absent here is one it holds, but can only answer about by scanning every byte, so a surface needing that answer will not offer this dataset'
    arrays: tuple[SparseArray, ...]
    "The stored layouts, one per axis a store's `indptr` indexes. One is legal and offers one capability"
    axis_references: tuple[SparseAxisReference, ...] = Field(alias='axisReferences')
    'The axes identified by a table rather than by a keying source'
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    "The coordinate system whose axes are this matrix's two enumerations. Owned by the dataset, and the space a FIELD edge lands in"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for SparseDataset"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment SparseStore on SparseStore {\n  id\n  key\n  bucket\n  path\n  spec\n  shape\n  layouts {\n    path\n    encoding\n    encodingVersion\n    indexedAxis\n    indexOrder\n    nnz\n    dtype\n    chunks\n    rangeReadable\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment SparseArray on SparseArray {\n  id\n  indexedAxis\n  indexedAxisName\n  path\n  store {\n    ...SparseStore\n    __typename\n  }\n  __typename\n}\n\nfragment SparseAxisReference on SparseAxisReference {\n  id\n  axis\n  references {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment SparseDataset on SparseDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  axisNames\n  shape\n  indexableAxes\n  arrays {\n    ...SparseArray\n    __typename\n  }\n  axisReferences {\n    ...SparseAxisReference\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}'
        name = 'SparseDataset'
        type = 'SparseDataset'

class AnnotationCollection(MikroFetchable, BaseModel):
    """A named set of human-drawn annotations, owning the coordinate system they are drawn in. The CRUD counterpart of a table dataset's machine-produced rows: shapes a person draws and edits, sharing one drawing space and one registration story"""
    __identifier__: ClassVar[Literal['@mikro/annotationcollection']] = '@mikro/annotationcollection'
    typename: Literal['AnnotationCollection'] = Field(alias='__typename', default='AnnotationCollection', exclude=True)
    key: DerivationKey
    'What the app that made it calls this output (`mask`); `root` on a root. See `DerivationKey`'
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    description: str | None = Field(default=None)
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    "The coordinate system the annotations' vectors are expressed in. The collection owns it; `derivedFrom` relates it to whatever the shapes are drawn over"
    annotations: tuple[Annotation, ...]
    'The annotations in this collection'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for AnnotationCollection"""
        document = 'fragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}\n\nfragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment Annotation on Annotation {\n  descriptors\n  id\n  index\n  name\n  kind\n  vectors\n  coordinates {\n    name\n    value\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  intrinsicBbox {\n    min\n    max\n    __typename\n  }\n  strokeColor\n  fillColor\n  strokeWidth\n  filled\n  sourceIds\n  origin\n  judgedOn {\n    id\n    __typename\n  }\n  collection {\n    ...AnnotationCollectionRef\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment AnnotationCollection on AnnotationCollection {\n  key\n  descriptors\n  id\n  name\n  description\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  annotations {\n    ...Annotation\n    __typename\n  }\n  __typename\n}'
        name = 'AnnotationCollection'
        type = 'AnnotationCollection'

class Animation(MikroFetchable, BaseModel):
    """A named camera tour of a scene: the poses a viewer pans through, in order. A view artifact -- it cascades with the scene, no placement walk crosses it, and refining a registration moves the data but never the camera"""
    __identifier__: ClassVar[Literal['@mikro/animation']] = '@mikro/animation'
    typename: Literal['Animation'] = Field(alias='__typename', default='Animation', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    description: str | None = Field(default=None)
    scene: Scene
    'The scene this tour flies through'
    waypoints: tuple[AnimationWaypoint, ...]
    'The poses the viewer pans through, in tour order'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Animation"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CameraState on CameraState {\n  position\n  crossSectionOrientation\n  crossSectionScale\n  projectionOrientation\n  projectionScale\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment AnimationWaypoint on AnimationWaypoint {\n  id\n  order\n  name\n  durationMs\n  easing\n  camera {\n    ...CameraState\n    __typename\n  }\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nfragment Animation on Animation {\n  descriptors\n  id\n  name\n  description\n  scene {\n    ...Scene\n    __typename\n  }\n  waypoints {\n    ...AnimationWaypoint\n    __typename\n  }\n  __typename\n}'
        name = 'Animation'
        type = 'Animation'

class SceneSnapshot(MikroFetchable, BaseModel):
    """A pre-rendered picture of a composition: every layer of the scene, blended. Clients use snapshots to preview without compositing the layers themselves. A picture of the scene, not of any one lens in it -- `Lens.latestSnapshot` and `ArrayDataset.latestSnapshot` offer the newest picture of the scene the lens nominates, which may stage other data too"""
    __identifier__: ClassVar[Literal['@mikro/scenesnapshot']] = '@mikro/scenesnapshot'
    typename: Literal['SceneSnapshot'] = Field(alias='__typename', default='SceneSnapshot', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    scene: Scene
    'The composition this is a picture of'
    store: MediaStore
    'The media store holding the rendered image. Ask it for an accessGrant to actually fetch the bytes'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for SceneSnapshot"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment MediaStore on MediaStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nfragment SceneSnapshot on SceneSnapshot {\n  descriptors\n  id\n  name\n  scene {\n    ...Scene\n    __typename\n  }\n  store {\n    ...MediaStore\n    __typename\n  }\n  __typename\n}'
        name = 'SceneSnapshot'
        type = 'SceneSnapshot'

class FixtureDerivedFromBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    model_config = ConfigDict(frozen=True)

class FixtureDerivedFromBaseAffineTransformation(TransformationAffineTransformation, FixtureDerivedFromBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class FixtureDerivedFromBaseByDimensionTransformation(TransformationByDimensionTransformation, FixtureDerivedFromBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class FixtureDerivedFromBaseIdentityTransformation(TransformationIdentityTransformation, FixtureDerivedFromBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class FixtureDerivedFromBaseMapAxisTransformation(TransformationMapAxisTransformation, FixtureDerivedFromBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class FixtureDerivedFromBaseRotationTransformation(TransformationRotationTransformation, FixtureDerivedFromBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class FixtureDerivedFromBaseScaleTransformation(TransformationScaleTransformation, FixtureDerivedFromBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class FixtureDerivedFromBaseSequenceTransformation(TransformationSequenceTransformation, FixtureDerivedFromBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class FixtureDerivedFromBaseTranslationTransformation(TransformationTranslationTransformation, FixtureDerivedFromBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class FixtureDerivedFromBaseUnmappableTransformation(TransformationUnmappableTransformation, FixtureDerivedFromBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class FixtureDerivedFromBaseCatchAll(TransformationCatch, FixtureDerivedFromBase, BaseModel):
    """Catch all class for FixtureDerivedFromBase"""
    typename: str = Field(alias='__typename', exclude=True)

class Fixture(MikroFetchable, BaseModel):
    """A piece of hardware around the sample -- a coverslip, a dish, a holder -- stored as one binary glTF. Ask its `store` for an `accessGrant` and load the file whole; its space's axes carry the units its vertices are in"""
    __identifier__: ClassVar[Literal['@mikro/fixture']] = '@mikro/fixture'
    typename: Literal['Fixture'] = Field(alias='__typename', default='Fixture', exclude=True)
    key: DerivationKey
    'What the app that made it calls this output (`mask`); `root` on a root. See `DerivationKey`'
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    label: str
    "What to call this model: its name, or its file's original name when it has none"
    bounds: Any | None = Field(default=None)
    "The model's axis-aligned bounding box in its own space, as `{min: [x, y, z], max: [x, y, z]}` in the axes' order and unit, read from the file's accessor bounds at registration. Null when the file declares none"
    created_at: datetime = Field(alias='createdAt')
    'When the model was registered'
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    "The unit-carrying coordinate system the model's vertices are expressed in. Its axes carry the unit the exporter wrote, so an IDENTITY registration into a micrometre world converts by the units"
    store: KulisseStore
    'The kulisse store holding the model: one self-contained binary glTF and what it says about itself (nodes, joints, bounds). Ask it for an `accessGrant` and fetch the file whole: a viewer loads a model in one request'
    full_lens: FixtureLens | None = Field(default=None, alias='fullLens')
    'The lens that selects this whole model: what a layer draws through, and the handle to pass wherever a `Lens` is asked for. Every model is created with one'
    derived_from: tuple[Annotated[FixtureDerivedFromBaseAffineTransformation | FixtureDerivedFromBaseByDimensionTransformation | FixtureDerivedFromBaseIdentityTransformation | FixtureDerivedFromBaseMapAxisTransformation | FixtureDerivedFromBaseRotationTransformation | FixtureDerivedFromBaseScaleTransformation | FixtureDerivedFromBaseSequenceTransformation | FixtureDerivedFromBaseTranslationTransformation | FixtureDerivedFromBaseUnmappableTransformation, Field(discriminator='typename')] | FixtureDerivedFromBaseCatchAll, ...] = Field(alias='derivedFrom')
    "Every edge from this model's space back into data it was made from, in declared order. Usually empty: a model of hardware derives from nothing and is placed by a registration instead"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Fixture"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment FixtureLens on FixtureLens {\n  descriptors\n  id\n  name\n  kind\n  fixture {\n    id\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}\n\nfragment KulisseStore on KulisseStore {\n  id\n  key\n  bucket\n  path\n  sizeBytes\n  ref\n  bounds\n  nodes\n  joints\n  warnings\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment Fixture on Fixture {\n  key\n  descriptors\n  id\n  name\n  label\n  bounds\n  createdAt\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...KulisseStore\n    __typename\n  }\n  fullLens {\n    ...FixtureLens\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}'
        name = 'Fixture'
        type = 'Fixture'

class MeshCollectionDerivedFromBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    model_config = ConfigDict(frozen=True)

class MeshCollectionDerivedFromBaseAffineTransformation(TransformationAffineTransformation, MeshCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class MeshCollectionDerivedFromBaseByDimensionTransformation(TransformationByDimensionTransformation, MeshCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class MeshCollectionDerivedFromBaseIdentityTransformation(TransformationIdentityTransformation, MeshCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class MeshCollectionDerivedFromBaseMapAxisTransformation(TransformationMapAxisTransformation, MeshCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class MeshCollectionDerivedFromBaseRotationTransformation(TransformationRotationTransformation, MeshCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class MeshCollectionDerivedFromBaseScaleTransformation(TransformationScaleTransformation, MeshCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class MeshCollectionDerivedFromBaseSequenceTransformation(TransformationSequenceTransformation, MeshCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class MeshCollectionDerivedFromBaseTranslationTransformation(TransformationTranslationTransformation, MeshCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class MeshCollectionDerivedFromBaseUnmappableTransformation(TransformationUnmappableTransformation, MeshCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class MeshCollectionDerivedFromBaseCatchAll(TransformationCatch, MeshCollectionDerivedFromBase, BaseModel):
    """Catch all class for MeshCollectionDerivedFromBase"""
    typename: str = Field(alias='__typename', exclude=True)

class MeshCollection(MeshCollectionTrait, MikroFetchable, BaseModel):
    """An immutable collection of meshes, stored as one fabriks prefix. Ask its `store` for an access grant and query the Parquet directly (e.g. with DuckDB) rather than paginating meshes through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/meshcollection']] = '@mikro/meshcollection'
    typename: Literal['MeshCollection'] = Field(alias='__typename', default='MeshCollection', exclude=True)
    key: DerivationKey
    'What the app that made it calls this output (`mask`); `root` on a root. See `DerivationKey`'
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    label: str
    "What to call this collection: its name, or its store's key when it has none"
    spec_version: str | None = Field(default=None, alias='specVersion')
    "The format version this collection's store conforms to, read off the store's manifest and namespaced (`fabriks/1`). Null while the store has not been read"
    grid: Any
    "The octree grid, as read from the store's manifest. Its `cellSize` is in voxels, one size per vertex component -- the same order the catalog's bbox columns use, which is not necessarily the coordinate system's axis order"
    encoding: Any
    'The geometry encoding: how positions, normals and indices are quantized and compressed'
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    "The coordinate system the collection's vertices are expressed in. The collection owns it; `derivedFrom` relates it to the data the meshes were extracted from"
    store: FabriksStore
    'The **fabriks store** holding this collection: one prefix with `fabriks.json`, both catalogs and every octree level. Ask it for a single access grant and you can read all of it -- the manifest, the indexes and the geometry. Its `grid` and `encoding` were read from that manifest rather than declared through this API, so they describe what was actually written. Never null: a collection whose bytes are not addressable is not a collection'
    derived_from: tuple[Annotated[MeshCollectionDerivedFromBaseAffineTransformation | MeshCollectionDerivedFromBaseByDimensionTransformation | MeshCollectionDerivedFromBaseIdentityTransformation | MeshCollectionDerivedFromBaseMapAxisTransformation | MeshCollectionDerivedFromBaseRotationTransformation | MeshCollectionDerivedFromBaseScaleTransformation | MeshCollectionDerivedFromBaseSequenceTransformation | MeshCollectionDerivedFromBaseTranslationTransformation | MeshCollectionDerivedFromBaseUnmappableTransformation, Field(discriminator='typename')] | MeshCollectionDerivedFromBaseCatchAll, ...] = Field(alias='derivedFrom')
    "Every edge from this collection's space back into data the meshes were extracted from, in declared order -- the first is the primary parent, the one that places it. An identity when the meshes are in that grid as-is, a scale when they came off a downsampled one, UNMAPPABLE where the lineage is recorded but no geometry is claimed. Empty for a mesh derived from no data at all. The same relation a derived dataset's `derivedFrom` records"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for MeshCollection"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment FabriksStore on FabriksStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment MeshCollection on MeshCollection {\n  key\n  descriptors\n  id\n  name\n  label\n  specVersion\n  grid\n  encoding\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...FabriksStore\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}'
        name = 'MeshCollection'
        type = 'MeshCollection'

class NetworkCollectionDerivedFromBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    model_config = ConfigDict(frozen=True)

class NetworkCollectionDerivedFromBaseAffineTransformation(TransformationAffineTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseByDimensionTransformation(TransformationByDimensionTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseIdentityTransformation(TransformationIdentityTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseMapAxisTransformation(TransformationMapAxisTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseRotationTransformation(TransformationRotationTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseScaleTransformation(TransformationScaleTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseSequenceTransformation(TransformationSequenceTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseTranslationTransformation(TransformationTranslationTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseUnmappableTransformation(TransformationUnmappableTransformation, NetworkCollectionDerivedFromBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class NetworkCollectionDerivedFromBaseCatchAll(TransformationCatch, NetworkCollectionDerivedFromBase, BaseModel):
    """Catch all class for NetworkCollectionDerivedFromBase"""
    typename: str = Field(alias='__typename', exclude=True)

class NetworkCollection(NetworkCollectionTrait, MikroFetchable, BaseModel):
    """An immutable collection of networks, stored as one konnektion prefix. Ask its `store` for an access grant and query the Parquet directly (e.g. with DuckDB) rather than paginating nodes through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/networkcollection']] = '@mikro/networkcollection'
    typename: Literal['NetworkCollection'] = Field(alias='__typename', default='NetworkCollection', exclude=True)
    key: DerivationKey
    'What the app that made it calls this output (`mask`); `root` on a root. See `DerivationKey`'
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str | None = Field(default=None)
    label: str
    "What to call this collection: its name, or its store's key when it has none"
    spec_version: str | None = Field(default=None, alias='specVersion')
    "The format version this collection's store conforms to, read off the store's manifest and namespaced (`konnektion/1`). Null while the store has not been read"
    grid: Any
    "The octree grid, as read from the store's manifest. Its `cellSize` is in voxels, one size per position component -- the same order the catalog's bbox columns use, which is not necessarily the coordinate system's axis order"
    encoding: Any
    'The geometry encoding: how positions, edges, node ids, radii and ghosts are quantized and compressed, and which coarsening operations each level ran'
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    "The coordinate system the collection's node positions are expressed in. The collection owns it; `derivedFrom` relates it to the data the network was traced in"
    store: KonnektionStore
    'The **konnektion store** holding this collection: one prefix with `konnektion.json`, both catalogs and every octree level. Ask it for a single access grant and you can read all of it -- the manifest, the indexes and the geometry. Its `grid` and `encoding` were read from that manifest rather than declared through this API, so they describe what was actually written. Never null: a collection whose bytes are not addressable is not a collection'
    derived_from: tuple[Annotated[NetworkCollectionDerivedFromBaseAffineTransformation | NetworkCollectionDerivedFromBaseByDimensionTransformation | NetworkCollectionDerivedFromBaseIdentityTransformation | NetworkCollectionDerivedFromBaseMapAxisTransformation | NetworkCollectionDerivedFromBaseRotationTransformation | NetworkCollectionDerivedFromBaseScaleTransformation | NetworkCollectionDerivedFromBaseSequenceTransformation | NetworkCollectionDerivedFromBaseTranslationTransformation | NetworkCollectionDerivedFromBaseUnmappableTransformation, Field(discriminator='typename')] | NetworkCollectionDerivedFromBaseCatchAll, ...] = Field(alias='derivedFrom')
    "Every edge from this collection's space back into data the network was traced in, in declared order -- the first is the primary parent, the one that places it. An identity when the network is in that grid as-is, a scale when it was traced on a downsampled one, UNMAPPABLE where the lineage is recorded but no geometry is claimed. Empty for a network derived from no data at all. The same relation a derived dataset's `derivedFrom` records"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for NetworkCollection"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment KonnektionStore on KonnektionStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  attributes\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment NetworkCollection on NetworkCollection {\n  key\n  descriptors\n  id\n  name\n  label\n  specVersion\n  grid\n  encoding\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...KonnektionStore\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}'
        name = 'NetworkCollection'
        type = 'NetworkCollection'

class ScaleRouteRouteBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    model_config = ConfigDict(frozen=True)

class ScaleRouteRouteBaseAffineTransformation(TransformationAffineTransformation, ScaleRouteRouteBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class ScaleRouteRouteBaseByDimensionTransformation(TransformationByDimensionTransformation, ScaleRouteRouteBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class ScaleRouteRouteBaseIdentityTransformation(TransformationIdentityTransformation, ScaleRouteRouteBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class ScaleRouteRouteBaseMapAxisTransformation(TransformationMapAxisTransformation, ScaleRouteRouteBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class ScaleRouteRouteBaseRotationTransformation(TransformationRotationTransformation, ScaleRouteRouteBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class ScaleRouteRouteBaseScaleTransformation(TransformationScaleTransformation, ScaleRouteRouteBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class ScaleRouteRouteBaseSequenceTransformation(TransformationSequenceTransformation, ScaleRouteRouteBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class ScaleRouteRouteBaseTranslationTransformation(TransformationTranslationTransformation, ScaleRouteRouteBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class ScaleRouteRouteBaseUnmappableTransformation(TransformationUnmappableTransformation, ScaleRouteRouteBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class ScaleRouteRouteBaseCatchAll(TransformationCatch, ScaleRouteRouteBase, BaseModel):
    """Catch all class for ScaleRouteRouteBase"""
    typename: str = Field(alias='__typename', exclude=True)

class ScaleRoute(MikroFetchable, BaseModel):
    """A lens' voxel size in one physical space it reaches with the edges: one of the first spaces on its way whose axes all carry units, by the best route there. Several can be reached and they can disagree -- an imported pixel size and a later calibration -- so each is listed, and exactly one is `canonical`: the best by the ranking placements use (the weakest `validity` on the route, highest first; then fewest hops; then the oldest edges). So a MANUAL calibration outranks the INFERRED one a converter read from the file, and a VALIDATED one outranks both. Nothing about it is stored: the edges decide"""
    typename: Literal['VoxelSize'] = Field(alias='__typename', default='VoxelSize', exclude=True)
    canonical: bool
    "Whether this is the lens' one voxel size, the one `ArrayLens.voxelSize` answers"
    problem: str | None = Field(default=None)
    'Why this route cannot be a calibration -- it relates a SPACE axis to another kind of axis, measures space in arbitrary units, or does not compose -- or null. A route with a problem is never canonical'
    system: CoordinateSystem
    'The physical space'
    route: tuple[Annotated[ScaleRouteRouteBaseAffineTransformation | ScaleRouteRouteBaseByDimensionTransformation | ScaleRouteRouteBaseIdentityTransformation | ScaleRouteRouteBaseMapAxisTransformation | ScaleRouteRouteBaseRotationTransformation | ScaleRouteRouteBaseScaleTransformation | ScaleRouteRouteBaseSequenceTransformation | ScaleRouteRouteBaseTranslationTransformation | ScaleRouteRouteBaseUnmappableTransformation, Field(discriminator='typename')] | ScaleRouteRouteBaseCatchAll, ...]
    "The edges of the route, from the lens' own space to this one"
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ScaleRoute"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment ScaleRoute on VoxelSize {\n  canonical\n  problem\n  system {\n    ...CoordinateSystem\n    __typename\n  }\n  route {\n    ...Transformation\n    __typename\n  }\n  __typename\n}'
        name = 'ScaleRoute'
        type = 'VoxelSize'

class TableDatasetColumnsReferences(HasParquestStoreTrait, TableDatasetLensTrait, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class TableDatasetColumnsNodeReferences(NetworkCollectionTrait, BaseModel):
    """An immutable collection of networks, stored as one konnektion prefix. Ask its `store` for an access grant and query the Parquet directly (e.g. with DuckDB) rather than paginating nodes through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/networkcollection']] = '@mikro/networkcollection'
    typename: Literal['NetworkCollection'] = Field(alias='__typename', default='NetworkCollection', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class TableDatasetColumnsBounds(BaseModel):
    """Which side of the row's box a BOUND column holds, along an axis of the keying mask"""
    typename: Literal['ColumnBounds'] = Field(alias='__typename', default='ColumnBounds', exclude=True)
    axis: str
    side: BoundSide
    model_config = ConfigDict(frozen=True)

class TableDatasetColumns(BaseModel):
    """One declared column of a table dataset: its name, dtype and role. A COORDINATE column is also an axis of the table's space"""
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    id: ID
    order: int
    name: str
    dtype: str
    role: ColumnRole
    axis_type: AxisType | None = Field(default=None, alias='axisType')
    unit: Unit | None = Field(default=None)
    long_name: str | None = Field(default=None, alias='longName')
    references: TableDatasetColumnsReferences | None = Field(default=None)
    "The table whose rows this column's values identify -- a declared foreign key, e.g. an `instance_id` column referencing a table of tracks. The target is keyed by its single INDEX coordinate column; look a value up there. Null for a column that identifies nothing"
    node_references: TableDatasetColumnsNodeReferences | None = Field(default=None, alias='nodeReferences')
    "The network collection whose NODE ids this INDEX coordinate column's values are, scoped by the sibling INDEX axis keyed by the same collection's object ids. One such column makes the table per-node, two make it per-edge -- (source, target), in axis declaration order -- which is what a client resolving a per-node picker entry reads the key columns from. Null for every column of every other table"
    varies_over: tuple[str, ...] | None = Field(default=None, alias='variesOver')
    "For a long-form table, the CHANNEL coordinate columns this column's value changes along, as declared. In a `(cell, c, volume, mean)` table a per-cell `volume` varies over nothing and is read once per cell; a per-channel `mean` varies over `c`. Null when undeclared: read as varying over every CHANNEL coordinate, which counts nothing twice that should not be"
    bounds: TableDatasetColumnsBounds | None = Field(default=None)
    "For a BOUND column: the keying mask's axis it bounds and which side, in level-0 voxels (MIN inclusive, MAX exclusive)"
    model_config = ConfigDict(frozen=True)

class TableDatasetDerivedFromBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    model_config = ConfigDict(frozen=True)

class TableDatasetDerivedFromBaseAffineTransformation(TransformationAffineTransformation, TableDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class TableDatasetDerivedFromBaseByDimensionTransformation(TransformationByDimensionTransformation, TableDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class TableDatasetDerivedFromBaseIdentityTransformation(TransformationIdentityTransformation, TableDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class TableDatasetDerivedFromBaseMapAxisTransformation(TransformationMapAxisTransformation, TableDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class TableDatasetDerivedFromBaseRotationTransformation(TransformationRotationTransformation, TableDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class TableDatasetDerivedFromBaseScaleTransformation(TransformationScaleTransformation, TableDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class TableDatasetDerivedFromBaseSequenceTransformation(TransformationSequenceTransformation, TableDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class TableDatasetDerivedFromBaseTranslationTransformation(TransformationTranslationTransformation, TableDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class TableDatasetDerivedFromBaseUnmappableTransformation(TransformationUnmappableTransformation, TableDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class TableDatasetDerivedFromBaseCatchAll(TransformationCatch, TableDatasetDerivedFromBase, BaseModel):
    """Catch all class for TableDatasetDerivedFromBase"""
    typename: str = Field(alias='__typename', exclude=True)

class TableDatasetVisualizationsBase(BaseModel):
    """A composition: something that draws data through lenses, names it by id and owns none of it. A **scene** shows *where* -- every screen axis is an axis of its world, data is placed there by the graph's edges, and values are drawn as appearance (colour, size). A **chart** shows *how much* -- values are drawn as position, and at most one axis is drawn from its world: an AXIS chart draws its one axis (intensity against `t`), a VALUES chart draws its rows at the values of their columns (nuclei at `area` against `volume`), its world saying whose rows. Only what every kind has is here -- the layers differ per kind, so select them on the concrete type"""
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class TableDatasetVisualizationsBaseChart(TableDatasetVisualizationsBase, ChartTrait, BaseModel):
    """A composition that shows **how much**: values drawn as position. The counterpart of a scene, which shows **where**: in a scene every screen axis is a world axis, data is placed by the graph's edges and values are drawn as appearance (a colour, a size); in a chart at most one axis is drawn from the world and every other position is a value. Every chart has a world -- the domain its layers' rows live in -- and every layer is placed into it. An **AXIS** chart draws its world, one metric axis with a unit, and lays TRACE, SERIES and ANNOTATION layers along it: a timelapse's intensity against `t`. A **VALUES** chart does not draw its world, which says whose rows -- a table's space, usually its INDEX axis -- and its POINTS and DISTRIBUTION layers draw those rows at the values of the columns they name: nuclei at `area` against `volume`, a histogram of `area` per `condition`. Two layers in one VALUES world are about the same rows (a table and the PCA derived from it). The same table lens may be drawn as a scene, at its `(y, x)` coloured by `area`, and as a chart at `(area, volume)`. A chart names data through lenses and owns none of it; if rotating its view would mix units, it is a chart, and if it would not, a scene"""
    __identifier__: ClassVar[Literal['@mikro/chart']] = '@mikro/chart'
    typename: Literal['Chart'] = Field(alias='__typename', default='Chart', exclude=True)

class TableDatasetVisualizationsBaseGrid(TableDatasetVisualizationsBase, GridTrait, BaseModel):
    """A composition that shows **which**: its rows and columns are the members of its world's one or two enumerating axes (INDEX, CHANNEL, CATEGORY), in order and with no distance between them, and a value is drawn as a cell's colour. Beside a scene, which shows *where* (screen axes a place), and a chart, which shows *how much* (values as position): row 3 of a grid comes after row 2, it is not one unit from it. Examples: a sparse matrix of genes against cells as a heatmap; a long-form table's mean per cell and channel; a plate's wells. It adopts its world -- the space whose members it lays out -- names data through lenses and owns none of it"""
    __identifier__: ClassVar[Literal['@mikro/grid']] = '@mikro/grid'
    typename: Literal['Grid'] = Field(alias='__typename', default='Grid', exclude=True)

class TableDatasetVisualizationsBaseScene(TableDatasetVisualizationsBase, SceneTrait, BaseModel):
    """A composition that shows **where**: every screen axis is an axis of its world -- a place, with a time or space axis -- and each layer is placed there by the graph's edges, so refining a registration moves what is drawn. Values are drawn as appearance: an image's intensity as colour, a table's `area` as the colour or size of its points. The counterpart of a chart, which shows *how much*: there values are drawn as position. The same table lens may be drawn both ways -- nuclei at their `(y, x)` on the image here, at `(area, volume)` in a VALUES chart. If rotating the view makes sense, it is a scene. The scene carries no units of its own -- they are per-axis, on the axes of its world system"""
    __identifier__: ClassVar[Literal['@mikro/scene']] = '@mikro/scene'
    typename: Literal['Scene'] = Field(alias='__typename', default='Scene', exclude=True)

class TableDatasetVisualizationsBaseCatchAll(TableDatasetVisualizationsBase, BaseModel):
    """Catch all class for TableDatasetVisualizationsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class TableDataset(HasParquestStoreTrait, TableDatasetLensTrait, MikroFetchable, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    key: DerivationKey
    'What the app that made it calls this output (`mask`); `root` on a root. See `DerivationKey`'
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    description: str | None = Field(default=None)
    store: ParquetStore
    'The Parquet store holding the rows. Request an access grant from it and read the Parquet directly'
    columns: tuple[TableDatasetColumns, ...]
    "The declared column schema, in order. The COORDINATE columns are the axes of this table's coordinate system"
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    "The coordinate system this table owns. Its axes are the table's coordinate columns (or a single INDEX axis for a pure measurement table)"
    derived_from: tuple[Annotated[TableDatasetDerivedFromBaseAffineTransformation | TableDatasetDerivedFromBaseByDimensionTransformation | TableDatasetDerivedFromBaseIdentityTransformation | TableDatasetDerivedFromBaseMapAxisTransformation | TableDatasetDerivedFromBaseRotationTransformation | TableDatasetDerivedFromBaseScaleTransformation | TableDatasetDerivedFromBaseSequenceTransformation | TableDatasetDerivedFromBaseTranslationTransformation | TableDatasetDerivedFromBaseUnmappableTransformation, Field(discriminator='typename')] | TableDatasetDerivedFromBaseCatchAll, ...] = Field(alias='derivedFrom')
    "Every edge from this table's space back into data it was computed from, in declared order -- the first is the primary parent, the one that places it. UNMAPPABLE where the lineage is recorded but no geometry is claimed; empty for a freestanding table. The same relation a derived dataset's `derivedFrom` records"
    axis_names: tuple[str, ...] = Field(alias='axisNames')
    "The table's axis names, in order. Derived from the coordinate columns"
    provenance_metadata: Any = Field(alias='provenanceMetadata')
    'How this table was produced: the run, its parameters and its inputs'
    visualizations: tuple[Annotated[TableDatasetVisualizationsBaseChart | TableDatasetVisualizationsBaseGrid | TableDatasetVisualizationsBaseScene, Field(discriminator='typename')] | TableDatasetVisualizationsBaseCatchAll, ...]
    'The compositions that draw this table: every scene and chart with a layer through any lens of it -- its whole lens or a window of it. Derived, never stored, kind by kind in registration order and oldest first within a kind'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for TableDataset"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ParquetStore on ParquetStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment TableDataset on TableDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  store {\n    ...ParquetStore\n    __typename\n  }\n  columns {\n    id\n    order\n    name\n    dtype\n    role\n    axisType\n    unit\n    longName\n    references {\n      id\n      __typename\n    }\n    nodeReferences {\n      id\n      __typename\n    }\n    variesOver\n    bounds {\n      axis\n      side\n      __typename\n    }\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  axisNames\n  provenanceMetadata\n  visualizations {\n    __typename\n    id\n    name\n  }\n  __typename\n}'
        name = 'TableDataset'
        type = 'TableDataset'

class AnchorStateMicroscope(BaseModel):
    """The hardware truth: the recorded microscope (Optikit) state pinned to a coordinate anchor"""
    typename: Literal['OptikitState'] = Field(alias='__typename', default='OptikitState', exclude=True)
    state: MicroscopeState
    "The recorded microscope state: the instrument's ref, how its elements were set, stage, focus and environment"
    light_path: LightPath | None = Field(default=None, alias='lightPath')
    'What the light went through, and how each piece was set, complete with what its parts are sold as. Null for a state on an instrument graph: `path` and `state` hold that one'
    imaging: tuple[Imaging, ...]
    "What each detector saw -- magnification, pixel at the sample, resolution -- calculated from the light path, the machine's statements and the image's own scale. Empty without a `lightPath`"
    model_config = ConfigDict(frozen=True)

class AnchorStateRig(BaseModel):
    """The hardware truth: the recorded electrophysiology rig state pinned to a coordinate anchor"""
    typename: Literal['RigState'] = Field(alias='__typename', default='RigState', exclude=True)
    state: RigState
    "The recorded rig state: clamp mode, holding level and the amplifier's measurements as quantities, everything else as per-device named settings"
    model_config = ConfigDict(frozen=True)

class AnchorStateMr(BaseModel):
    """The hardware truth: the recorded MRI scanner state pinned to a coordinate anchor"""
    typename: Literal['MrState'] = Field(alias='__typename', default='MrState', exclude=True)
    state: MrState
    'The recorded scanner state: field, sequence timing and encoding as quantities, everything else as per-device named settings'
    model_config = ConfigDict(frozen=True)

class AnchorStateCt(BaseModel):
    """The hardware truth: the recorded CT scanner state pinned to a coordinate anchor"""
    typename: Literal['CtState'] = Field(alias='__typename', default='CtState', exclude=True)
    state: CtState
    'The recorded scanner state: tube, exposure and reconstruction as quantities, everything else as per-device named settings'
    model_config = ConfigDict(frozen=True)

class AnchorStateEm(BaseModel):
    """The hardware truth: the recorded electron microscope state pinned to a coordinate anchor"""
    typename: Literal['EmState'] = Field(alias='__typename', default='EmState', exclude=True)
    wavelength: GenericQuantity | None = Field(default=None)
    "The electrons' wavelength at the specimen, calculated from the voltages. Null when none is stated"
    state: EmState
    'The recorded microscope state: voltage, dose, lenses, detection and stage as quantities, everything else as per-device named settings'
    model_config = ConfigDict(frozen=True)

class AnchorStateAcquisitionMetadata(BaseModel):
    """The file truth: what the source format said, pinned to a coordinate anchor and kept as it said it"""
    typename: Literal['AcquisitionMetadata'] = Field(alias='__typename', default='AcquisitionMetadata', exclude=True)
    metadata: Any
    'The acquisition metadata, as a JSON object'
    model_config = ConfigDict(frozen=True)

class AnchorStateAcquisitionWindow(BaseModel):
    """The time truth: when the data at a coordinate anchor's coordinates was acquired, from the first of it to the last"""
    typename: Literal['AcquisitionWindow'] = Field(alias='__typename', default='AcquisitionWindow', exclude=True)
    start: datetime
    'When the first of the data at these coordinates was acquired'
    end: datetime
    'When the last of it was acquired. Equal to start for one instant'
    model_config = ConfigDict(frozen=True)

class AnchorStateChannelLabel(BaseModel):
    """The channel truth: a human-readable label for a channel, pinned to a coordinate anchor"""
    typename: Literal['ChannelLabel'] = Field(alias='__typename', default='ChannelLabel', exclude=True)
    label: str
    model_config = ConfigDict(frozen=True)

class AnchorStatePositionLabel(BaseModel):
    """What a person calls the data at a coordinate anchor's positions, e.g. 'GFP'. Beside the channel label ingest recorded, and read before it: it is how a lens pinning those positions is named"""
    typename: Literal['PositionLabel'] = Field(alias='__typename', default='PositionLabel', exclude=True)
    label: str
    'The name'
    model_config = ConfigDict(frozen=True)

class AnchorState(MikroFetchable, BaseModel):
    """The axis-agnostic hub that pins metadata spokes (microscope, rig, MRI and CT scanner and electron microscope state, OME and acquisition metadata, value histograms, channel labels, light paths, phasor distributions and calibrations) to specific coordinates of an array, table or sparse dataset. Exactly one of `dataset`, `table` and `sparse` is set"""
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
    position_label: AnchorStatePositionLabel | None = Field(default=None, alias='positionLabel')
    'What a person calls the data at this coordinate (`setPositionLabel`): read before `channelLabel` when a lens is named'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for AnchorState"""
        document = 'fragment ElementConfig on ElementConfig {\n  wavelength\n  power\n  intensity\n  repetitionRate\n  pulseWidth\n  pulseDelay\n  band {\n    min\n    max\n    __typename\n  }\n  transmission\n  mode\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  gate {\n    delay\n    width\n    __typename\n  }\n  deadTime\n  timeResolution\n  zoom\n  dwellTime\n  averaging\n  bidirectional\n  focus\n  correctionCollar\n  iris\n  diameter\n  innerDiameter\n  angle\n  period\n  phase\n  frequency\n  position {\n    x\n    y\n    z\n    __typename\n  }\n  temperature\n  humidity\n  co2\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment Nominal on Nominal {\n  wavelength\n  bandwidth\n  tunable {\n    min\n    max\n    __typename\n  }\n  lampType\n  focalLength\n  numericalAperture\n  magnification\n  designTubeLength\n  immersion\n  workingDistance\n  bands {\n    min\n    max\n    __typename\n  }\n  reflects\n  pixelSize\n  width\n  height\n  retardance\n  vortexCharge\n  lineSpacing\n  freeSpectralRange\n  elements\n  modes\n  __typename\n}\n\nfragment DeviceState on DeviceState {\n  label\n  kind\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment ElementState on ElementState {\n  element\n  kind\n  engaged\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  on\n  power\n  wavelength\n  repetitionRate\n  intensity\n  open\n  transmission\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  correctionCollar\n  iris\n  focalLength\n  transmittance\n  tiltX\n  tiltY\n  rFraction\n  diameter\n  angle\n  retardance\n  __typename\n}\n\nfragment MrPulseTrain on MrPulseTrain {\n  averages\n  steadyState\n  without\n  steps {\n    __typename\n    kind\n    at\n    duration\n    component\n    inferred\n    ... on MrPrepareStep {\n      preparation\n      flipAngle\n    }\n    ... on MrExciteStep {\n      flipAngle\n      variableFlipAngle\n      thickness\n    }\n    ... on MrRefocusStep {\n      flipAngle\n    }\n    ... on MrDiffuseStep {\n      gradientDuration\n      gradientSeparation\n    }\n    ... on MrReadStep {\n      trajectory\n      pixelBandwidth\n      echoTrainLength\n      partialFourier\n      partialFourierFraction\n    }\n    ... on MrSpoilStep {\n      spoiling\n    }\n  }\n  __typename\n}\n\nfragment PathPiece on LightPathElement {\n  id\n  kind\n  subkind\n  label\n  behaviour\n  customKind\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  nominal {\n    ...Nominal\n    __typename\n  }\n  config {\n    ...ElementConfig\n    __typename\n  }\n  __typename\n}\n\nfragment CtState on CtStateGraph {\n  tubeVoltage\n  tubeCurrent\n  exposureTime\n  exposure\n  acquisition\n  pitch\n  gantryTilt\n  sliceThickness\n  convolutionKernel\n  focalSpot\n  sourceToDetector\n  sourceToIsocenter\n  projections\n  doseIndex\n  contrastAgent\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment EmState on EmStateGraph {\n  mode\n  accelerationVoltage\n  stageBias\n  beamCurrent\n  convergenceAngle\n  defocus\n  magnification\n  cameraLength\n  workingDistance\n  dose\n  doseRate\n  dwellTime\n  exposureTime\n  frames\n  chamberPressure\n  temperature\n  stage {\n    x\n    y\n    z\n    tilt\n    secondTilt\n    rotation\n    __typename\n  }\n  detection {\n    signal\n    component\n    innerAngle\n    outerAngle\n    counting\n    __typename\n  }\n  energyWindow {\n    component\n    loss\n    width\n    __typename\n  }\n  removal {\n    method\n    thickness\n    component\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment Imaging on Imaging {\n  detector\n  magnification {\n    value\n    source\n    missing\n    __typename\n  }\n  pixelAtSample {\n    value\n    source\n    missing\n    __typename\n  }\n  numericalAperture {\n    value\n    source\n    missing\n    __typename\n  }\n  resolution {\n    value\n    source\n    missing\n    __typename\n  }\n  scanMagnification {\n    value\n    source\n    missing\n    __typename\n  }\n  contradicts\n  __typename\n}\n\nfragment LightPath on LightPath {\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  elements {\n    ...PathPiece\n    slot\n    slots {\n      name\n      holds {\n        ...PathPiece\n        __typename\n      }\n      __typename\n    }\n    empty\n    active {\n      ...PathPiece\n      __typename\n    }\n    holds {\n      ...PathPiece\n      __typename\n    }\n    __typename\n  }\n  edges {\n    source\n    target\n    roles\n    photons\n    via\n    distance\n    focused\n    medium\n    field\n    thickness\n    incidence\n    __typename\n  }\n  stated {\n    kind\n    trust\n    basis\n    detector\n    x\n    y\n    pinhole\n    airy\n    wavelength\n    __typename\n  }\n  __typename\n}\n\nfragment MicroscopeState on OptikitStateGraph {\n  instrument\n  elements {\n    ...ElementState\n    __typename\n  }\n  beams {\n    edge\n    wavelength\n    power\n    polarization\n    __typename\n  }\n  stage {\n    x\n    y\n    z\n    __typename\n  }\n  focus\n  temperature\n  humidity\n  co2\n  scan {\n    dwellTime\n    zoom\n    averaging\n    bidirectional\n    __typename\n  }\n  channel {\n    excitation\n    emission\n    detection {\n      min\n      max\n      __typename\n    }\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment MrState on MrStateGraph {\n  fieldStrength\n  imagingFrequency\n  nucleus\n  pulseTrain {\n    ...MrPulseTrain\n    __typename\n  }\n  sequence\n  sequenceName\n  acquisition\n  repetitionTime\n  echoTime\n  inversionTime\n  flipAngle\n  phaseEncoding {\n    axis\n    reversed\n    __typename\n  }\n  sliceEncoding {\n    axis\n    reversed\n    __typename\n  }\n  totalReadoutTime\n  inPlaneAcceleration\n  multibandFactor\n  diffusion {\n    bValue\n    direction\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment RigState on RigStateGraph {\n  mode\n  holdingPotential\n  holdingCurrent\n  seriesResistance\n  membraneCapacitance\n  temperature\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment AnchorState on CoordinateAnchor {\n  id\n  coordinates\n  microscope {\n    state {\n      ...MicroscopeState\n      __typename\n    }\n    lightPath {\n      ...LightPath\n      __typename\n    }\n    imaging {\n      ...Imaging\n      __typename\n    }\n    __typename\n  }\n  rig {\n    state {\n      ...RigState\n      __typename\n    }\n    __typename\n  }\n  mr {\n    state {\n      ...MrState\n      __typename\n    }\n    __typename\n  }\n  ct {\n    state {\n      ...CtState\n      __typename\n    }\n    __typename\n  }\n  em {\n    wavelength\n    state {\n      ...EmState\n      __typename\n    }\n    __typename\n  }\n  acquisitionMetadata {\n    metadata\n    __typename\n  }\n  acquisitionWindow {\n    start\n    end\n    __typename\n  }\n  channelLabel {\n    label\n    __typename\n  }\n  positionLabel {\n    label\n    __typename\n  }\n  __typename\n}'
        name = 'AnchorState'
        type = 'CoordinateAnchor'

class RecordedWith(MikroFetchable, BaseModel):
    """What a dataset was recorded with: every part, and how they were connected"""
    typename: Literal['RecordedWith'] = Field(alias='__typename', default='RecordedWith', exclude=True)
    id: ID
    'Its id'
    kind: InstrumentKind
    'What sort of instrument it was'
    parts: tuple[Part, ...]
    'The hardware its elements are, by their names'
    light_path: LightPath | None = Field(default=None, alias='lightPath')
    'Every element the light could meet and every way it could go. No element says how it was set: the `recording` does. Null when no light path recorded it'
    mr: RecordedMr | None = Field(default=None)
    'The MR scanner and the sequence it played. Null for any other instrument'
    em: RecordedEm | None = Field(default=None)
    'The electron microscope. Null for any other instrument'
    ct: RecordedCt | None = Field(default=None)
    'The CT scanner. Null for any other instrument'
    rig: RecordedRig | None = Field(default=None)
    'The electrophysiology rig. Null for any other instrument'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for RecordedWith"""
        document = 'fragment ElementConfig on ElementConfig {\n  wavelength\n  power\n  intensity\n  repetitionRate\n  pulseWidth\n  pulseDelay\n  band {\n    min\n    max\n    __typename\n  }\n  transmission\n  mode\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  gate {\n    delay\n    width\n    __typename\n  }\n  deadTime\n  timeResolution\n  zoom\n  dwellTime\n  averaging\n  bidirectional\n  focus\n  correctionCollar\n  iris\n  diameter\n  innerDiameter\n  angle\n  period\n  phase\n  frequency\n  position {\n    x\n    y\n    z\n    __typename\n  }\n  temperature\n  humidity\n  co2\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment Nominal on Nominal {\n  wavelength\n  bandwidth\n  tunable {\n    min\n    max\n    __typename\n  }\n  lampType\n  focalLength\n  numericalAperture\n  magnification\n  designTubeLength\n  immersion\n  workingDistance\n  bands {\n    min\n    max\n    __typename\n  }\n  reflects\n  pixelSize\n  width\n  height\n  retardance\n  vortexCharge\n  lineSpacing\n  freeSpectralRange\n  elements\n  modes\n  __typename\n}\n\nfragment PathPiece on LightPathElement {\n  id\n  kind\n  subkind\n  label\n  behaviour\n  customKind\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  nominal {\n    ...Nominal\n    __typename\n  }\n  config {\n    ...ElementConfig\n    __typename\n  }\n  __typename\n}\n\nfragment LightPath on LightPath {\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  elements {\n    ...PathPiece\n    slot\n    slots {\n      name\n      holds {\n        ...PathPiece\n        __typename\n      }\n      __typename\n    }\n    empty\n    active {\n      ...PathPiece\n      __typename\n    }\n    holds {\n      ...PathPiece\n      __typename\n    }\n    __typename\n  }\n  edges {\n    source\n    target\n    roles\n    photons\n    via\n    distance\n    focused\n    medium\n    field\n    thickness\n    incidence\n    __typename\n  }\n  stated {\n    kind\n    trust\n    basis\n    detector\n    x\n    y\n    pinhole\n    airy\n    wavelength\n    __typename\n  }\n  __typename\n}\n\nfragment Part on Part {\n  id\n  key\n  kind\n  label\n  manufacturer\n  model\n  serialNumber\n  createdAt\n  standsFor {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nfragment RecordedCt on CtRecording {\n  acquisition\n  contrastAgent\n  reconstruction {\n    id\n    method\n    __typename\n  }\n  hardware {\n    components {\n      id\n      kind\n      label\n      manufacturer\n      model\n      serialNumber\n      ... on CtTube {\n        anode\n      }\n      ... on CtFilter {\n        material\n        thickness\n      }\n      ... on CtGantry {\n        bore\n      }\n      ... on CtDetector {\n        detectorType\n        rows\n        pixelSize\n      }\n      ... on CtCustomComponent {\n        customKind\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment RecordedEm on EmRecording {\n  mode\n  specimen {\n    id\n    label\n    sectioning\n    __typename\n  }\n  hardware {\n    components {\n      id\n      kind\n      label\n      manufacturer\n      model\n      serialNumber\n      ... on EmSource {\n        emitter\n        material\n        energySpread\n      }\n      ... on EmLens {\n        role\n        sphericalAberration\n        chromaticAberration\n        focalLength\n      }\n      ... on EmAperture {\n        role\n        diameter\n      }\n      ... on EmCorrector {\n        role\n        corrects\n      }\n      ... on EmMonochromator {\n        energySpread\n      }\n      ... on EmEnergyFilter {\n        inColumn\n      }\n      ... on EmDetector {\n        detectorType\n        pixelSize\n        modes\n      }\n      ... on EmStage {\n        maxTilt\n        cryo\n      }\n      ... on EmIonColumn {\n        species\n      }\n      ... on EmCustomComponent {\n        customKind\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment RecordedMr on MrRecording {\n  hardware {\n    components {\n      id\n      kind\n      label\n      manufacturer\n      model\n      serialNumber\n      ... on MrMagnet {\n        fieldStrength\n        bore\n      }\n      ... on MrGradient {\n        maxAmplitude\n        maxSlewRate\n      }\n      ... on MrCoil {\n        coilType\n        transmits\n        receives\n        channels\n      }\n      ... on MrCustomComponent {\n        customKind\n      }\n      __typename\n    }\n    __typename\n  }\n  sequence {\n    id\n    name\n    families\n    acquisition\n    nucleus\n    steadyState\n    without\n    phaseEncoding {\n      axis\n      reversed\n      __typename\n    }\n    sliceEncoding {\n      axis\n      reversed\n      __typename\n    }\n    steps {\n      id\n      kind\n      component\n      inferred\n      preparation\n      trajectory\n      partialFourier\n      spoiling\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment RecordedRig on RigRecording {\n  hardware {\n    components {\n      id\n      kind\n      label\n      manufacturer\n      model\n      serialNumber\n      ... on RigElectrode {\n        electrodeType\n        resistance\n        contacts\n        filling\n      }\n      ... on RigDigitizer {\n        bits\n      }\n      ... on RigCustomComponent {\n        customKind\n      }\n      __typename\n    }\n    connections {\n      source\n      target\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment RecordedWith on RecordedWith {\n  id\n  kind\n  parts {\n    ...Part\n    __typename\n  }\n  lightPath {\n    ...LightPath\n    __typename\n  }\n  mr {\n    ...RecordedMr\n    __typename\n  }\n  em {\n    ...RecordedEm\n    __typename\n  }\n  ct {\n    ...RecordedCt\n    __typename\n  }\n  rig {\n    ...RecordedRig\n    __typename\n  }\n  __typename\n}'
        name = 'RecordedWith'
        type = 'RecordedWith'

class ReadoutAtHeld(BaseModel):
    """How one block held a part, seen from a read"""
    typename: Literal['HeldAt'] = Field(alias='__typename', default='HeldAt', exclude=True)
    block: int
    "The place of the block that held it in the recording's `blocks`"
    part: ID
    "The part's id in `recordedWith`"
    kind: SettingsKind
    'What kind of part it is'
    relation: HeldRelation
    'How it stands to the read'
    role: LightRole | None = Field(default=None)
    'What the light was for'
    duration: SettingAt | None = Field(default=None)
    'For how long. Null: as long as what is in the block'
    settings: tuple[SettingAt, ...]
    'How it was set, less what a block closer to the read holds differently. Empty: only that it was used'
    model_config = ConfigDict(frozen=True)

class ReadoutAt(MikroFetchable, BaseModel):
    """One read that made a position, and what was so meanwhile"""
    typename: Literal['ReadoutAt'] = Field(alias='__typename', default='ReadoutAt', exclude=True)
    block: int
    "The read's place in the recording's `blocks`"
    part: ID | None = Field(default=None)
    'The id in `recordedWith` of what made the data. Null: nobody said'
    start: datetime | None = Field(default=None)
    'When it began; the first time, if a loop the data does not show repeated it. Null when nobody said, or the position leaves out an axis it needs'
    end: datetime | None = Field(default=None)
    'When it was over, the last time. Null when nobody said'
    after: Duration | None = Field(default=None)
    "How long after the recording's start it began, whether or not anyone said when that was"
    duration: SettingAt | None = Field(default=None)
    'How long one readout took'
    needs: tuple[str, ...]
    'The axes the position left out along which this read made only some positions'
    unsaid: tuple[str, ...]
    'The axes nobody said how it went through'
    held: tuple[ReadoutAtHeld, ...]
    'What was held, the closest to the read first'
    light_path: LightPath | None = Field(default=None, alias='lightPath')
    'What the light met on its way to this read, each element as it was set: worked out from what was held around it and together with it. Null when no light path recorded it, or nothing was used'
    imaging: tuple[Imaging, ...]
    'What the detector saw -- magnification, pixel at the sample, resolution -- calculated from `lightPath`'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for ReadoutAt"""
        document = 'fragment ElementConfig on ElementConfig {\n  wavelength\n  power\n  intensity\n  repetitionRate\n  pulseWidth\n  pulseDelay\n  band {\n    min\n    max\n    __typename\n  }\n  transmission\n  mode\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  gate {\n    delay\n    width\n    __typename\n  }\n  deadTime\n  timeResolution\n  zoom\n  dwellTime\n  averaging\n  bidirectional\n  focus\n  correctionCollar\n  iris\n  diameter\n  innerDiameter\n  angle\n  period\n  phase\n  frequency\n  position {\n    x\n    y\n    z\n    __typename\n  }\n  temperature\n  humidity\n  co2\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment Nominal on Nominal {\n  wavelength\n  bandwidth\n  tunable {\n    min\n    max\n    __typename\n  }\n  lampType\n  focalLength\n  numericalAperture\n  magnification\n  designTubeLength\n  immersion\n  workingDistance\n  bands {\n    min\n    max\n    __typename\n  }\n  reflects\n  pixelSize\n  width\n  height\n  retardance\n  vortexCharge\n  lineSpacing\n  freeSpectralRange\n  elements\n  modes\n  __typename\n}\n\nfragment PathPiece on LightPathElement {\n  id\n  kind\n  subkind\n  label\n  behaviour\n  customKind\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  nominal {\n    ...Nominal\n    __typename\n  }\n  config {\n    ...ElementConfig\n    __typename\n  }\n  __typename\n}\n\nfragment Imaging on Imaging {\n  detector\n  magnification {\n    value\n    source\n    missing\n    __typename\n  }\n  pixelAtSample {\n    value\n    source\n    missing\n    __typename\n  }\n  numericalAperture {\n    value\n    source\n    missing\n    __typename\n  }\n  resolution {\n    value\n    source\n    missing\n    __typename\n  }\n  scanMagnification {\n    value\n    source\n    missing\n    __typename\n  }\n  contradicts\n  __typename\n}\n\nfragment LightPath on LightPath {\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  elements {\n    ...PathPiece\n    slot\n    slots {\n      name\n      holds {\n        ...PathPiece\n        __typename\n      }\n      __typename\n    }\n    empty\n    active {\n      ...PathPiece\n      __typename\n    }\n    holds {\n      ...PathPiece\n      __typename\n    }\n    __typename\n  }\n  edges {\n    source\n    target\n    roles\n    photons\n    via\n    distance\n    focused\n    medium\n    field\n    thickness\n    incidence\n    __typename\n  }\n  stated {\n    kind\n    trust\n    basis\n    detector\n    x\n    y\n    pinhole\n    airy\n    wavelength\n    __typename\n  }\n  __typename\n}\n\nfragment SettingAt on SettingAt {\n  name\n  quantity\n  number\n  text\n  flag\n  knownBy\n  needs\n  lookup {\n    dataset\n    axes\n    indices\n    __typename\n  }\n  __typename\n}\n\nfragment ReadoutAt on ReadoutAt {\n  block\n  part\n  start\n  end\n  after\n  duration {\n    ...SettingAt\n    __typename\n  }\n  needs\n  unsaid\n  held {\n    block\n    part\n    kind\n    relation\n    role\n    duration {\n      ...SettingAt\n      __typename\n    }\n    settings {\n      ...SettingAt\n      __typename\n    }\n    __typename\n  }\n  lightPath {\n    ...LightPath\n    __typename\n  }\n  imaging {\n    ...Imaging\n    __typename\n  }\n  __typename\n}'
        name = 'ReadoutAt'
        type = 'ReadoutAt'

class RecordingStated(BaseModel):
    """What the machine states about its own doing that is no part's setting"""
    typename: Literal['Claim'] = Field(alias='__typename', default='Claim', exclude=True)
    kind: ClaimKind
    'What it claims'
    name: str | None = Field(default=None)
    'What the maker calls it, when it is an OTHER'
    part: ID | None = Field(default=None)
    'The id in `recordedWith` of the part it is about, if it is about one'
    value: AxisValue
    'What it says it was'
    model_config = ConfigDict(frozen=True)

class RecordingBlocksBase(BaseModel):
    """One block of a recording. They are listed as they were said, each before what is in it. A client that does not know a block's type says that there is something it cannot show"""
    model_config = ConfigDict(frozen=True)

class RecordingBlocksBaseRecordedGroup(RecordedBlockRecordedGroup, RecordingBlocksBase, BaseModel):
    """Several blocks as one"""
    typename: Literal['RecordedGroup'] = Field(alias='__typename', default='RecordedGroup', exclude=True)

class RecordingBlocksBaseRecordedHold(RecordedBlockRecordedHold, RecordingBlocksBase, BaseModel):
    """Settings that were kept, for a `duration` or while everything in it ran"""
    typename: Literal['RecordedHold'] = Field(alias='__typename', default='RecordedHold', exclude=True)

class RecordingBlocksBaseRecordedLoop(RecordedBlockRecordedLoop, RecordingBlocksBase, BaseModel):
    """Repeats what is in it"""
    typename: Literal['RecordedLoop'] = Field(alias='__typename', default='RecordedLoop', exclude=True)

class RecordingBlocksBaseRecordedRead(RecordedBlockRecordedRead, RecordingBlocksBase, BaseModel):
    """A detector making data"""
    typename: Literal['RecordedRead'] = Field(alias='__typename', default='RecordedRead', exclude=True)

class RecordingBlocksBaseCatchAll(RecordedBlockCatch, RecordingBlocksBase, BaseModel):
    """Catch all class for RecordingBlocksBase"""
    typename: str = Field(alias='__typename', exclude=True)

class Recording(MikroFetchable, BaseModel):
    """How a dataset was recorded: what was held, repeated and read, and when. What nobody mentioned is not known; it was not necessarily off"""
    typename: Literal['Recording'] = Field(alias='__typename', default='Recording', exclude=True)
    id: ID
    'Its id'
    started_at: datetime | None = Field(default=None, alias='startedAt')
    'When it began; every time in it counts from here. Null: nobody said'
    ended_at: datetime | None = Field(default=None, alias='endedAt')
    'When it was over, as somebody said it. Null: nobody said'
    stated: tuple[RecordingStated, ...]
    'What the machine states about its own doing: a dose, the angle its light met the sample at'
    blocks: tuple[Annotated[RecordingBlocksBaseRecordedGroup | RecordingBlocksBaseRecordedHold | RecordingBlocksBaseRecordedLoop | RecordingBlocksBaseRecordedRead, Field(discriminator='typename')] | RecordingBlocksBaseCatchAll, ...]
    'Its blocks, each before what is in it: a tree, by their `parent`'
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Recording"""
        document = 'fragment AddedAxisValue on AxisValue {\n  ...PlainAxisValue\n  ... on PiecesValue {\n    knownBy\n    pieces {\n      where {\n        axis\n        start\n        stop\n      }\n      value {\n        ...PlainAxisValue\n      }\n    }\n  }\n  __typename\n}\n\nfragment KeptPositions on Slice {\n  axis\n  start\n  stop\n  step\n  __typename\n}\n\nfragment PieceAxisValue on AxisValue {\n  ...PlainAxisValue\n  ... on SumValue {\n    knownBy\n    values {\n      ...AddedAxisValue\n    }\n  }\n  __typename\n}\n\nfragment PlainAxisValue on AxisValue {\n  ... on ConstantValue {\n    knownBy\n    quantity\n    number\n    text\n    flag\n  }\n  ... on LinearValue {\n    knownBy\n    axis\n    start\n    stop\n    step\n  }\n  ... on ListValue {\n    knownBy\n    axes\n    numbers\n    unit\n    texts\n    flags\n  }\n  ... on LookupValue {\n    knownBy\n    dataset\n    axes\n    unit\n    low\n    high\n  }\n  __typename\n}\n\nfragment StatedSettings on HeldSettings {\n  part\n  kind\n  settings {\n    name\n    value {\n      ...AxisValue\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment AxisValue on AxisValue {\n  ...PlainAxisValue\n  ... on SumValue {\n    knownBy\n    values {\n      ...AddedAxisValue\n    }\n  }\n  ... on PiecesValue {\n    knownBy\n    pieces {\n      where {\n        axis\n        start\n        stop\n      }\n      value {\n        ...PieceAxisValue\n      }\n    }\n  }\n  __typename\n}\n\nfragment RecordedBlock on RecordedBlock {\n  index\n  parent\n  kind\n  where {\n    ...KeptPositions\n    __typename\n  }\n  at {\n    ...AxisValue\n    __typename\n  }\n  ... on RecordedLoop {\n    how\n    combined\n    over {\n      ...KeptPositions\n    }\n    name\n    times\n    ordered\n    every {\n      ...AxisValue\n    }\n    starts {\n      ...AxisValue\n    }\n  }\n  ... on RecordedHold {\n    how\n    combined\n    role\n    settings {\n      ...StatedSettings\n    }\n    duration {\n      ...AxisValue\n    }\n  }\n  ... on RecordedRead {\n    part\n    gives\n    into {\n      ...KeptPositions\n    }\n    settings {\n      ...StatedSettings\n    }\n    duration {\n      ...AxisValue\n    }\n    measuredAt {\n      ...AxisValue\n    }\n  }\n  ... on RecordedGroup {\n    how\n    combined\n  }\n  __typename\n}\n\nfragment Recording on Recording {\n  id\n  startedAt\n  endedAt\n  stated {\n    kind\n    name\n    part\n    value {\n      ...AxisValue\n      __typename\n    }\n    __typename\n  }\n  blocks {\n    ...RecordedBlock\n    __typename\n  }\n  __typename\n}'
        name = 'Recording'
        type = 'Recording'

class AtlasSpecies(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class AtlasFrame(CoordinateSystemTrait, BaseModel):
    """A named coordinate space: a node in the transformation graph. Its axes are ordered, and that order is the order of the array's dimensions"""
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class Atlas(MikroFetchable, BaseModel):
    """An atlas: a shared frame, the volumes registered into it, and the structure table its annotation volumes key"""
    __identifier__: ClassVar[Literal['@mikro/atlas']] = '@mikro/atlas'
    typename: Literal['Atlas'] = Field(alias='__typename', default='Atlas', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    version: str | None = Field(default=None)
    description: str | None = Field(default=None)
    source: str | None = Field(default=None)
    reference: str | None = Field(default=None)
    species: AtlasSpecies | None = Field(default=None)
    'The kind of specimen it maps (Mouse)'
    frame: AtlasFrame
    'The shared space samples align to'
    structure_table: TableDataset | None = Field(default=None, alias='structureTable')
    'One row per structure; its INDEX axis is the structure space, its PARENT column the tree'
    volumes: tuple[AtlasVolume, ...]
    model_config = ConfigDict(frozen=True)

    class Meta:
        """Meta class for Atlas"""
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ParquetStore on ParquetStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment AtlasVolume on AtlasVolume {\n  id\n  role\n  resolution\n  dataset {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment TableDataset on TableDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  store {\n    ...ParquetStore\n    __typename\n  }\n  columns {\n    id\n    order\n    name\n    dtype\n    role\n    axisType\n    unit\n    longName\n    references {\n      id\n      __typename\n    }\n    nodeReferences {\n      id\n      __typename\n    }\n    variesOver\n    bounds {\n      axis\n      side\n      __typename\n    }\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  axisNames\n  provenanceMetadata\n  visualizations {\n    __typename\n    id\n    name\n  }\n  __typename\n}\n\nfragment Atlas on Atlas {\n  descriptors\n  id\n  name\n  version\n  description\n  source\n  reference\n  species {\n    id\n    key\n    __typename\n  }\n  frame {\n    id\n    name\n    __typename\n  }\n  structureTable {\n    ...TableDataset\n    __typename\n  }\n  volumes {\n    ...AtlasVolume\n    __typename\n  }\n  __typename\n}'
        name = 'Atlas'
        type = 'Atlas'
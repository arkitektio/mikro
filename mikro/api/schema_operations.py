from datetime import datetime
from kanne.scalars import Length
from mikro.scalars import DerivationKey, RGBAColor
from mikro.traits import AnnotationTrait, ChartTrait, CoordinateSystemTrait, DataArrayTrait, DatasetTrait, FileTrait, GridTrait, HasParquestStoreTrait, HasParquetStoreAccesor, HasZarrStoreAccessor, Lensable, MeshCollectionTrait, NetworkCollectionTrait, SceneTrait, SparseDatasetTrait, TableDatasetLensTrait, TransformationTrait
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Any, ClassVar, Literal
from .schema_base import GraphQLDefault
from .schema_enums import AnnotationKind, ChannelEvidence, ColorMap, DerivedPick, EntityGraphEdgeKind, EntityGraphLineage, HopCardinality, KindSource, LensKind, LineageNodeKind, PlacementValidity, ScalarKeyTier, TransformKind
from .schema_fragments import AnchorState, Animation, Annotation, AnnotationCollection, AnnotationLens, AnnotationSource, ArchivedProject, ArrayDataset, ArrayLens, Atlas, AtlasVolume, BigFileAccessGrant, BigFileStore, BigFileUploadGrant, Chart, ChartLayerAnnotationChartLayer, ChartLayerCatch, ChartLayerDistributionChartLayer, ChartLayerPointsChartLayer, ChartLayerSeriesChartLayer, ChartLayerTraceChartLayer, ClassMention, ClassMentionLink, Collaboration, ColorByOption, Comment, CommentThread, CoordinateSystem, CuratedEntity, DeletePreflight, Entity, EntityGraph, EntityKind, Event, FabriksAccessGrant, FabriksStore, FabriksUploadGrant, File, FilterByOption, Fixture, FixtureLens, Folder, Grid, GridLayerCatch, GridLayerCellsGridLayer, GridLayerHeatmapGridLayer, ImportPlan, ImportReport, InstanceMention, Instrument, KindShape, KonnektionAccessGrant, KonnektionStore, KonnektionUploadGrant, KulisseAccessGrant, KulisseStore, KulisseUploadGrant, LayerAnnotationLayer, LayerCatch, LayerFixtureLayer, LayerImageLayer, LayerIntensityLayer, LayerLabelLayer, LayerMeshLayer, LayerNetworkLayer, LayerPhasorLayer, LayerPointLayer, LayerRgbLayer, LayerTrackLayer, LayerVectorLayer, LensPlacement, Lineage, LineageExport, LineageManifest, MarkingOption, MeasuredNode, MediaAccessGrant, MediaStore, MediaUploadGrant, MentionLink, MeshCollection, MeshLens, NetworkCollection, NetworkLens, ParquetAccessGrant, ParquetStore, ParquetUploadGrant, Part, PhasorCalibration, PhasorHistogram, PlannedEvent, Project, ProjectDesign, Protocol, ReadoutAt, ReadoutMeasure, ReadoutPage, RecordedWith, Recording, RootNode, ScalarDataset, Scale, ScaleRoute, Scene, SceneSnapshot, ScheduleTemplate, Setup, SparseDataset, SparseLens, SparseStore, SparseUploadGrant, SpecimenFrame, Stock, StockCheck, Subject, TableDataset, TableLens, TransformationAffineTransformation, TransformationByDimensionTransformation, TransformationCatch, TransformationIdentityTransformation, TransformationMapAxisTransformation, TransformationRotationTransformation, TransformationScaleTransformation, TransformationSequenceTransformation, TransformationTranslationTransformation, TransformationUnmappableTransformation, TrustedHub, WorkflowShare, ZarrAccessGrant, ZarrStore, ZarrUploadGrant
from .schema_inputs import AddAtlasVolumeInput, AddManyToCollaborationInput, AnimationFilter, AnnotationCollectionFilter, AnnotationFilter, ApplyScheduleInput, ArchiveProjectInput, ArrayDatasetFilter, AtlasFilter, AutoVisualizeInput, BindSetupFrameInput, BindSpecimenFrameInput, ChangeFolderInput, ChartFilter, ChartLayerFilter, ClaimAtlasStructureInput, ClassMentionFilter, ClearCoordinateSystemInput, ClearSceneInput, CollaborationObjectInput, ColumnOptionFilter, CommitImportInput, CoordinateAnchorFilter, CoordinateInput, CoordinateSystemFilter, CreateAnimationInput, CreateAnnotationChartLayerInput, CreateAnnotationCollectionInput, CreateAnnotationInput, CreateAnnotationLayerInput, CreateAnnotationLensInput, CreateAnnotationsInput, CreateArrayDatasetInput, CreateAtlasInput, CreateCellsGridLayerInput, CreateChartFromCoordinateSystemInput, CreateChartInput, CreateClassMentionInput, CreateCommentInput, CreateCoordinateAnchorInput, CreateCoordinateSystemInput, CreateDerivedAnnotationCollectionInput, CreateDerivedArrayDatasetInput, CreateDerivedFixtureInput, CreateDerivedMeshCollectionInput, CreateDerivedNetworkCollectionInput, CreateDerivedSparseDatasetInput, CreateDerivedTableDatasetInput, CreateDistributionChartLayerInput, CreateEntityInput, CreateFixtureInput, CreateFixtureLayerInput, CreateFixtureLensInput, CreateFolderInput, CreateGridFromCoordinateSystemInput, CreateGridInput, CreateHeatmapGridLayerInput, CreateInstanceMentionInput, CreateIntensityLayerInput, CreateLabelLayerInput, CreateLayerInput, CreateLensInput, CreateMeshCollectionInput, CreateMeshLayerInput, CreateMeshLensInput, CreateNetworkCollectionInput, CreateNetworkLayerInput, CreateNetworkLensInput, CreatePhasorCalibrationInput, CreatePhasorHistogramInput, CreatePhasorLayerInput, CreatePlannedEventInput, CreatePointLayerInput, CreatePointsChartLayerInput, CreateProjectInput, CreateProtocolInput, CreateRgbLayerInput, CreateScalarDatasetsInput, CreateSceneFromCoordinateSystemInput, CreateSceneFromLensInput, CreateSceneInput, CreateScheduleTemplateInput, CreateSeriesChartLayerInput, CreateSetupInput, CreateSparseDatasetInput, CreateSparseLensInput, CreateTableDatasetInput, CreateTableLensInput, CreateTablePlotInput, CreateTraceChartLayerInput, CreateTrackLayerInput, CreateTransformationInput, CreateVolumeLayerInput, DataArrayFilter, DeleteAnimationInput, DeleteAnnotationCollectionInput, DeleteAnnotationInput, DeleteArrayDatasetInput, DeleteAtlasInput, DeleteChartInput, DeleteChartLayerInput, DeleteCoordinateSystemInput, DeleteEntityInput, DeleteEntityKindInput, DeleteEventInput, DeleteFixtureInput, DeleteGridInput, DeleteGridLayerInput, DeleteLayerInput, DeleteLensInput, DeleteMentionInput, DeleteMeshCollectionInput, DeleteNetworkCollectionInput, DeletePlannedEventInput, DeleteProjectInput, DeleteProtocolInput, DeleteRegistrationInput, DeleteScalarDatasetInput, DeleteSceneInput, DeleteSceneSnapshotInput, DeleteScheduleTemplateInput, DeleteSparseDatasetInput, DeleteStockCheckInput, DeleteTableDatasetInput, DeleteTransformationInput, DescriptorConstraintInput, DesignProjectInput, EmHardwareInput, EnsureEntityKindInput, EntityFilter, EntityGraphEventFilter, EntityGraphPartnerFilter, EntityGraphRootInput, EntityKindFilter, EventFilter, ExportLineageInput, FinishBigFileUploadInput, FinishFabriksUploadInput, FinishKonnektionUploadInput, FinishKulisseUploadInput, FinishMediaUploadInput, FinishParquetUploadInput, FinishSparseUploadInput, FinishZarrUploadInput, FitsConstraintInput, FixtureFilter, FromFileLike, GridFilter, InstanceMentionFilter, InstrumentInput, LayerFilter, LensFilter, LineageRootInput, LineageStepInput, MeasuredArrayDatasetFilter, MeasuredRootFilter, MentionLabelsInput, MeshCollectionFilter, MoveClassMentionInput, MoveInstanceMentionInput, MrHardwareInput, NetworkCollectionFilter, OffsetPaginationInput, PartFilter, PinProjectInput, PinSceneSnapshotInput, PlannedEventFilter, ProjectBlindInput, ProjectFilter, ProjectMembersInput, ProtocolFilter, ReadoutDraftInput, RecordEventInput, RecordReadoutExportInput, RecordStockCheckInput, RefreshUploadInput, RemoveAtlasVolumeInput, ReorderLayersInput, RequestBigFileAccessInput, RequestBigFileUploadInput, RequestFabriksAccessInput, RequestKonnektionAccessInput, RequestKulisseAccessInput, RequestKulisseUploadInput, RequestMediaAccessInput, RequestMediaUploadInput, RequestParquetAccessInput, RequestParquetUploadInput, RequestZarrAccessInput, RequestZarrUploadInput, ResolveCommentInput, RevertInput, RootFilter, ScalarDatasetFilter, ScalarInput, SceneSnapshotFilter, SceneSnapshotInput, SetDefaultDisplayInput, SetKindContainsInput, SetKindFeaturesInput, SetLensDefaultSceneInput, SetPartOfInput, SetPlannedEventStatusInput, SetPositionLabelInput, SetProjectReadoutInput, SetReferenceInput, SetupFilter, ShareWorkflowInput, StateRecordingInput, TableDatasetFilter, TransformationFilter, TrustHubInput, UnarchiveProjectInput, UnbindSetupFrameInput, UnbindSpecimenFrameInput, UpdateAnimationInput, UpdateAnnotationInput, UpdateAnnotationLayerInput, UpdateAtlasInput, UpdateChartInput, UpdateChartLayerInput, UpdateCommentInput, UpdateCoordinateSystemInput, UpdateDistributionChartLayerInput, UpdateEntityInput, UpdateEntityKindInput, UpdateEventInput, UpdateFixtureLayerInput, UpdateGridInput, UpdateGridLayerInput, UpdateInstrumentInput, UpdateLabelLayerInput, UpdateMeshLayerInput, UpdateNetworkLayerInput, UpdatePlannedEventInput, UpdatePointLayerInput, UpdatePointsChartLayerInput, UpdateProjectInput, UpdateProtocolInput, UpdateSceneInput, UpdateScheduleTemplateInput, UpdateSeriesChartLayerInput, UpdateSetupInput, UpdateSparseDatasetInput, UpdateTableDatasetInput, UpdateTraceChartLayerInput, UpdateTrackLayerInput, UpdateTransformationInput, WindowInput

class CreateCoordinateAnchorMutation(BaseModel):
    """ Attach spokes after ingest. An anchor already at these coordinates is reused, and a
 spoke stated again replaces the earlier one."""
    create_coordinate_anchor: AnchorState = Field(alias='createCoordinateAnchor')
    'Attach metadata spokes to an array, table or sparse dataset after ingest: a microscope, rig, MRI or CT scanner or electron microscope state, OME or acquisition metadata, a value histogram, a channel label or a light path, pinned to some of its coordinates. Get-or-create on (container, coordinates): a second call at the same coordinates adds its spokes to the one anchor, and a spoke stated twice is replaced'

    class Arguments(BaseModel):
        """Arguments for CreateCoordinateAnchor """
        input: CreateCoordinateAnchorInput

    class Meta:
        """Meta class for CreateCoordinateAnchor """
        document = 'fragment ElementConfig on ElementConfig {\n  wavelength\n  power\n  intensity\n  repetitionRate\n  pulseWidth\n  pulseDelay\n  band {\n    min\n    max\n    __typename\n  }\n  transmission\n  mode\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  gate {\n    delay\n    width\n    __typename\n  }\n  deadTime\n  timeResolution\n  zoom\n  dwellTime\n  averaging\n  bidirectional\n  focus\n  correctionCollar\n  iris\n  diameter\n  innerDiameter\n  angle\n  period\n  phase\n  frequency\n  position {\n    x\n    y\n    z\n    __typename\n  }\n  temperature\n  humidity\n  co2\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment Nominal on Nominal {\n  wavelength\n  bandwidth\n  tunable {\n    min\n    max\n    __typename\n  }\n  lampType\n  focalLength\n  numericalAperture\n  magnification\n  designTubeLength\n  immersion\n  workingDistance\n  bands {\n    min\n    max\n    __typename\n  }\n  reflects\n  pixelSize\n  width\n  height\n  retardance\n  vortexCharge\n  lineSpacing\n  freeSpectralRange\n  elements\n  modes\n  __typename\n}\n\nfragment DeviceState on DeviceState {\n  label\n  kind\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment ElementState on ElementState {\n  element\n  kind\n  engaged\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  on\n  power\n  wavelength\n  repetitionRate\n  intensity\n  open\n  transmission\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  correctionCollar\n  iris\n  focalLength\n  transmittance\n  tiltX\n  tiltY\n  rFraction\n  diameter\n  angle\n  retardance\n  __typename\n}\n\nfragment MrPulseTrain on MrPulseTrain {\n  averages\n  steadyState\n  without\n  steps {\n    __typename\n    kind\n    at\n    duration\n    component\n    inferred\n    ... on MrPrepareStep {\n      preparation\n      flipAngle\n    }\n    ... on MrExciteStep {\n      flipAngle\n      variableFlipAngle\n      thickness\n    }\n    ... on MrRefocusStep {\n      flipAngle\n    }\n    ... on MrDiffuseStep {\n      gradientDuration\n      gradientSeparation\n    }\n    ... on MrReadStep {\n      trajectory\n      pixelBandwidth\n      echoTrainLength\n      partialFourier\n      partialFourierFraction\n    }\n    ... on MrSpoilStep {\n      spoiling\n    }\n  }\n  __typename\n}\n\nfragment PathPiece on LightPathElement {\n  id\n  kind\n  subkind\n  label\n  behaviour\n  customKind\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  nominal {\n    ...Nominal\n    __typename\n  }\n  config {\n    ...ElementConfig\n    __typename\n  }\n  __typename\n}\n\nfragment CtState on CtStateGraph {\n  tubeVoltage\n  tubeCurrent\n  exposureTime\n  exposure\n  acquisition\n  pitch\n  gantryTilt\n  sliceThickness\n  convolutionKernel\n  focalSpot\n  sourceToDetector\n  sourceToIsocenter\n  projections\n  doseIndex\n  contrastAgent\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment EmState on EmStateGraph {\n  mode\n  accelerationVoltage\n  stageBias\n  beamCurrent\n  convergenceAngle\n  defocus\n  magnification\n  cameraLength\n  workingDistance\n  dose\n  doseRate\n  dwellTime\n  exposureTime\n  frames\n  chamberPressure\n  temperature\n  stage {\n    x\n    y\n    z\n    tilt\n    secondTilt\n    rotation\n    __typename\n  }\n  detection {\n    signal\n    component\n    innerAngle\n    outerAngle\n    counting\n    __typename\n  }\n  energyWindow {\n    component\n    loss\n    width\n    __typename\n  }\n  removal {\n    method\n    thickness\n    component\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment Imaging on Imaging {\n  detector\n  magnification {\n    value\n    source\n    missing\n    __typename\n  }\n  pixelAtSample {\n    value\n    source\n    missing\n    __typename\n  }\n  numericalAperture {\n    value\n    source\n    missing\n    __typename\n  }\n  resolution {\n    value\n    source\n    missing\n    __typename\n  }\n  scanMagnification {\n    value\n    source\n    missing\n    __typename\n  }\n  contradicts\n  __typename\n}\n\nfragment LightPath on LightPath {\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  elements {\n    ...PathPiece\n    slot\n    slots {\n      name\n      holds {\n        ...PathPiece\n        __typename\n      }\n      __typename\n    }\n    empty\n    active {\n      ...PathPiece\n      __typename\n    }\n    holds {\n      ...PathPiece\n      __typename\n    }\n    __typename\n  }\n  edges {\n    source\n    target\n    roles\n    photons\n    via\n    distance\n    focused\n    medium\n    field\n    thickness\n    incidence\n    __typename\n  }\n  stated {\n    kind\n    trust\n    basis\n    detector\n    x\n    y\n    pinhole\n    airy\n    wavelength\n    __typename\n  }\n  __typename\n}\n\nfragment MicroscopeState on OptikitStateGraph {\n  instrument\n  elements {\n    ...ElementState\n    __typename\n  }\n  beams {\n    edge\n    wavelength\n    power\n    polarization\n    __typename\n  }\n  stage {\n    x\n    y\n    z\n    __typename\n  }\n  focus\n  temperature\n  humidity\n  co2\n  scan {\n    dwellTime\n    zoom\n    averaging\n    bidirectional\n    __typename\n  }\n  channel {\n    excitation\n    emission\n    detection {\n      min\n      max\n      __typename\n    }\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment MrState on MrStateGraph {\n  fieldStrength\n  imagingFrequency\n  nucleus\n  pulseTrain {\n    ...MrPulseTrain\n    __typename\n  }\n  sequence\n  sequenceName\n  acquisition\n  repetitionTime\n  echoTime\n  inversionTime\n  flipAngle\n  phaseEncoding {\n    axis\n    reversed\n    __typename\n  }\n  sliceEncoding {\n    axis\n    reversed\n    __typename\n  }\n  totalReadoutTime\n  inPlaneAcceleration\n  multibandFactor\n  diffusion {\n    bValue\n    direction\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment RigState on RigStateGraph {\n  mode\n  holdingPotential\n  holdingCurrent\n  seriesResistance\n  membraneCapacitance\n  temperature\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment AnchorState on CoordinateAnchor {\n  id\n  coordinates\n  microscope {\n    state {\n      ...MicroscopeState\n      __typename\n    }\n    lightPath {\n      ...LightPath\n      __typename\n    }\n    imaging {\n      ...Imaging\n      __typename\n    }\n    __typename\n  }\n  rig {\n    state {\n      ...RigState\n      __typename\n    }\n    __typename\n  }\n  mr {\n    state {\n      ...MrState\n      __typename\n    }\n    __typename\n  }\n  ct {\n    state {\n      ...CtState\n      __typename\n    }\n    __typename\n  }\n  em {\n    wavelength\n    state {\n      ...EmState\n      __typename\n    }\n    __typename\n  }\n  acquisitionMetadata {\n    metadata\n    __typename\n  }\n  acquisitionWindow {\n    start\n    end\n    __typename\n  }\n  channelLabel {\n    label\n    __typename\n  }\n  positionLabel {\n    label\n    __typename\n  }\n  __typename\n}\n\nmutation CreateCoordinateAnchor($input: CreateCoordinateAnchorInput!) {\n  createCoordinateAnchor(input: $input) {\n    ...AnchorState\n    __typename\n  }\n}'

class CreateAnimationMutation(BaseModel):
    """No documentation found for this operation."""
    create_animation: Animation = Field(alias='createAnimation')
    'Author a named camera tour of a scene'

    class Arguments(BaseModel):
        """Arguments for CreateAnimation """
        input: CreateAnimationInput

    class Meta:
        """Meta class for CreateAnimation """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CameraState on CameraState {\n  position\n  crossSectionOrientation\n  crossSectionScale\n  projectionOrientation\n  projectionScale\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment AnimationWaypoint on AnimationWaypoint {\n  id\n  order\n  name\n  durationMs\n  easing\n  camera {\n    ...CameraState\n    __typename\n  }\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nfragment Animation on Animation {\n  descriptors\n  id\n  name\n  description\n  scene {\n    ...Scene\n    __typename\n  }\n  waypoints {\n    ...AnimationWaypoint\n    __typename\n  }\n  __typename\n}\n\nmutation CreateAnimation($input: CreateAnimationInput!) {\n  createAnimation(input: $input) {\n    ...Animation\n    __typename\n  }\n}'

class UpdateAnimationMutation(BaseModel):
    """No documentation found for this operation."""
    update_animation: Animation = Field(alias='updateAnimation')
    'Re-author a camera tour: rename it, or replace its stops'

    class Arguments(BaseModel):
        """Arguments for UpdateAnimation """
        input: UpdateAnimationInput

    class Meta:
        """Meta class for UpdateAnimation """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CameraState on CameraState {\n  position\n  crossSectionOrientation\n  crossSectionScale\n  projectionOrientation\n  projectionScale\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment AnimationWaypoint on AnimationWaypoint {\n  id\n  order\n  name\n  durationMs\n  easing\n  camera {\n    ...CameraState\n    __typename\n  }\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nfragment Animation on Animation {\n  descriptors\n  id\n  name\n  description\n  scene {\n    ...Scene\n    __typename\n  }\n  waypoints {\n    ...AnimationWaypoint\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateAnimation($input: UpdateAnimationInput!) {\n  updateAnimation(input: $input) {\n    ...Animation\n    __typename\n  }\n}'

class DeleteAnimationMutation(BaseModel):
    """No documentation found for this operation."""
    delete_animation: ID = Field(alias='deleteAnimation')
    'Delete an existing camera tour'

    class Arguments(BaseModel):
        """Arguments for DeleteAnimation """
        input: DeleteAnimationInput

    class Meta:
        """Meta class for DeleteAnimation """
        document = 'mutation DeleteAnimation($input: DeleteAnimationInput!) {\n  deleteAnimation(input: $input)\n}'

class CreateAnnotationMutation(BaseModel):
    """No documentation found for this operation."""
    create_annotation: Annotation = Field(alias='createAnnotation')
    "Draw an annotation into a collection, or onto a scene (exactly one of the two). Drawing on a scene finds its annotation collection or mints it on first use: a coordinate system copying the world's axes, an identity registration into the world, and one annotation layer. A shape a person drew passes `judgedFrom` (the lenses looked at, or empty); that needs `mikro_judge`"

    class Arguments(BaseModel):
        """Arguments for CreateAnnotation """
        input: CreateAnnotationInput

    class Meta:
        """Meta class for CreateAnnotation """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Annotation on Annotation {\n  descriptors\n  id\n  index\n  name\n  kind\n  vectors\n  coordinates {\n    name\n    value\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  intrinsicBbox {\n    min\n    max\n    __typename\n  }\n  strokeColor\n  fillColor\n  strokeWidth\n  filled\n  sourceIds\n  origin\n  judgedOn {\n    id\n    __typename\n  }\n  collection {\n    ...AnnotationCollectionRef\n    __typename\n  }\n  __typename\n}\n\nmutation CreateAnnotation($input: CreateAnnotationInput!) {\n  createAnnotation(input: $input) {\n    ...Annotation\n    __typename\n  }\n}'

class CreateAnnotationsMutation(BaseModel):
    """No documentation found for this operation."""
    create_annotations: tuple[Annotation, ...] = Field(alias='createAnnotations')
    'Draw many annotations in one call, into a collection or onto a scene (exactly one of the two, same semantics as createAnnotation). The transform chain and version resolve once for the whole batch, and the rows insert in bulk'

    class Arguments(BaseModel):
        """Arguments for CreateAnnotations """
        input: CreateAnnotationsInput

    class Meta:
        """Meta class for CreateAnnotations """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Annotation on Annotation {\n  descriptors\n  id\n  index\n  name\n  kind\n  vectors\n  coordinates {\n    name\n    value\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  intrinsicBbox {\n    min\n    max\n    __typename\n  }\n  strokeColor\n  fillColor\n  strokeWidth\n  filled\n  sourceIds\n  origin\n  judgedOn {\n    id\n    __typename\n  }\n  collection {\n    ...AnnotationCollectionRef\n    __typename\n  }\n  __typename\n}\n\nmutation CreateAnnotations($input: CreateAnnotationsInput!) {\n  createAnnotations(input: $input) {\n    ...Annotation\n    __typename\n  }\n}'

class UpdateAnnotationMutation(BaseModel):
    """No documentation found for this operation."""
    update_annotation: Annotation = Field(alias='updateAnnotation')
    'Edit an annotation: name, kind, vectors, pins or styling. New vectors re-derive the bounding box against the current transform chain'

    class Arguments(BaseModel):
        """Arguments for UpdateAnnotation """
        input: UpdateAnnotationInput

    class Meta:
        """Meta class for UpdateAnnotation """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Annotation on Annotation {\n  descriptors\n  id\n  index\n  name\n  kind\n  vectors\n  coordinates {\n    name\n    value\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  intrinsicBbox {\n    min\n    max\n    __typename\n  }\n  strokeColor\n  fillColor\n  strokeWidth\n  filled\n  sourceIds\n  origin\n  judgedOn {\n    id\n    __typename\n  }\n  collection {\n    ...AnnotationCollectionRef\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateAnnotation($input: UpdateAnnotationInput!) {\n  updateAnnotation(input: $input) {\n    ...Annotation\n    __typename\n  }\n}'

class DeleteAnnotationMutation(BaseModel):
    """No documentation found for this operation."""
    delete_annotation: ID = Field(alias='deleteAnnotation')
    'Delete an existing annotation'

    class Arguments(BaseModel):
        """Arguments for DeleteAnnotation """
        input: DeleteAnnotationInput

    class Meta:
        """Meta class for DeleteAnnotation """
        document = 'mutation DeleteAnnotation($input: DeleteAnnotationInput!) {\n  deleteAnnotation(input: $input)\n}'

class CreateAnnotationCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    create_annotation_collection: AnnotationCollection = Field(alias='createAnnotationCollection')
    "Create an annotation collection explicitly, in a coordinate system of its own, optionally derived from the system the shapes are drawn over. The common path -- drawing on a scene -- goes through createAnnotation instead, which mints the scene's collection on first use"

    class Arguments(BaseModel):
        """Arguments for CreateAnnotationCollection """
        input: CreateAnnotationCollectionInput

    class Meta:
        """Meta class for CreateAnnotationCollection """
        document = 'fragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}\n\nfragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment Annotation on Annotation {\n  descriptors\n  id\n  index\n  name\n  kind\n  vectors\n  coordinates {\n    name\n    value\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  intrinsicBbox {\n    min\n    max\n    __typename\n  }\n  strokeColor\n  fillColor\n  strokeWidth\n  filled\n  sourceIds\n  origin\n  judgedOn {\n    id\n    __typename\n  }\n  collection {\n    ...AnnotationCollectionRef\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment AnnotationCollection on AnnotationCollection {\n  key\n  descriptors\n  id\n  name\n  description\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  annotations {\n    ...Annotation\n    __typename\n  }\n  __typename\n}\n\nmutation CreateAnnotationCollection($input: CreateAnnotationCollectionInput!) {\n  createAnnotationCollection(input: $input) {\n    ...AnnotationCollection\n    __typename\n  }\n}'

class CreateDerivedAnnotationCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    create_derived_annotation_collection: AnnotationCollection = Field(alias='createDerivedAnnotationCollection')
    "Create an annotation collection computed from other data: named by its primary source and `key`, filed with that source, placed through its derivation edges. The only way to make a derived annotation collection; `createAnnotationCollection` makes roots. A person's version (a mask corrected by hand) passes `judgedFrom` instead of `derivedFrom`; that needs `mikro_judge`"

    class Arguments(BaseModel):
        """Arguments for CreateDerivedAnnotationCollection """
        input: CreateDerivedAnnotationCollectionInput

    class Meta:
        """Meta class for CreateDerivedAnnotationCollection """
        document = 'fragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}\n\nfragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment Annotation on Annotation {\n  descriptors\n  id\n  index\n  name\n  kind\n  vectors\n  coordinates {\n    name\n    value\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  intrinsicBbox {\n    min\n    max\n    __typename\n  }\n  strokeColor\n  fillColor\n  strokeWidth\n  filled\n  sourceIds\n  origin\n  judgedOn {\n    id\n    __typename\n  }\n  collection {\n    ...AnnotationCollectionRef\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment AnnotationCollection on AnnotationCollection {\n  key\n  descriptors\n  id\n  name\n  description\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  annotations {\n    ...Annotation\n    __typename\n  }\n  __typename\n}\n\nmutation CreateDerivedAnnotationCollection($input: CreateDerivedAnnotationCollectionInput!) {\n  createDerivedAnnotationCollection(input: $input) {\n    ...AnnotationCollection\n    __typename\n  }\n}'

class DeleteAnnotationCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    delete_annotation_collection: ID = Field(alias='deleteAnnotationCollection')
    'Delete an annotation collection. Its coordinate system, its annotations and its layers cascade with it'

    class Arguments(BaseModel):
        """Arguments for DeleteAnnotationCollection """
        input: DeleteAnnotationCollectionInput

    class Meta:
        """Meta class for DeleteAnnotationCollection """
        document = 'mutation DeleteAnnotationCollection($input: DeleteAnnotationCollectionInput!) {\n  deleteAnnotationCollection(input: $input)\n}'

class CreateArrayDatasetMutation(BaseModel):
    """No documentation found for this operation."""
    create_array_dataset: ArrayDataset = Field(alias='createArrayDataset')
    'Create a root dataset -- an acquisition or an import -- from array-like data with optional coordinate anchors and OME metadata. Data computed from other data goes through `createDerivedArrayDataset`'

    class Arguments(BaseModel):
        """Arguments for CreateArrayDataset """
        input: CreateArrayDatasetInput

    class Meta:
        """Meta class for CreateArrayDataset """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayDataset on ArrayDataset {\n  key\n  descriptors\n  id\n  name\n  axisNames\n  shape\n  multiscale\n  acquisitionStart\n  acquisitionEnd\n  intrinsicSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  dataArrays {\n    id\n    level\n    shape\n    chunkShape\n    store {\n      ...ZarrStore\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nmutation CreateArrayDataset($input: CreateArrayDatasetInput!) {\n  createArrayDataset(input: $input) {\n    ...ArrayDataset\n    __typename\n  }\n}'

class CreateDerivedArrayDatasetMutation(BaseModel):
    """No documentation found for this operation."""
    create_derived_array_dataset: ArrayDataset = Field(alias='createDerivedArrayDataset')
    "Create a dataset computed from other data: named by its primary source and `key`, filed with that source, placed through its derivation edges. The only way to make a derived array dataset. A person's version (a mask corrected by hand) passes `judgedFrom` instead of `derivedFrom`; that needs `mikro_judge`"

    class Arguments(BaseModel):
        """Arguments for CreateDerivedArrayDataset """
        input: CreateDerivedArrayDatasetInput

    class Meta:
        """Meta class for CreateDerivedArrayDataset """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayDataset on ArrayDataset {\n  key\n  descriptors\n  id\n  name\n  axisNames\n  shape\n  multiscale\n  acquisitionStart\n  acquisitionEnd\n  intrinsicSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  dataArrays {\n    id\n    level\n    shape\n    chunkShape\n    store {\n      ...ZarrStore\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nmutation CreateDerivedArrayDataset($input: CreateDerivedArrayDatasetInput!) {\n  createDerivedArrayDataset(input: $input) {\n    ...ArrayDataset\n    __typename\n  }\n}'

class DeleteArrayDatasetMutation(BaseModel):
    """No documentation found for this operation."""
    delete_array_dataset: ID = Field(alias='deleteArrayDataset')
    'Delete an existing array dataset'

    class Arguments(BaseModel):
        """Arguments for DeleteArrayDataset """
        input: DeleteArrayDatasetInput

    class Meta:
        """Meta class for DeleteArrayDataset """
        document = 'mutation DeleteArrayDataset($input: DeleteArrayDatasetInput!) {\n  deleteArrayDataset(input: $input)\n}'

class StateRecordingMutation(BaseModel):
    """ How a dataset was recorded. Each thing given replaces what was said of it before."""
    state_recording: ArrayDataset = Field(alias='stateRecording')
    'Say how a dataset was recorded, or correct it: with what, what was held, repeated and read, and when. Not on data computed from other data: its source says it'

    class Arguments(BaseModel):
        """Arguments for StateRecording """
        input: StateRecordingInput

    class Meta:
        """Meta class for StateRecording """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayDataset on ArrayDataset {\n  key\n  descriptors\n  id\n  name\n  axisNames\n  shape\n  multiscale\n  acquisitionStart\n  acquisitionEnd\n  intrinsicSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  dataArrays {\n    id\n    level\n    shape\n    chunkShape\n    store {\n      ...ZarrStore\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nmutation StateRecording($input: StateRecordingInput!) {\n  stateRecording(input: $input) {\n    ...ArrayDataset\n    __typename\n  }\n}'

class CreateAtlasMutation(BaseModel):
    """ With `reference`, get-or-create: the same reference names the same atlas."""
    create_atlas: Atlas = Field(alias='createAtlas')
    'Create an atlas over a structure table; with a `reference`, return the one holding it'

    class Arguments(BaseModel):
        """Arguments for CreateAtlas """
        input: CreateAtlasInput

    class Meta:
        """Meta class for CreateAtlas """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ParquetStore on ParquetStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment AtlasVolume on AtlasVolume {\n  id\n  role\n  resolution\n  dataset {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment TableDataset on TableDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  store {\n    ...ParquetStore\n    __typename\n  }\n  columns {\n    id\n    order\n    name\n    dtype\n    role\n    axisType\n    unit\n    longName\n    references {\n      id\n      __typename\n    }\n    nodeReferences {\n      id\n      __typename\n    }\n    variesOver\n    bounds {\n      axis\n      side\n      __typename\n    }\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  axisNames\n  provenanceMetadata\n  visualizations {\n    __typename\n    id\n    name\n  }\n  __typename\n}\n\nfragment Atlas on Atlas {\n  descriptors\n  id\n  name\n  version\n  description\n  source\n  reference\n  species {\n    id\n    key\n    __typename\n  }\n  frame {\n    id\n    name\n    __typename\n  }\n  structureTable {\n    ...TableDataset\n    __typename\n  }\n  volumes {\n    ...AtlasVolume\n    __typename\n  }\n  __typename\n}\n\nmutation CreateAtlas($input: CreateAtlasInput!) {\n  createAtlas(input: $input) {\n    ...Atlas\n    __typename\n  }\n}'

class UpdateAtlasMutation(BaseModel):
    """No documentation found for this operation."""
    update_atlas: Atlas = Field(alias='updateAtlas')
    'Rename or redescribe an atlas'

    class Arguments(BaseModel):
        """Arguments for UpdateAtlas """
        input: UpdateAtlasInput

    class Meta:
        """Meta class for UpdateAtlas """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ParquetStore on ParquetStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment AtlasVolume on AtlasVolume {\n  id\n  role\n  resolution\n  dataset {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment TableDataset on TableDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  store {\n    ...ParquetStore\n    __typename\n  }\n  columns {\n    id\n    order\n    name\n    dtype\n    role\n    axisType\n    unit\n    longName\n    references {\n      id\n      __typename\n    }\n    nodeReferences {\n      id\n      __typename\n    }\n    variesOver\n    bounds {\n      axis\n      side\n      __typename\n    }\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  axisNames\n  provenanceMetadata\n  visualizations {\n    __typename\n    id\n    name\n  }\n  __typename\n}\n\nfragment Atlas on Atlas {\n  descriptors\n  id\n  name\n  version\n  description\n  source\n  reference\n  species {\n    id\n    key\n    __typename\n  }\n  frame {\n    id\n    name\n    __typename\n  }\n  structureTable {\n    ...TableDataset\n    __typename\n  }\n  volumes {\n    ...AtlasVolume\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateAtlas($input: UpdateAtlasInput!) {\n  updateAtlas(input: $input) {\n    ...Atlas\n    __typename\n  }\n}'

class DeleteAtlasMutation(BaseModel):
    """No documentation found for this operation."""
    delete_atlas: ID = Field(alias='deleteAtlas')
    'Delete an atlas'

    class Arguments(BaseModel):
        """Arguments for DeleteAtlas """
        input: DeleteAtlasInput

    class Meta:
        """Meta class for DeleteAtlas """
        document = 'mutation DeleteAtlas($input: DeleteAtlasInput!) {\n  deleteAtlas(input: $input)\n}'

class AddAtlasVolumeMutation(BaseModel):
    """No documentation found for this operation."""
    add_atlas_volume: AtlasVolume = Field(alias='addAtlasVolume')
    'Add a template or annotation volume to an atlas'

    class Arguments(BaseModel):
        """Arguments for AddAtlasVolume """
        input: AddAtlasVolumeInput

    class Meta:
        """Meta class for AddAtlasVolume """
        document = 'fragment AtlasVolume on AtlasVolume {\n  id\n  role\n  resolution\n  dataset {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nmutation AddAtlasVolume($input: AddAtlasVolumeInput!) {\n  addAtlasVolume(input: $input) {\n    ...AtlasVolume\n    __typename\n  }\n}'

class RemoveAtlasVolumeMutation(BaseModel):
    """No documentation found for this operation."""
    remove_atlas_volume: ID = Field(alias='removeAtlasVolume')
    'Remove a volume from its atlas'

    class Arguments(BaseModel):
        """Arguments for RemoveAtlasVolume """
        input: RemoveAtlasVolumeInput

    class Meta:
        """Meta class for RemoveAtlasVolume """
        document = 'mutation RemoveAtlasVolume($input: RemoveAtlasVolumeInput!) {\n  removeAtlasVolume(input: $input)\n}'

class ClaimAtlasStructureMutationClaimAtlasStructureBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    model_config = ConfigDict(frozen=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseAffineTransformation(TransformationAffineTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseByDimensionTransformation(TransformationByDimensionTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseIdentityTransformation(TransformationIdentityTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseMapAxisTransformation(TransformationMapAxisTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseRotationTransformation(TransformationRotationTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseScaleTransformation(TransformationScaleTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseSequenceTransformation(TransformationSequenceTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseTranslationTransformation(TransformationTranslationTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseUnmappableTransformation(TransformationUnmappableTransformation, ClaimAtlasStructureMutationClaimAtlasStructureBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class ClaimAtlasStructureMutationClaimAtlasStructureBaseCatchAll(TransformationCatch, ClaimAtlasStructureMutationClaimAtlasStructureBase, BaseModel):
    """Catch all class for ClaimAtlasStructureMutationClaimAtlasStructureBase"""
    typename: str = Field(alias='__typename', exclude=True)

class ClaimAtlasStructureMutation(BaseModel):
    """ Region tier: a CONSTANT key from the dataset's space into the structure space."""
    claim_atlas_structure: Annotated[ClaimAtlasStructureMutationClaimAtlasStructureBaseAffineTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseByDimensionTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseIdentityTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseMapAxisTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseRotationTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseScaleTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseSequenceTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseTranslationTransformation | ClaimAtlasStructureMutationClaimAtlasStructureBaseUnmappableTransformation, Field(discriminator='typename')] | ClaimAtlasStructureMutationClaimAtlasStructureBaseCatchAll = Field(alias='claimAtlasStructure')
    'Claim a dataset lies within an atlas structure (a row of its table): a CONSTANT key from its space into the structure space'

    class Arguments(BaseModel):
        """Arguments for ClaimAtlasStructure """
        input: ClaimAtlasStructureInput

    class Meta:
        """Meta class for ClaimAtlasStructure """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nmutation ClaimAtlasStructure($input: ClaimAtlasStructureInput!) {\n  claimAtlasStructure(input: $input) {\n    ...Transformation\n    __typename\n  }\n}'

class CreateChartMutation(BaseModel):
    """ A chart adopts a world with exactly one metric, unit-carrying axis -- an existing
 `coordinateSystem`, or one made from a single `axis` -- and is then filled with layers,
 one mutation per kind, or all at once with `createChartFromCoordinateSystem`. None of
 them writes an edge: the data must already be registered into the chart's world."""
    create_chart: Chart = Field(alias='createChart')
    'Create a chart over a world: values drawn as position. The world is an existing space or one created from `axis`; along-axis layers (traces, series, marks) are laid along its one metric, unit-carrying axis, value layers (scatters, histograms) draw the rows placed in it at the values of their columns. One chart may hold both'

    class Arguments(BaseModel):
        """Arguments for CreateChart """
        input: CreateChartInput

    class Meta:
        """Meta class for CreateChart """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Chart on Chart {\n  descriptors\n  id\n  name\n  description\n  layout\n  axis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  layers {\n    ...ChartLayer\n    __typename\n  }\n  __typename\n}\n\nmutation CreateChart($input: CreateChartInput!) {\n  createChart(input: $input) {\n    ...Chart\n    __typename\n  }\n}'

class CreateChartFromCoordinateSystemMutation(BaseModel):
    """No documentation found for this operation."""
    create_chart_from_coordinate_system: Chart = Field(alias='createChartFromCoordinateSystem')
    'Bootstrap a chart over an existing coordinate system, drawing every array, table and annotation collection already laid along its axis. Authors no edges'

    class Arguments(BaseModel):
        """Arguments for CreateChartFromCoordinateSystem """
        input: CreateChartFromCoordinateSystemInput

    class Meta:
        """Meta class for CreateChartFromCoordinateSystem """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Chart on Chart {\n  descriptors\n  id\n  name\n  description\n  layout\n  axis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  layers {\n    ...ChartLayer\n    __typename\n  }\n  __typename\n}\n\nmutation CreateChartFromCoordinateSystem($input: CreateChartFromCoordinateSystemInput!) {\n  createChartFromCoordinateSystem(input: $input) {\n    ...Chart\n    __typename\n  }\n}'

class UpdateChartMutation(BaseModel):
    """No documentation found for this operation."""
    update_chart: Chart = Field(alias='updateChart')
    'Rename or re-describe a chart. Its world is fixed'

    class Arguments(BaseModel):
        """Arguments for UpdateChart """
        input: UpdateChartInput

    class Meta:
        """Meta class for UpdateChart """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Chart on Chart {\n  descriptors\n  id\n  name\n  description\n  layout\n  axis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  layers {\n    ...ChartLayer\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateChart($input: UpdateChartInput!) {\n  updateChart(input: $input) {\n    ...Chart\n    __typename\n  }\n}'

class DeleteChartMutation(BaseModel):
    """No documentation found for this operation."""
    delete_chart: ID = Field(alias='deleteChart')
    "Delete a chart and its layers. The data they drew and the chart's world are untouched"

    class Arguments(BaseModel):
        """Arguments for DeleteChart """
        input: DeleteChartInput

    class Meta:
        """Meta class for DeleteChart """
        document = 'mutation DeleteChart($input: DeleteChartInput!) {\n  deleteChart(input: $input)\n}'

class CreateTraceChartLayerMutation(BaseModel):
    """No documentation found for this operation."""
    create_trace_chart_layer: ChartLayerTraceChartLayer = Field(alias='createTraceChartLayer')
    "Draw an array as a trace in a chart: a lens with one metric axis free, laid along the chart's axis by the graph, and optionally one CHANNEL or INDEX axis free as one line per position"

    class Arguments(BaseModel):
        """Arguments for CreateTraceChartLayer """
        input: CreateTraceChartLayerInput

    class Meta:
        """Meta class for CreateTraceChartLayer """
        document = 'fragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nmutation CreateTraceChartLayer($input: CreateTraceChartLayerInput!) {\n  createTraceChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'

class CreateSeriesChartLayerMutation(BaseModel):
    """No documentation found for this operation."""
    create_series_chart_layer: ChartLayerSeriesChartLayer = Field(alias='createSeriesChartLayer')
    "Draw a table as a series in a chart: one numeric column as the value, against the coordinate column the graph lays along the chart's axis"

    class Arguments(BaseModel):
        """Arguments for CreateSeriesChartLayer """
        input: CreateSeriesChartLayerInput

    class Meta:
        """Meta class for CreateSeriesChartLayer """
        document = 'fragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nmutation CreateSeriesChartLayer($input: CreateSeriesChartLayerInput!) {\n  createSeriesChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'

class CreatePointsChartLayerMutation(BaseModel):
    """ A value layer: a table lens' rows, placed in the chart's world, at
 the values of two or three columns -- a scatter."""
    create_points_chart_layer: ChartLayerPointsChartLayer = Field(alias='createPointsChartLayer')
    "Draw a table lens' rows as points in a chart: placed in its world (whose rows), each drawn at the values of two columns (a scatter), or three for depth"

    class Arguments(BaseModel):
        """Arguments for CreatePointsChartLayer """
        input: CreatePointsChartLayerInput

    class Meta:
        """Meta class for CreatePointsChartLayer """
        document = 'fragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nmutation CreatePointsChartLayer($input: CreatePointsChartLayerInput!) {\n  createPointsChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'

class CreateDistributionChartLayerMutation(BaseModel):
    """ A chart of values: the values of one column summarised as a histogram or a box, once per
 value of a grouping column."""
    create_distribution_chart_layer: ChartLayerDistributionChartLayer = Field(alias='createDistributionChartLayer')
    "Summarise the values of one column of a table lens' rows in a chart: a histogram or a box, over every row or once per value of a grouping column such as a condition"

    class Arguments(BaseModel):
        """Arguments for CreateDistributionChartLayer """
        input: CreateDistributionChartLayerInput

    class Meta:
        """Meta class for CreateDistributionChartLayer """
        document = 'fragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nmutation CreateDistributionChartLayer($input: CreateDistributionChartLayerInput!) {\n  createDistributionChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'

class CreateTablePlotMutation(BaseModel):
    """ The "Create plot" button: a chart of values and its one layer, in one transaction."""
    create_table_plot: Chart = Field(alias='createTablePlot')
    "Plot a table's columns in one call: a chart over the table's space and one POINTS or DISTRIBUTION layer drawing its rows at the values of the named columns. One transaction"

    class Arguments(BaseModel):
        """Arguments for CreateTablePlot """
        input: CreateTablePlotInput

    class Meta:
        """Meta class for CreateTablePlot """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Chart on Chart {\n  descriptors\n  id\n  name\n  description\n  layout\n  axis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  layers {\n    ...ChartLayer\n    __typename\n  }\n  __typename\n}\n\nmutation CreateTablePlot($input: CreateTablePlotInput!) {\n  createTablePlot(input: $input) {\n    ...Chart\n    __typename\n  }\n}'

class CreateAnnotationChartLayerMutation(BaseModel):
    """ With no `annotationCollection` this makes the drawing surface: a collection whose space
 is the chart's axis plus a VALUE axis. Marks then go in with `createAnnotation`."""
    create_annotation_chart_layer: ChartLayerAnnotationChartLayer = Field(alias='createAnnotationChartLayer')
    "Draw an annotation collection's marks in a chart, or make a new drawing surface for the chart when no collection is named"

    class Arguments(BaseModel):
        """Arguments for CreateAnnotationChartLayer """
        input: CreateAnnotationChartLayerInput

    class Meta:
        """Meta class for CreateAnnotationChartLayer """
        document = 'fragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nmutation CreateAnnotationChartLayer($input: CreateAnnotationChartLayerInput!) {\n  createAnnotationChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'

class UpdateChartLayerMutationUpdateChartLayerBase(BaseModel):
    """A layer drawn in a chart. It carries view state only. A placed layer's position along the chart's axis -- `pathToWorld`, `asAffine`, `alongAxis`, `placement`, `placementValidity`, `placementInvariance` -- is derived from the graph on read and stored nowhere, so refining one registration moves every layer that looks through it. A value layer is placed the same way -- its rows into the chart's world, which says they are the same rows as the others' -- and drawn at the values of the columns it names. The concrete kind says what the layer reads: TraceChartLayer an array, SeriesChartLayer a table's value column, AnnotationChartLayer drawn marks -- along the chart's axis -- and PointsChartLayer and DistributionChartLayer a table's columns, by their values -- the kind says which, and one chart may hold both"""
    model_config = ConfigDict(frozen=True)

class UpdateChartLayerMutationUpdateChartLayerBaseAnnotationChartLayer(ChartLayerAnnotationChartLayer, UpdateChartLayerMutationUpdateChartLayerBase, BaseModel):
    """A layer that draws an annotation collection's marks in a chart. One layer per collection: per-mark styling lives on the annotations themselves"""
    typename: Literal['AnnotationChartLayer'] = Field(alias='__typename', default='AnnotationChartLayer', exclude=True)

class UpdateChartLayerMutationUpdateChartLayerBaseDistributionChartLayer(ChartLayerDistributionChartLayer, UpdateChartLayerMutationUpdateChartLayerBase, BaseModel):
    """A layer that summarises the values of one column of a table lens' rows: a HISTOGRAM (`bins`) or a BOX, over every row or once per value of `groupColumn` -- a condition, a cluster, a long-form channel. The rows are placed in the chart's world; their values are the horizontal axis. Example: the `area` of nuclei, one histogram per `condition`"""
    typename: Literal['DistributionChartLayer'] = Field(alias='__typename', default='DistributionChartLayer', exclude=True)

class UpdateChartLayerMutationUpdateChartLayerBasePointsChartLayer(ChartLayerPointsChartLayer, UpdateChartLayerMutationUpdateChartLayerBase, BaseModel):
    """A layer that draws a table lens' rows at the values of its columns: each row a point at (`xColumn`, `yColumn`), and at `zColumn` too for depth -- a scatter. The rows are placed in the chart's world -- whose rows -- and drawn at their values: the position is the measurement, read from the row. A row with a null in a named column is not drawn. MARKERS, or a LINE through the rows sorted along x. Example: nuclei at (`area`, `volume`), through a lens that keeps `area >= 50`"""
    typename: Literal['PointsChartLayer'] = Field(alias='__typename', default='PointsChartLayer', exclude=True)

class UpdateChartLayerMutationUpdateChartLayerBaseSeriesChartLayer(ChartLayerSeriesChartLayer, UpdateChartLayerMutationUpdateChartLayerBase, BaseModel):
    """A layer that reads one numeric column of a table against a coordinate column. The value column is the layer's; the coordinate column is the graph's -- whichever of the table's coordinate columns its registration lays along the chart's axis"""
    typename: Literal['SeriesChartLayer'] = Field(alias='__typename', default='SeriesChartLayer', exclude=True)

class UpdateChartLayerMutationUpdateChartLayerBaseTraceChartLayer(ChartLayerTraceChartLayer, UpdateChartLayerMutationUpdateChartLayerBase, BaseModel):
    """A layer that reads an array along one axis. Its lens leaves one metric axis free -- `alongAxis`, laid along the chart -- and optionally one enumerating axis, `seriesAxis`, drawn as one line per position. Whether it is drawn as a line, markers, both or steps is `mark`"""
    typename: Literal['TraceChartLayer'] = Field(alias='__typename', default='TraceChartLayer', exclude=True)

class UpdateChartLayerMutationUpdateChartLayerBaseCatchAll(ChartLayerCatch, UpdateChartLayerMutationUpdateChartLayerBase, BaseModel):
    """Catch all class for UpdateChartLayerMutationUpdateChartLayerBase"""
    typename: str = Field(alias='__typename', exclude=True)

class UpdateChartLayerMutation(BaseModel):
    """ View state only: a layer's kind and its source are fixed at creation."""
    update_chart_layer: Annotated[UpdateChartLayerMutationUpdateChartLayerBaseAnnotationChartLayer | UpdateChartLayerMutationUpdateChartLayerBaseDistributionChartLayer | UpdateChartLayerMutationUpdateChartLayerBasePointsChartLayer | UpdateChartLayerMutationUpdateChartLayerBaseSeriesChartLayer | UpdateChartLayerMutationUpdateChartLayerBaseTraceChartLayer, Field(discriminator='typename')] | UpdateChartLayerMutationUpdateChartLayerBaseCatchAll = Field(alias='updateChartLayer')
    'Restyle a chart layer of any kind: name, visibility, order, opacity, colour and its look'

    class Arguments(BaseModel):
        """Arguments for UpdateChartLayer """
        input: UpdateChartLayerInput

    class Meta:
        """Meta class for UpdateChartLayer """
        document = 'fragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nmutation UpdateChartLayer($input: UpdateChartLayerInput!) {\n  updateChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'

class UpdateTraceChartLayerMutation(BaseModel):
    """ What a layer reads is its kind's own update, as for a scene's layers: another lens, other
 columns, another grouping or bin count. Each also takes the look."""
    update_trace_chart_layer: ChartLayerTraceChartLayer = Field(alias='updateTraceChartLayer')
    "Retune a trace: draw another array lens along the chart's axis, or restyle it"

    class Arguments(BaseModel):
        """Arguments for UpdateTraceChartLayer """
        input: UpdateTraceChartLayerInput

    class Meta:
        """Meta class for UpdateTraceChartLayer """
        document = 'fragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nmutation UpdateTraceChartLayer($input: UpdateTraceChartLayerInput!) {\n  updateTraceChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'

class UpdateSeriesChartLayerMutation(BaseModel):
    """No documentation found for this operation."""
    update_series_chart_layer: ChartLayerSeriesChartLayer = Field(alias='updateSeriesChartLayer')
    "Retune a series: read another value column or table lens against the chart's axis, or restyle it"

    class Arguments(BaseModel):
        """Arguments for UpdateSeriesChartLayer """
        input: UpdateSeriesChartLayerInput

    class Meta:
        """Meta class for UpdateSeriesChartLayer """
        document = 'fragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nmutation UpdateSeriesChartLayer($input: UpdateSeriesChartLayerInput!) {\n  updateSeriesChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'

class UpdatePointsChartLayerMutation(BaseModel):
    """No documentation found for this operation."""
    update_points_chart_layer: ChartLayerPointsChartLayer = Field(alias='updatePointsChartLayer')
    "Retune a points layer: plot other columns or another table lens' rows, or restyle it"

    class Arguments(BaseModel):
        """Arguments for UpdatePointsChartLayer """
        input: UpdatePointsChartLayerInput

    class Meta:
        """Meta class for UpdatePointsChartLayer """
        document = 'fragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nmutation UpdatePointsChartLayer($input: UpdatePointsChartLayerInput!) {\n  updatePointsChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'

class UpdateDistributionChartLayerMutation(BaseModel):
    """No documentation found for this operation."""
    update_distribution_chart_layer: ChartLayerDistributionChartLayer = Field(alias='updateDistributionChartLayer')
    'Retune a distribution: summarise another column, regroup or rebin it, switch between histogram and box, or restyle it'

    class Arguments(BaseModel):
        """Arguments for UpdateDistributionChartLayer """
        input: UpdateDistributionChartLayerInput

    class Meta:
        """Meta class for UpdateDistributionChartLayer """
        document = 'fragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nmutation UpdateDistributionChartLayer($input: UpdateDistributionChartLayerInput!) {\n  updateDistributionChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'

class DeleteChartLayerMutation(BaseModel):
    """No documentation found for this operation."""
    delete_chart_layer: ID = Field(alias='deleteChartLayer')
    'Delete a chart layer. Deletes nothing it drew'

    class Arguments(BaseModel):
        """Arguments for DeleteChartLayer """
        input: DeleteChartLayerInput

    class Meta:
        """Meta class for DeleteChartLayer """
        document = 'mutation DeleteChartLayer($input: DeleteChartLayerInput!) {\n  deleteChartLayer(input: $input)\n}'

class AddToCollaborationMutation(BaseModel):
    """No documentation found for this operation."""
    add_to_collaboration: Collaboration = Field(alias='addToCollaboration')
    "Put an object in a collaboration (lok's, by its key), with what it needs to be seen: a scene brings the data its layers draw. The first thing put in makes mikro's row of the collaboration"

    class Arguments(BaseModel):
        """Arguments for AddToCollaboration """
        input: CollaborationObjectInput

    class Meta:
        """Meta class for AddToCollaboration """
        document = 'fragment Collaboration on Collaboration {\n  id\n  key\n  name\n  description\n  createdAt\n  itemCount\n  __typename\n}\n\nmutation AddToCollaboration($input: CollaborationObjectInput!) {\n  addToCollaboration(input: $input) {\n    ...Collaboration\n    __typename\n  }\n}'

class AddManyToCollaborationMutation(BaseModel):
    """No documentation found for this operation."""
    add_many_to_collaboration: Collaboration = Field(alias='addManyToCollaboration')
    'Put several objects in a collaboration at once, each with what it needs to be seen; all or none. How a dataset goes in with what was derived from it'

    class Arguments(BaseModel):
        """Arguments for AddManyToCollaboration """
        input: AddManyToCollaborationInput

    class Meta:
        """Meta class for AddManyToCollaboration """
        document = 'fragment Collaboration on Collaboration {\n  id\n  key\n  name\n  description\n  createdAt\n  itemCount\n  __typename\n}\n\nmutation AddManyToCollaboration($input: AddManyToCollaborationInput!) {\n  addManyToCollaboration(input: $input) {\n    ...Collaboration\n    __typename\n  }\n}'

class RemoveFromCollaborationMutation(BaseModel):
    """No documentation found for this operation."""
    remove_from_collaboration: Collaboration = Field(alias='removeFromCollaboration')
    'Take an object out of a collaboration, with what it brought that nothing else there needs'

    class Arguments(BaseModel):
        """Arguments for RemoveFromCollaboration """
        input: CollaborationObjectInput

    class Meta:
        """Meta class for RemoveFromCollaboration """
        document = 'fragment Collaboration on Collaboration {\n  id\n  key\n  name\n  description\n  createdAt\n  itemCount\n  __typename\n}\n\nmutation RemoveFromCollaboration($input: CollaborationObjectInput!) {\n  removeFromCollaboration(input: $input) {\n    ...Collaboration\n    __typename\n  }\n}'

class ShareWorkflowMutation(BaseModel):
    """No documentation found for this operation."""
    share_workflow: WorkflowShare = Field(alias='shareWorkflow')
    'Put what a workflow (its root task) created in mikro in a collaboration, as it is now: a whole goes in, its parts come along, and a part of something made before the workflow and not shared is left out and reported. `dryRun` only says what would be. What the workflow makes later is not in it: share it again'

    class Arguments(BaseModel):
        """Arguments for ShareWorkflow """
        input: ShareWorkflowInput

    class Meta:
        """Meta class for ShareWorkflow """
        document = 'fragment WorkflowShare on WorkflowShare {\n  collaboration\n  dryRun\n  added {\n    identifier\n    object\n    __typename\n  }\n  covered\n  skipped {\n    identifier\n    object\n    wholeIdentifier\n    whole\n    __typename\n  }\n  unknown\n  __typename\n}\n\nmutation ShareWorkflow($input: ShareWorkflowInput!) {\n  shareWorkflow(input: $input) {\n    ...WorkflowShare\n    __typename\n  }\n}'

class CreateCommentMutation(BaseModel):
    """No documentation found for this operation."""
    create_comment: Comment = Field(alias='createComment')
    'Comment on an object, or answer a comment on it: paragraphs and quotes of text, links, and mentions of people and objects'

    class Arguments(BaseModel):
        """Arguments for CreateComment """
        input: CreateCommentInput

    class Meta:
        """Meta class for CreateComment """
        document = 'fragment Comment on Comment {\n  id\n  identifier\n  object\n  descendants\n  text\n  author\n  mentions\n  parent\n  createdAt\n  editedAt\n  resolvedAt\n  resolvedBy\n  __typename\n}\n\nmutation CreateComment($input: CreateCommentInput!) {\n  createComment(input: $input) {\n    ...Comment\n    __typename\n  }\n}'

class UpdateCommentMutation(BaseModel):
    """No documentation found for this operation."""
    update_comment: Comment = Field(alias='updateComment')
    "Change a comment's body: its author's (curators and admins: anyone's)"

    class Arguments(BaseModel):
        """Arguments for UpdateComment """
        input: UpdateCommentInput

    class Meta:
        """Meta class for UpdateComment """
        document = 'fragment Comment on Comment {\n  id\n  identifier\n  object\n  descendants\n  text\n  author\n  mentions\n  parent\n  createdAt\n  editedAt\n  resolvedAt\n  resolvedBy\n  __typename\n}\n\nmutation UpdateComment($input: UpdateCommentInput!) {\n  updateComment(input: $input) {\n    ...Comment\n    __typename\n  }\n}'

class ResolveCommentMutation(BaseModel):
    """No documentation found for this operation."""
    resolve_comment: Comment = Field(alias='resolveComment')
    'Resolve a comment, or reopen it (`resolved: false`)'

    class Arguments(BaseModel):
        """Arguments for ResolveComment """
        input: ResolveCommentInput

    class Meta:
        """Meta class for ResolveComment """
        document = 'fragment Comment on Comment {\n  id\n  identifier\n  object\n  descendants\n  text\n  author\n  mentions\n  parent\n  createdAt\n  editedAt\n  resolvedAt\n  resolvedBy\n  __typename\n}\n\nmutation ResolveComment($input: ResolveCommentInput!) {\n  resolveComment(input: $input) {\n    ...Comment\n    __typename\n  }\n}'

class DeleteCommentMutation(BaseModel):
    """No documentation found for this operation."""
    delete_comment: ID = Field(alias='deleteComment')
    "Trash a comment with its replies: its author's (curators and admins: anyone's); restorable until purged"

    class Arguments(BaseModel):
        """Arguments for DeleteComment """
        id: ID

    class Meta:
        """Meta class for DeleteComment """
        document = 'mutation DeleteComment($id: ID!) {\n  deleteComment(id: $id)\n}'

class CreateCoordinateSystemMutation(BaseModel):
    """No documentation found for this operation."""
    create_coordinate_system: CoordinateSystem = Field(alias='createCoordinateSystem')
    'Create a SHARED coordinate system (an ownerless space) and, in one call, author the edges registering any number of sources (datasets, table datasets, mesh collections, coordinate systems) into it'

    class Arguments(BaseModel):
        """Arguments for CreateCoordinateSystem """
        input: CreateCoordinateSystemInput

    class Meta:
        """Meta class for CreateCoordinateSystem """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nmutation CreateCoordinateSystem($input: CreateCoordinateSystemInput!) {\n  createCoordinateSystem(input: $input) {\n    ...CoordinateSystem\n    __typename\n  }\n}'

class UpdateCoordinateSystemMutation(BaseModel):
    """No documentation found for this operation."""
    update_coordinate_system: CoordinateSystem = Field(alias='updateCoordinateSystem')
    "Rename a shared coordinate system or anchor its clock. Shared spaces only -- an owned system's name is its container's business, and where data sits is an edge (updateTransformation), not a property of the space"

    class Arguments(BaseModel):
        """Arguments for UpdateCoordinateSystem """
        input: UpdateCoordinateSystemInput

    class Meta:
        """Meta class for UpdateCoordinateSystem """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateCoordinateSystem($input: UpdateCoordinateSystemInput!) {\n  updateCoordinateSystem(input: $input) {\n    ...CoordinateSystem\n    __typename\n  }\n}'

class DeleteCoordinateSystemMutation(BaseModel):
    """No documentation found for this operation."""
    delete_coordinate_system: ID = Field(alias='deleteCoordinateSystem')
    'Delete an unused shared coordinate system. Refused while any scene is rooted in it or any transformation edge touches it. This is the only door a shared space leaves through -- deleting a scene never deletes one. Other system kinds cascade with their owner and cannot be deleted directly'

    class Arguments(BaseModel):
        """Arguments for DeleteCoordinateSystem """
        input: DeleteCoordinateSystemInput

    class Meta:
        """Meta class for DeleteCoordinateSystem """
        document = 'mutation DeleteCoordinateSystem($input: DeleteCoordinateSystemInput!) {\n  deleteCoordinateSystem(input: $input)\n}'

class ClearCoordinateSystemMutation(BaseModel):
    """No documentation found for this operation."""
    clear_coordinate_system: tuple[ID, ...] = Field(alias='clearCoordinateSystem')
    "Delete every registration INTO a shared space in one call, returning the deleted edge ids. The space, the scenes over it (their layers drop to UNREGISTERED) and the space's own claims into wider spaces all survive. Guarded by the space's creator: clearing a space is the space-owner's act"

    class Arguments(BaseModel):
        """Arguments for ClearCoordinateSystem """
        input: ClearCoordinateSystemInput

    class Meta:
        """Meta class for ClearCoordinateSystem """
        document = 'mutation ClearCoordinateSystem($input: ClearCoordinateSystemInput!) {\n  clearCoordinateSystem(input: $input)\n}'

class DeleteRegistrationMutation(BaseModel):
    """No documentation found for this operation."""
    delete_registration: tuple[ID, ...] = Field(alias='deleteRegistration')
    "Un-register a source from a space by naming the source and the space rather than the edge. Deletes every edge from the source's space into that one -- rivals are allowed, so there is no single edge to mean -- and returns their ids. An UNMAPPABLE declaration is not a placement and is never matched"

    class Arguments(BaseModel):
        """Arguments for DeleteRegistration """
        input: DeleteRegistrationInput

    class Meta:
        """Meta class for DeleteRegistration """
        document = 'mutation DeleteRegistration($input: DeleteRegistrationInput!) {\n  deleteRegistration(input: $input)\n}'

class SetKindFeaturesMutation(BaseModel):
    """No documentation found for this operation."""
    set_kind_features: KindShape = Field(alias='setKindFeatures')
    "Declare a kind's features (curators): the parts links name, what may be each, and how many"

    class Arguments(BaseModel):
        """Arguments for SetKindFeatures """
        input: SetKindFeaturesInput

    class Meta:
        """Meta class for SetKindFeatures """
        document = 'fragment KindFeature on KindFeature {\n  key\n  label\n  description\n  cardinality\n  linkables {\n    identifier\n    requires {\n      key\n      operator\n      value\n      __typename\n    }\n    __typename\n  }\n  symbol {\n    source\n    __typename\n  }\n  when {\n    mode\n    conditions {\n      protocol {\n        id\n        name\n        __typename\n      }\n      appliedKinds {\n        id\n        key\n        label\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment KindShape on EntityKind {\n  id\n  key\n  label\n  category\n  symbol {\n    source\n    __typename\n  }\n  features {\n    ...KindFeature\n    __typename\n  }\n  measures {\n    key\n    feature\n    __typename\n  }\n  behaviours {\n    id\n    type\n    __typename\n  }\n  contains {\n    id\n    key\n    label\n    __typename\n  }\n  containsMode\n  __typename\n}\n\nmutation SetKindFeatures($input: SetKindFeaturesInput!) {\n  setKindFeatures(input: $input) {\n    ...KindShape\n    __typename\n  }\n}'

class MoveInstanceMentionMutation(BaseModel):
    """No documentation found for this operation."""
    move_instance_mention: MentionLink = Field(alias='moveInstanceMention')
    'Re-point an instance mention to another thing or feature (curators), checked as if made there; its id and provenance stay'

    class Arguments(BaseModel):
        """Arguments for MoveInstanceMention """
        input: MoveInstanceMentionInput

    class Meta:
        """Meta class for MoveInstanceMention """
        document = 'fragment MentionLink on InstanceMention {\n  id\n  verb\n  feature\n  entity {\n    id\n    name\n    kind {\n      id\n      key\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nmutation MoveInstanceMention($input: MoveInstanceMentionInput!) {\n  moveInstanceMention(input: $input) {\n    ...MentionLink\n    __typename\n  }\n}'

class MoveClassMentionMutation(BaseModel):
    """No documentation found for this operation."""
    move_class_mention: ClassMentionLink = Field(alias='moveClassMention')
    'Re-point a class mention to another kind or feature (curators), checked as if made there; its id and provenance stay'

    class Arguments(BaseModel):
        """Arguments for MoveClassMention """
        input: MoveClassMentionInput

    class Meta:
        """Meta class for MoveClassMention """
        document = 'fragment ClassMentionLink on ClassMention {\n  id\n  verb\n  feature\n  kind {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nmutation MoveClassMention($input: MoveClassMentionInput!) {\n  moveClassMention(input: $input) {\n    ...ClassMentionLink\n    __typename\n  }\n}'

class CreateCuratedEntityMutation(BaseModel):
    """No documentation found for this operation."""
    create_entity: CuratedEntity = Field(alias='createEntity')
    'Create an entity; with a `reference`, return the one holding it'

    class Arguments(BaseModel):
        """Arguments for CreateCuratedEntity """
        input: CreateEntityInput

    class Meta:
        """Meta class for CreateCuratedEntity """
        document = 'fragment CuratedEntity on Entity {\n  id\n  name\n  kind {\n    id\n    key\n    __typename\n  }\n  partOf {\n    id\n    name\n    kind {\n      id\n      key\n      __typename\n    }\n    __typename\n  }\n  projects {\n    id\n    __typename\n  }\n  relations {\n    id\n    type {\n      id\n      label\n      __typename\n    }\n    source {\n      id\n      __typename\n    }\n    target {\n      id\n      __typename\n    }\n    sourceFeature\n    targetFeature\n    __typename\n  }\n  history(inherited: false) {\n    id\n    __typename\n  }\n  attributes\n  __typename\n}\n\nmutation CreateCuratedEntity($input: CreateEntityInput!) {\n  createEntity(input: $input) {\n    ...CuratedEntity\n    __typename\n  }\n}'

class SetKindContainsMutation(BaseModel):
    """No documentation found for this operation."""
    set_kind_contains: KindShape = Field(alias='setKindContains')
    "Declare which structure kinds a kind's things may hold (curators), as a suggestion (offered first) or a rule (nothing else may be part of them)"

    class Arguments(BaseModel):
        """Arguments for SetKindContains """
        input: SetKindContainsInput

    class Meta:
        """Meta class for SetKindContains """
        document = 'fragment KindFeature on KindFeature {\n  key\n  label\n  description\n  cardinality\n  linkables {\n    identifier\n    requires {\n      key\n      operator\n      value\n      __typename\n    }\n    __typename\n  }\n  symbol {\n    source\n    __typename\n  }\n  when {\n    mode\n    conditions {\n      protocol {\n        id\n        name\n        __typename\n      }\n      appliedKinds {\n        id\n        key\n        label\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment KindShape on EntityKind {\n  id\n  key\n  label\n  category\n  symbol {\n    source\n    __typename\n  }\n  features {\n    ...KindFeature\n    __typename\n  }\n  measures {\n    key\n    feature\n    __typename\n  }\n  behaviours {\n    id\n    type\n    __typename\n  }\n  contains {\n    id\n    key\n    label\n    __typename\n  }\n  containsMode\n  __typename\n}\n\nmutation SetKindContains($input: SetKindContainsInput!) {\n  setKindContains(input: $input) {\n    ...KindShape\n    __typename\n  }\n}'

class RequestBigfileUploadMutation(BaseModel):
    """No documentation found for this operation."""
    request_bigfile_upload: BigFileUploadGrant = Field(alias='requestBigfileUpload')
    'Request an upload grant for a big file store'

    class Arguments(BaseModel):
        """Arguments for RequestBigfileUpload """
        input: RequestBigFileUploadInput

    class Meta:
        """Meta class for RequestBigfileUpload """
        document = 'fragment BigFileUploadGrant on BigFileUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  store\n  __typename\n}\n\nmutation RequestBigfileUpload($input: RequestBigFileUploadInput!) {\n  requestBigfileUpload(input: $input) {\n    ...BigFileUploadGrant\n    __typename\n  }\n}'

class FinishBigfileUploadMutation(BaseModel):
    """No documentation found for this operation."""
    finish_bigfile_upload: BigFileStore = Field(alias='finishBigfileUpload')
    'Finalize a big file upload after the client has written the object'

    class Arguments(BaseModel):
        """Arguments for FinishBigfileUpload """
        input: FinishBigFileUploadInput

    class Meta:
        """Meta class for FinishBigfileUpload """
        document = 'fragment BigFileStore on BigFileStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nmutation FinishBigfileUpload($input: FinishBigFileUploadInput!) {\n  finishBigfileUpload(input: $input) {\n    ...BigFileStore\n    __typename\n  }\n}'

class RequestBigfileAccessMutation(BaseModel):
    """No documentation found for this operation."""
    request_bigfile_access: BigFileAccessGrant = Field(alias='requestBigfileAccess')
    'Request temporary S3 read credentials for a big file'

    class Arguments(BaseModel):
        """Arguments for RequestBigfileAccess """
        input: RequestBigFileAccessInput

    class Meta:
        """Meta class for RequestBigfileAccess """
        document = 'fragment BigFileAccessGrant on BigFileAccessGrant {\n  accessKey\n  secretKey\n  sessionToken\n  expiresIn\n  path\n  key\n  bucket\n  __typename\n}\n\nmutation RequestBigfileAccess($input: RequestBigFileAccessInput!) {\n  requestBigfileAccess(input: $input) {\n    ...BigFileAccessGrant\n    __typename\n  }\n}'

class RefreshBigfileUploadMutation(BaseModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_bigfile_upload: BigFileUploadGrant = Field(alias='refreshBigfileUpload')
    "Reissue upload credentials for a bigfile upload still in flight, to the same key, so a write that outlives its credentials carries on. Only the uploader may, never for a finished store, and never past the upload's time limit"

    class Arguments(BaseModel):
        """Arguments for RefreshBigfileUpload """
        input: RefreshUploadInput

    class Meta:
        """Meta class for RefreshBigfileUpload """
        document = 'fragment BigFileUploadGrant on BigFileUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  store\n  __typename\n}\n\nmutation RefreshBigfileUpload($input: RefreshUploadInput!) {\n  refreshBigfileUpload(input: $input) {\n    ...BigFileUploadGrant\n    __typename\n  }\n}'

class RequestFabriksUploadMutation(BaseModel):
    """No documentation found for this operation."""
    request_fabriks_upload: FabriksUploadGrant = Field(alias='requestFabriksUpload')
    'Request an upload grant for a fabriks store. The grant covers the whole prefix, so one request authorizes the manifest, both catalogs and every level'

    class Arguments(BaseModel):
        """Arguments for RequestFabriksUpload """
        pass

    class Meta:
        """Meta class for RequestFabriksUpload """
        document = 'fragment FabriksUploadGrant on FabriksUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}\n\nmutation RequestFabriksUpload {\n  requestFabriksUpload {\n    ...FabriksUploadGrant\n    __typename\n  }\n}'

class FinishFabriksUploadMutation(BaseModel):
    """ Reads the store's `fabriks.json` and refuses a prefix without one -- which is exactly what an
 interrupted upload looks like, since the manifest is written last. So this is the completion
 protocol, not a formality, and the store it returns carries the grid and encoding it read."""
    finish_fabriks_upload: FabriksStore = Field(alias='finishFabriksUpload')
    "Finalize a fabriks upload. This reads the store's `fabriks.json` and refuses a prefix that has none -- which is what an interrupted upload looks like, since the manifest is written last"

    class Arguments(BaseModel):
        """Arguments for FinishFabriksUpload """
        input: FinishFabriksUploadInput

    class Meta:
        """Meta class for FinishFabriksUpload """
        document = 'fragment FabriksStore on FabriksStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  __typename\n}\n\nmutation FinishFabriksUpload($input: FinishFabriksUploadInput!) {\n  finishFabriksUpload(input: $input) {\n    ...FabriksStore\n    __typename\n  }\n}'

class RequestFabriksAccessMutation(BaseModel):
    """No documentation found for this operation."""
    request_fabriks_access: FabriksAccessGrant = Field(alias='requestFabriksAccess')
    "Request temporary S3 read credentials covering a fabriks store's whole prefix"

    class Arguments(BaseModel):
        """Arguments for RequestFabriksAccess """
        input: RequestFabriksAccessInput

    class Meta:
        """Meta class for RequestFabriksAccess """
        document = 'fragment FabriksAccessGrant on FabriksAccessGrant {\n  accessKey\n  secretKey\n  sessionToken\n  expiresIn\n  path\n  key\n  bucket\n  __typename\n}\n\nmutation RequestFabriksAccess($input: RequestFabriksAccessInput!) {\n  requestFabriksAccess(input: $input) {\n    ...FabriksAccessGrant\n    __typename\n  }\n}'

class RefreshFabriksUploadMutation(BaseModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_fabriks_upload: FabriksUploadGrant = Field(alias='refreshFabriksUpload')
    "Reissue upload credentials for a fabriks upload still in flight, to the same key, so a write that outlives its credentials carries on. Only the uploader may, never for a finished store, and never past the upload's time limit"

    class Arguments(BaseModel):
        """Arguments for RefreshFabriksUpload """
        input: RefreshUploadInput

    class Meta:
        """Meta class for RefreshFabriksUpload """
        document = 'fragment FabriksUploadGrant on FabriksUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}\n\nmutation RefreshFabriksUpload($input: RefreshUploadInput!) {\n  refreshFabriksUpload(input: $input) {\n    ...FabriksUploadGrant\n    __typename\n  }\n}'

class RequestKonnektionUploadMutation(BaseModel):
    """No documentation found for this operation."""
    request_konnektion_upload: KonnektionUploadGrant = Field(alias='requestKonnektionUpload')
    'Request an upload grant for a konnektion store. The grant covers the whole prefix, so one request authorizes the manifest, both catalogs and every level'

    class Arguments(BaseModel):
        """Arguments for RequestKonnektionUpload """
        pass

    class Meta:
        """Meta class for RequestKonnektionUpload """
        document = 'fragment KonnektionUploadGrant on KonnektionUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}\n\nmutation RequestKonnektionUpload {\n  requestKonnektionUpload {\n    ...KonnektionUploadGrant\n    __typename\n  }\n}'

class FinishKonnektionUploadMutation(BaseModel):
    """ Reads the store's `konnektion.json` and refuses a prefix without one -- which is exactly what an
 interrupted upload looks like, since the manifest is written last. So this is the completion
 protocol, not a formality, and the store it returns carries the grid and encoding it read."""
    finish_konnektion_upload: KonnektionStore = Field(alias='finishKonnektionUpload')
    "Finalize a konnektion upload. This reads the store's `konnektion.json` and refuses a prefix that has none -- which is what an interrupted upload looks like, since the manifest is written last"

    class Arguments(BaseModel):
        """Arguments for FinishKonnektionUpload """
        input: FinishKonnektionUploadInput

    class Meta:
        """Meta class for FinishKonnektionUpload """
        document = 'fragment KonnektionStore on KonnektionStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  attributes\n  __typename\n}\n\nmutation FinishKonnektionUpload($input: FinishKonnektionUploadInput!) {\n  finishKonnektionUpload(input: $input) {\n    ...KonnektionStore\n    __typename\n  }\n}'

class RequestKonnektionAccessMutation(BaseModel):
    """No documentation found for this operation."""
    request_konnektion_access: KonnektionAccessGrant = Field(alias='requestKonnektionAccess')
    "Request temporary S3 read credentials covering a konnektion store's whole prefix"

    class Arguments(BaseModel):
        """Arguments for RequestKonnektionAccess """
        input: RequestKonnektionAccessInput

    class Meta:
        """Meta class for RequestKonnektionAccess """
        document = 'fragment KonnektionAccessGrant on KonnektionAccessGrant {\n  accessKey\n  secretKey\n  sessionToken\n  expiresIn\n  path\n  key\n  bucket\n  __typename\n}\n\nmutation RequestKonnektionAccess($input: RequestKonnektionAccessInput!) {\n  requestKonnektionAccess(input: $input) {\n    ...KonnektionAccessGrant\n    __typename\n  }\n}'

class RefreshKonnektionUploadMutation(BaseModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_konnektion_upload: KonnektionUploadGrant = Field(alias='refreshKonnektionUpload')
    "Reissue upload credentials for a konnektion upload still in flight, to the same key, so a write that outlives its credentials carries on. Only the uploader may, never for a finished store, and never past the upload's time limit"

    class Arguments(BaseModel):
        """Arguments for RefreshKonnektionUpload """
        input: RefreshUploadInput

    class Meta:
        """Meta class for RefreshKonnektionUpload """
        document = 'fragment KonnektionUploadGrant on KonnektionUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}\n\nmutation RefreshKonnektionUpload($input: RefreshUploadInput!) {\n  refreshKonnektionUpload(input: $input) {\n    ...KonnektionUploadGrant\n    __typename\n  }\n}'

class RequestKulisseUploadMutation(BaseModel):
    """No documentation found for this operation."""
    request_kulisse_upload: KulisseUploadGrant = Field(alias='requestKulisseUpload')
    'Request an upload grant for a kulisse store: one device or scene model, a self-contained binary glTF'

    class Arguments(BaseModel):
        """Arguments for RequestKulisseUpload """
        input: RequestKulisseUploadInput

    class Meta:
        """Meta class for RequestKulisseUpload """
        document = 'fragment KulisseUploadGrant on KulisseUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}\n\nmutation RequestKulisseUpload($input: RequestKulisseUploadInput!) {\n  requestKulisseUpload(input: $input) {\n    ...KulisseUploadGrant\n    __typename\n  }\n}'

class FinishKulisseUploadMutation(BaseModel):
    """ Reads the model's header and JSON chunk and refuses a file that is not a self-contained
 glTF 2.0 model; the store it returns carries the nodes, joints and bounds it read."""
    finish_kulisse_upload: KulisseStore = Field(alias='finishKulisseUpload')
    "Finalize a kulisse upload. This reads the model's header and JSON chunk, records what it says (bounds, nodes, joints) and refuses a file that is not a self-contained glTF 2.0 model"

    class Arguments(BaseModel):
        """Arguments for FinishKulisseUpload """
        input: FinishKulisseUploadInput

    class Meta:
        """Meta class for FinishKulisseUpload """
        document = 'fragment KulisseStore on KulisseStore {\n  id\n  key\n  bucket\n  path\n  sizeBytes\n  ref\n  bounds\n  nodes\n  joints\n  warnings\n  __typename\n}\n\nmutation FinishKulisseUpload($input: FinishKulisseUploadInput!) {\n  finishKulisseUpload(input: $input) {\n    ...KulisseStore\n    __typename\n  }\n}'

class RequestKulisseAccessMutation(BaseModel):
    """No documentation found for this operation."""
    request_kulisse_access: KulisseAccessGrant = Field(alias='requestKulisseAccess')
    'Request temporary S3 read credentials for a kulisse model'

    class Arguments(BaseModel):
        """Arguments for RequestKulisseAccess """
        input: RequestKulisseAccessInput

    class Meta:
        """Meta class for RequestKulisseAccess """
        document = 'fragment KulisseAccessGrant on KulisseAccessGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  region\n  expiresIn\n  store\n  __typename\n}\n\nmutation RequestKulisseAccess($input: RequestKulisseAccessInput!) {\n  requestKulisseAccess(input: $input) {\n    ...KulisseAccessGrant\n    __typename\n  }\n}'

class RefreshKulisseUploadMutation(BaseModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_kulisse_upload: KulisseUploadGrant = Field(alias='refreshKulisseUpload')
    "Reissue upload credentials for a kulisse upload still in flight, to the same key, so a write that outlives its credentials carries on. Only the uploader may, never for a finished store, and never past the upload's time limit"

    class Arguments(BaseModel):
        """Arguments for RefreshKulisseUpload """
        input: RefreshUploadInput

    class Meta:
        """Meta class for RefreshKulisseUpload """
        document = 'fragment KulisseUploadGrant on KulisseUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}\n\nmutation RefreshKulisseUpload($input: RefreshUploadInput!) {\n  refreshKulisseUpload(input: $input) {\n    ...KulisseUploadGrant\n    __typename\n  }\n}'

class RequestMediaUploadMutation(BaseModel):
    """No documentation found for this operation."""
    request_media_upload: MediaUploadGrant = Field(alias='requestMediaUpload')
    'Upload media and return a URL for access'

    class Arguments(BaseModel):
        """Arguments for RequestMediaUpload """
        input: RequestMediaUploadInput

    class Meta:
        """Meta class for RequestMediaUpload """
        document = 'fragment MediaUploadGrant on MediaUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}\n\nmutation RequestMediaUpload($input: RequestMediaUploadInput!) {\n  requestMediaUpload(input: $input) {\n    ...MediaUploadGrant\n    __typename\n  }\n}'

class FinishMediaUploadMutation(BaseModel):
    """No documentation found for this operation."""
    finish_media_upload: MediaStore = Field(alias='finishMediaUpload')
    'Finalize a media upload after the client has written the object'

    class Arguments(BaseModel):
        """Arguments for FinishMediaUpload """
        input: FinishMediaUploadInput

    class Meta:
        """Meta class for FinishMediaUpload """
        document = 'fragment MediaStore on MediaStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nmutation FinishMediaUpload($input: FinishMediaUploadInput!) {\n  finishMediaUpload(input: $input) {\n    ...MediaStore\n    __typename\n  }\n}'

class RequestMediaAccessMutation(BaseModel):
    """No documentation found for this operation."""
    request_media_access: MediaAccessGrant = Field(alias='requestMediaAccess')
    'Request temporary S3 read credentials for a media file'

    class Arguments(BaseModel):
        """Arguments for RequestMediaAccess """
        input: RequestMediaAccessInput

    class Meta:
        """Meta class for RequestMediaAccess """
        document = 'fragment MediaAccessGrant on MediaAccessGrant {\n  accessKey\n  secretKey\n  sessionToken\n  expiresIn\n  path\n  key\n  bucket\n  __typename\n}\n\nmutation RequestMediaAccess($input: RequestMediaAccessInput!) {\n  requestMediaAccess(input: $input) {\n    ...MediaAccessGrant\n    __typename\n  }\n}'

class RefreshMediaUploadMutation(BaseModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_media_upload: MediaUploadGrant = Field(alias='refreshMediaUpload')
    "Reissue upload credentials for a media upload still in flight, to the same key, so a write that outlives its credentials carries on. Only the uploader may, never for a finished store, and never past the upload's time limit"

    class Arguments(BaseModel):
        """Arguments for RefreshMediaUpload """
        input: RefreshUploadInput

    class Meta:
        """Meta class for RefreshMediaUpload """
        document = 'fragment MediaUploadGrant on MediaUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}\n\nmutation RefreshMediaUpload($input: RefreshUploadInput!) {\n  refreshMediaUpload(input: $input) {\n    ...MediaUploadGrant\n    __typename\n  }\n}'

class RequestParquetUploadMutation(BaseModel):
    """No documentation found for this operation."""
    request_parquet_upload: ParquetUploadGrant = Field(alias='requestParquetUpload')
    'Request an upload grant for a Parquet store'

    class Arguments(BaseModel):
        """Arguments for RequestParquetUpload """
        input: RequestParquetUploadInput

    class Meta:
        """Meta class for RequestParquetUpload """
        document = 'fragment ParquetUploadGrant on ParquetUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}\n\nmutation RequestParquetUpload($input: RequestParquetUploadInput!) {\n  requestParquetUpload(input: $input) {\n    ...ParquetUploadGrant\n    __typename\n  }\n}'

class FinishParquetUploadMutation(BaseModel):
    """No documentation found for this operation."""
    finish_parquet_upload: ParquetStore = Field(alias='finishParquetUpload')
    'Finalize a Parquet upload after the client has written the object'

    class Arguments(BaseModel):
        """Arguments for FinishParquetUpload """
        input: FinishParquetUploadInput

    class Meta:
        """Meta class for FinishParquetUpload """
        document = 'fragment ParquetStore on ParquetStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nmutation FinishParquetUpload($input: FinishParquetUploadInput!) {\n  finishParquetUpload(input: $input) {\n    ...ParquetStore\n    __typename\n  }\n}'

class RequestParquetAccessMutation(BaseModel):
    """No documentation found for this operation."""
    request_parquet_access: ParquetAccessGrant = Field(alias='requestParquetAccess')
    'Request temporary S3 read credentials for a Parquet file'

    class Arguments(BaseModel):
        """Arguments for RequestParquetAccess """
        input: RequestParquetAccessInput

    class Meta:
        """Meta class for RequestParquetAccess """
        document = 'fragment ParquetAccessGrant on ParquetAccessGrant {\n  accessKey\n  secretKey\n  sessionToken\n  expiresIn\n  path\n  key\n  bucket\n  __typename\n}\n\nmutation RequestParquetAccess($input: RequestParquetAccessInput!) {\n  requestParquetAccess(input: $input) {\n    ...ParquetAccessGrant\n    __typename\n  }\n}'

class RefreshParquetUploadMutation(BaseModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_parquet_upload: ParquetUploadGrant = Field(alias='refreshParquetUpload')
    "Reissue upload credentials for a parquet upload still in flight, to the same key, so a write that outlives its credentials carries on. Only the uploader may, never for a finished store, and never past the upload's time limit"

    class Arguments(BaseModel):
        """Arguments for RefreshParquetUpload """
        input: RefreshUploadInput

    class Meta:
        """Meta class for RefreshParquetUpload """
        document = 'fragment ParquetUploadGrant on ParquetUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}\n\nmutation RefreshParquetUpload($input: RefreshUploadInput!) {\n  refreshParquetUpload(input: $input) {\n    ...ParquetUploadGrant\n    __typename\n  }\n}'

class RequestSparseUploadMutation(BaseModel):
    """No documentation found for this operation."""
    request_sparse_upload: SparseUploadGrant = Field(alias='requestSparseUpload')
    "Request an upload grant for a sparse store. The grant covers the whole prefix, so one request authorizes the group's metadata and all three of its arrays. It declares nothing about the matrix: the group states its encoding, shape and chunking, and the server reads them when the upload is finished"

    class Arguments(BaseModel):
        """Arguments for RequestSparseUpload """
        pass

    class Meta:
        """Meta class for RequestSparseUpload """
        document = 'fragment SparseUploadGrant on SparseUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}\n\nmutation RequestSparseUpload {\n  requestSparseUpload {\n    ...SparseUploadGrant\n    __typename\n  }\n}'

class FinishSparseUploadMutation(BaseModel):
    """No documentation found for this operation."""
    finish_sparse_upload: SparseStore = Field(alias='finishSparseUpload')
    "Finalize a sparse upload, which is when the group's own metadata is read. A missing encoding, a missing array, or an `indptr` whose length contradicts the declared shape are all refused here -- that is what an interrupted upload looks like, and catching it now beats a reader discovering it later"

    class Arguments(BaseModel):
        """Arguments for FinishSparseUpload """
        input: FinishSparseUploadInput

    class Meta:
        """Meta class for FinishSparseUpload """
        document = 'fragment SparseStore on SparseStore {\n  id\n  key\n  bucket\n  path\n  spec\n  shape\n  layouts {\n    path\n    encoding\n    encodingVersion\n    indexedAxis\n    indexOrder\n    nnz\n    dtype\n    chunks\n    rangeReadable\n    __typename\n  }\n  __typename\n}\n\nmutation FinishSparseUpload($input: FinishSparseUploadInput!) {\n  finishSparseUpload(input: $input) {\n    ...SparseStore\n    __typename\n  }\n}'

class RefreshSparseUploadMutation(BaseModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_sparse_upload: SparseUploadGrant = Field(alias='refreshSparseUpload')
    'Reissue upload credentials for a sparse store whose upload is still in flight, for the reason `refreshZarrUpload` exists: three chunked arrays of a large matrix take long enough that a write can outlive its session token. Refuses a store that is already populated -- that is an overwrite, not a resumption'

    class Arguments(BaseModel):
        """Arguments for RefreshSparseUpload """
        input: RefreshUploadInput

    class Meta:
        """Meta class for RefreshSparseUpload """
        document = 'fragment SparseUploadGrant on SparseUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}\n\nmutation RefreshSparseUpload($input: RefreshUploadInput!) {\n  refreshSparseUpload(input: $input) {\n    ...SparseUploadGrant\n    __typename\n  }\n}'

class RequestZarrUploadMutation(BaseModel):
    """No documentation found for this operation."""
    request_zarr_upload: ZarrUploadGrant = Field(alias='requestZarrUpload')
    'Request an upload grant for a Zarr store'

    class Arguments(BaseModel):
        """Arguments for RequestZarrUpload """
        input: RequestZarrUploadInput

    class Meta:
        """Meta class for RequestZarrUpload """
        document = 'fragment ZarrUploadGrant on ZarrUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}\n\nmutation RequestZarrUpload($input: RequestZarrUploadInput!) {\n  requestZarrUpload(input: $input) {\n    ...ZarrUploadGrant\n    __typename\n  }\n}'

class FinishZarrUploadMutation(BaseModel):
    """No documentation found for this operation."""
    finish_zarr_upload: ZarrStore = Field(alias='finishZarrUpload')
    'Finalize a Zarr upload after the client has written the object'

    class Arguments(BaseModel):
        """Arguments for FinishZarrUpload """
        input: FinishZarrUploadInput

    class Meta:
        """Meta class for FinishZarrUpload """
        document = 'fragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nmutation FinishZarrUpload($input: FinishZarrUploadInput!) {\n  finishZarrUpload(input: $input) {\n    ...ZarrStore\n    __typename\n  }\n}'

class RequestZarrAccessMutation(BaseModel):
    """No documentation found for this operation."""
    request_zarr_access: ZarrAccessGrant = Field(alias='requestZarrAccess')
    'Request temporary S3 read credentials for a Zarr store'

    class Arguments(BaseModel):
        """Arguments for RequestZarrAccess """
        input: RequestZarrAccessInput

    class Meta:
        """Meta class for RequestZarrAccess """
        document = 'fragment ZarrAccessGrant on ZarrAccessGrant {\n  accessKey\n  secretKey\n  sessionToken\n  expiresIn\n  path\n  key\n  bucket\n  __typename\n}\n\nmutation RequestZarrAccess($input: RequestZarrAccessInput!) {\n  requestZarrAccess(input: $input) {\n    ...ZarrAccessGrant\n    __typename\n  }\n}'

class RefreshZarrUploadMutation(BaseModel):
    """ Reissues credentials for an upload still in flight, to the same key: a write that outlives its
 credentials asks for this before they expire and carries on. Only the uploader may."""
    refresh_zarr_upload: ZarrUploadGrant = Field(alias='refreshZarrUpload')
    "Reissue upload credentials for a Zarr store whose upload is still in flight. A grant's credentials expire, and clients hold the session token as a static credential, so a write large enough to outlive its session dies partway through. This returns a fresh session against the same prefix so the write can carry on. Refuses a store that is already populated -- that is an overwrite, not a resumption"

    class Arguments(BaseModel):
        """Arguments for RefreshZarrUpload """
        input: RefreshUploadInput

    class Meta:
        """Meta class for RefreshZarrUpload """
        document = 'fragment ZarrUploadGrant on ZarrUploadGrant {\n  accessKey\n  secretKey\n  sessionToken\n  path\n  key\n  bucket\n  expiresIn\n  maxBytes\n  store\n  __typename\n}\n\nmutation RefreshZarrUpload($input: RefreshUploadInput!) {\n  refreshZarrUpload(input: $input) {\n    ...ZarrUploadGrant\n    __typename\n  }\n}'

class DeleteDerivedMutation(BaseModel):
    """ Everything made from one object, transitively; the object stays. `ownOnly` keeps it to what the calling app made."""
    delete_derived: tuple[ID, ...] = Field(alias='deleteDerived')
    'Delete everything made from one object -- derived data, data computed within a shape, shapes refined or converted from it, series converted out of a file, files exported from a dataset, transitively -- and keep the object. Every row is held to its own owner and delete guards before anything goes; one refusal deletes nothing. Answers the `<kind>:<id>` keys deleted; nothing made from it deletes nothing (`preflightDeleteDerived` lists what it takes)'

    class Arguments(BaseModel):
        """Arguments for DeleteDerived """
        kind: LineageNodeKind
        id: ID
        own_only: Annotated[bool | None, GraphQLDefault('False')] = Field(validation_alias=AliasChoices('own_only', 'ownOnly'), serialization_alias='ownOnly', default=None)

    class Meta:
        """Meta class for DeleteDerived """
        document = 'mutation DeleteDerived($kind: LineageNodeKind!, $id: ID!, $ownOnly: Boolean! = false) {\n  deleteDerived(input: { kind: $kind, id: $id, ownOnly: $ownOnly })\n}'

class EnsureEntityKindMutation(BaseModel):
    """ Get-or-create by key."""
    ensure_entity_kind: EntityKind = Field(alias='ensureEntityKind')
    'The kind of this key, made on first ask'

    class Arguments(BaseModel):
        """Arguments for EnsureEntityKind """
        input: EnsureEntityKindInput

    class Meta:
        """Meta class for EnsureEntityKind """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment EntityKind on EntityKind {\n  descriptors\n  id\n  key\n  label\n  description\n  category\n  measurable\n  binds {\n    id\n    key\n    __typename\n  }\n  bears {\n    id\n    key\n    __typename\n  }\n  smiles\n  symbol {\n    hash\n    __typename\n  }\n  identifiers {\n    source\n    accession\n    url\n    __typename\n  }\n  fluoresces\n  stains\n  behaviours {\n    id\n    type\n    target {\n      id\n      key\n      __typename\n    }\n    excitation\n    emission\n    absorbance\n    stainVector\n    offer {\n      vendor\n      catalogNumber\n      packSize\n      url\n      __typename\n    }\n    __typename\n  }\n  attributes {\n    ...Parameter\n    __typename\n  }\n  __typename\n}\n\nmutation EnsureEntityKind($input: EnsureEntityKindInput!) {\n  ensureEntityKind(input: $input) {\n    ...EntityKind\n    __typename\n  }\n}'

class DeleteEntityKindMutation(BaseModel):
    """No documentation found for this operation."""
    delete_entity_kind: ID = Field(alias='deleteEntityKind')
    'Trash a kind; refused while anything is of it or labelled as it unless `cascade`, which takes those along (see `preflightDeleteEntityKind`). Restorable until purged'

    class Arguments(BaseModel):
        """Arguments for DeleteEntityKind """
        input: DeleteEntityKindInput

    class Meta:
        """Meta class for DeleteEntityKind """
        document = 'mutation DeleteEntityKind($input: DeleteEntityKindInput!) {\n  deleteEntityKind(input: $input)\n}'

class CreateEntityMutation(BaseModel):
    """ With `reference`, get-or-create: the same reference names the same entity."""
    create_entity: Entity = Field(alias='createEntity')
    'Create an entity; with a `reference`, return the one holding it'

    class Arguments(BaseModel):
        """Arguments for CreateEntity """
        input: CreateEntityInput

    class Meta:
        """Meta class for CreateEntity """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment EntityKind on EntityKind {\n  descriptors\n  id\n  key\n  label\n  description\n  category\n  measurable\n  binds {\n    id\n    key\n    __typename\n  }\n  bears {\n    id\n    key\n    __typename\n  }\n  smiles\n  symbol {\n    hash\n    __typename\n  }\n  identifiers {\n    source\n    accession\n    url\n    __typename\n  }\n  fluoresces\n  stains\n  behaviours {\n    id\n    type\n    target {\n      id\n      key\n      __typename\n    }\n    excitation\n    emission\n    absorbance\n    stainVector\n    offer {\n      vendor\n      catalogNumber\n      packSize\n      url\n      __typename\n    }\n    __typename\n  }\n  attributes {\n    ...Parameter\n    __typename\n  }\n  __typename\n}\n\nfragment Entity on Entity {\n  descriptors\n  id\n  name\n  reference\n  kind {\n    ...EntityKind\n    __typename\n  }\n  partOf {\n    id\n    name\n    __typename\n  }\n  sample {\n    id\n    name\n    __typename\n  }\n  subject {\n    id\n    name\n    __typename\n  }\n  attributes\n  withheldAttributes\n  createdAt\n  __typename\n}\n\nmutation CreateEntity($input: CreateEntityInput!) {\n  createEntity(input: $input) {\n    ...Entity\n    __typename\n  }\n}'

class UpdateEntityMutation(BaseModel):
    """No documentation found for this operation."""
    update_entity: Entity = Field(alias='updateEntity')
    'Rename or redescribe an entity, or set its frame'

    class Arguments(BaseModel):
        """Arguments for UpdateEntity """
        input: UpdateEntityInput

    class Meta:
        """Meta class for UpdateEntity """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment EntityKind on EntityKind {\n  descriptors\n  id\n  key\n  label\n  description\n  category\n  measurable\n  binds {\n    id\n    key\n    __typename\n  }\n  bears {\n    id\n    key\n    __typename\n  }\n  smiles\n  symbol {\n    hash\n    __typename\n  }\n  identifiers {\n    source\n    accession\n    url\n    __typename\n  }\n  fluoresces\n  stains\n  behaviours {\n    id\n    type\n    target {\n      id\n      key\n      __typename\n    }\n    excitation\n    emission\n    absorbance\n    stainVector\n    offer {\n      vendor\n      catalogNumber\n      packSize\n      url\n      __typename\n    }\n    __typename\n  }\n  attributes {\n    ...Parameter\n    __typename\n  }\n  __typename\n}\n\nfragment Entity on Entity {\n  descriptors\n  id\n  name\n  reference\n  kind {\n    ...EntityKind\n    __typename\n  }\n  partOf {\n    id\n    name\n    __typename\n  }\n  sample {\n    id\n    name\n    __typename\n  }\n  subject {\n    id\n    name\n    __typename\n  }\n  attributes\n  withheldAttributes\n  createdAt\n  __typename\n}\n\nmutation UpdateEntity($input: UpdateEntityInput!) {\n  updateEntity(input: $input) {\n    ...Entity\n    __typename\n  }\n}'

class DeleteEntityMutation(BaseModel):
    """No documentation found for this operation."""
    delete_entity: ID = Field(alias='deleteEntity')
    'Trash a thing; refused while it has parts, mentions, participations or relations unless `cascade`, which takes them along (see `preflightDeleteEntity`). Restorable until purged'

    class Arguments(BaseModel):
        """Arguments for DeleteEntity """
        input: DeleteEntityInput

    class Meta:
        """Meta class for DeleteEntity """
        document = 'mutation DeleteEntity($input: DeleteEntityInput!) {\n  deleteEntity(input: $input)\n}'

class CreateInstanceMentionMutation(BaseModel):
    """No documentation found for this operation."""
    create_instance_mention: InstanceMention = Field(alias='createInstanceMention')
    'Say data is about a thing (MEASURES) or shows where it is (MARKS)'

    class Arguments(BaseModel):
        """Arguments for CreateInstanceMention """
        input: CreateInstanceMentionInput

    class Meta:
        """Meta class for CreateInstanceMention """
        document = 'fragment InstanceMention on InstanceMention {\n  id\n  verb\n  entity {\n    id\n    name\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  scalar {\n    id\n    __typename\n  }\n  measurement {\n    id\n    start\n    __typename\n  }\n  __typename\n}\n\nmutation CreateInstanceMention($input: CreateInstanceMentionInput!) {\n  createInstanceMention(input: $input) {\n    ...InstanceMention\n    __typename\n  }\n}'

class CreateClassMentionMutation(BaseModel):
    """No documentation found for this operation."""
    create_class_mention: ClassMention = Field(alias='createClassMention')
    'Say data shows a kind (LABELS) or one of it (CLASSIFIES)'

    class Arguments(BaseModel):
        """Arguments for CreateClassMention """
        input: CreateClassMentionInput

    class Meta:
        """Meta class for CreateClassMention """
        document = 'fragment ClassMention on ClassMention {\n  id\n  verb\n  kind {\n    id\n    key\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  __typename\n}\n\nmutation CreateClassMention($input: CreateClassMentionInput!) {\n  createClassMention(input: $input) {\n    ...ClassMention\n    __typename\n  }\n}'

class MentionLabelsMutationMentionLabels(BaseModel):
    """The mentions a mask's labels made"""
    typename: Literal['LabelMentions'] = Field(alias='__typename', default='LabelMentions', exclude=True)
    instances: tuple[InstanceMention, ...]
    classes: tuple[ClassMention, ...]
    model_config = ConfigDict(frozen=True)

class MentionLabelsMutation(BaseModel):
    """ A whole mask in one call: instance labels to entities, class labels to kinds."""
    mention_labels: MentionLabelsMutationMentionLabels = Field(alias='mentionLabels')
    "Mention a whole mask's labels: instance labels MARK entities, semantic ones CLASSIFY kinds"

    class Arguments(BaseModel):
        """Arguments for MentionLabels """
        input: MentionLabelsInput

    class Meta:
        """Meta class for MentionLabels """
        document = 'fragment ClassMention on ClassMention {\n  id\n  verb\n  kind {\n    id\n    key\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  __typename\n}\n\nfragment InstanceMention on InstanceMention {\n  id\n  verb\n  entity {\n    id\n    name\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  scalar {\n    id\n    __typename\n  }\n  measurement {\n    id\n    start\n    __typename\n  }\n  __typename\n}\n\nmutation MentionLabels($input: MentionLabelsInput!) {\n  mentionLabels(input: $input) {\n    instances {\n      ...InstanceMention\n      __typename\n    }\n    classes {\n      ...ClassMention\n      __typename\n    }\n    __typename\n  }\n}'

class DeleteInstanceMentionMutation(BaseModel):
    """No documentation found for this operation."""
    delete_instance_mention: ID = Field(alias='deleteInstanceMention')
    'Delete an instance mention'

    class Arguments(BaseModel):
        """Arguments for DeleteInstanceMention """
        input: DeleteMentionInput

    class Meta:
        """Meta class for DeleteInstanceMention """
        document = 'mutation DeleteInstanceMention($input: DeleteMentionInput!) {\n  deleteInstanceMention(input: $input)\n}'

class DeleteClassMentionMutation(BaseModel):
    """No documentation found for this operation."""
    delete_class_mention: ID = Field(alias='deleteClassMention')
    'Delete a class mention'

    class Arguments(BaseModel):
        """Arguments for DeleteClassMention """
        input: DeleteMentionInput

    class Meta:
        """Meta class for DeleteClassMention """
        document = 'mutation DeleteClassMention($input: DeleteMentionInput!) {\n  deleteClassMention(input: $input)\n}'

class CreateProtocolMutation(BaseModel):
    """No documentation found for this operation."""
    create_protocol: Protocol = Field(alias='createProtocol')
    'Create a protocol, or a new version of one'

    class Arguments(BaseModel):
        """Arguments for CreateProtocol """
        input: CreateProtocolInput

    class Meta:
        """Meta class for CreateProtocol """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment Protocol on Protocol {\n  descriptors\n  id\n  name\n  symbol {\n    hash\n    source\n    __typename\n  }\n  description\n  document\n  action\n  roles {\n    key\n    direction\n    madeFrom\n    kinds {\n      id\n      key\n      label\n      __typename\n    }\n    categories\n    min\n    max\n    parameters {\n      ...Parameter\n      __typename\n    }\n    __typename\n  }\n  parameters {\n    ...Parameter\n    __typename\n  }\n  version {\n    id\n    number\n    __typename\n  }\n  __typename\n}\n\nmutation CreateProtocol($input: CreateProtocolInput!) {\n  createProtocol(input: $input) {\n    ...Protocol\n    __typename\n  }\n}'

class DeleteProtocolMutation(BaseModel):
    """No documentation found for this operation."""
    delete_protocol: ID = Field(alias='deleteProtocol')
    'Delete a protocol no event cites'

    class Arguments(BaseModel):
        """Arguments for DeleteProtocol """
        input: DeleteProtocolInput

    class Meta:
        """Meta class for DeleteProtocol """
        document = 'mutation DeleteProtocol($input: DeleteProtocolInput!) {\n  deleteProtocol(input: $input)\n}'

class RecordEventMutation(BaseModel):
    """No documentation found for this operation."""
    record_event: Event = Field(alias='recordEvent')
    'Record a procedure (its participants and the entities it brought out), a measurement (the data it acquired, and of what) or an occurrence'

    class Arguments(BaseModel):
        """Arguments for RecordEvent """
        input: RecordEventInput

    class Meta:
        """Meta class for RecordEvent """
        document = 'fragment InstanceMention on InstanceMention {\n  id\n  verb\n  entity {\n    id\n    name\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  scalar {\n    id\n    __typename\n  }\n  measurement {\n    id\n    start\n    __typename\n  }\n  __typename\n}\n\nfragment Participant on Participant {\n  id\n  role\n  direction\n  parameters\n  amount\n  entity {\n    id\n    name\n    __typename\n  }\n  madeFrom {\n    id\n    role\n    entity {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Event on Event {\n  descriptors\n  id\n  category\n  name\n  protocol {\n    id\n    name\n    __typename\n  }\n  protocolVersion {\n    id\n    number\n    __typename\n  }\n  start\n  end\n  note\n  revision\n  parameters\n  setup {\n    id\n    name\n    category\n    __typename\n  }\n  participants {\n    ...Participant\n    __typename\n  }\n  measured {\n    ...InstanceMention\n    __typename\n  }\n  __typename\n}\n\nmutation RecordEvent($input: RecordEventInput!) {\n  recordEvent(input: $input) {\n    ...Event\n    __typename\n  }\n}'

class UpdateEventMutation(BaseModel):
    """No documentation found for this operation."""
    update_event: Event = Field(alias='updateEvent')
    'Edit an event in place; its history keeps what it was'

    class Arguments(BaseModel):
        """Arguments for UpdateEvent """
        input: UpdateEventInput

    class Meta:
        """Meta class for UpdateEvent """
        document = 'fragment InstanceMention on InstanceMention {\n  id\n  verb\n  entity {\n    id\n    name\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  scalar {\n    id\n    __typename\n  }\n  measurement {\n    id\n    start\n    __typename\n  }\n  __typename\n}\n\nfragment Participant on Participant {\n  id\n  role\n  direction\n  parameters\n  amount\n  entity {\n    id\n    name\n    __typename\n  }\n  madeFrom {\n    id\n    role\n    entity {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Event on Event {\n  descriptors\n  id\n  category\n  name\n  protocol {\n    id\n    name\n    __typename\n  }\n  protocolVersion {\n    id\n    number\n    __typename\n  }\n  start\n  end\n  note\n  revision\n  parameters\n  setup {\n    id\n    name\n    category\n    __typename\n  }\n  participants {\n    ...Participant\n    __typename\n  }\n  measured {\n    ...InstanceMention\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateEvent($input: UpdateEventInput!) {\n  updateEvent(input: $input) {\n    ...Event\n    __typename\n  }\n}'

class DeleteEventMutation(BaseModel):
    """No documentation found for this operation."""
    delete_event: ID = Field(alias='deleteEvent')
    'Delete an event, its participations and the mentions filing data under it; its history keeps them'

    class Arguments(BaseModel):
        """Arguments for DeleteEvent """
        input: DeleteEventInput

    class Meta:
        """Meta class for DeleteEvent """
        document = 'mutation DeleteEvent($input: DeleteEventInput!) {\n  deleteEvent(input: $input)\n}'

class CreateProjectMutation(BaseModel):
    """No documentation found for this operation."""
    create_project: Project = Field(alias='createProject')
    'Create a project, with the entities it starts with'

    class Arguments(BaseModel):
        """Arguments for CreateProject """
        input: CreateProjectInput

    class Meta:
        """Meta class for CreateProject """
        document = 'fragment Project on Project {\n  descriptors\n  id\n  name\n  description\n  __typename\n}\n\nmutation CreateProject($input: CreateProjectInput!) {\n  createProject(input: $input) {\n    ...Project\n    __typename\n  }\n}'

class UpdateProjectMutation(BaseModel):
    """No documentation found for this operation."""
    update_project: Project = Field(alias='updateProject')
    'Rename or redescribe a project'

    class Arguments(BaseModel):
        """Arguments for UpdateProject """
        input: UpdateProjectInput

    class Meta:
        """Meta class for UpdateProject """
        document = 'fragment Project on Project {\n  descriptors\n  id\n  name\n  description\n  __typename\n}\n\nmutation UpdateProject($input: UpdateProjectInput!) {\n  updateProject(input: $input) {\n    ...Project\n    __typename\n  }\n}'

class AddToProjectMutation(BaseModel):
    """No documentation found for this operation."""
    add_to_project: Project = Field(alias='addToProject')
    'Add entities to a project; their parts come along'

    class Arguments(BaseModel):
        """Arguments for AddToProject """
        input: ProjectMembersInput

    class Meta:
        """Meta class for AddToProject """
        document = 'fragment Project on Project {\n  descriptors\n  id\n  name\n  description\n  __typename\n}\n\nmutation AddToProject($input: ProjectMembersInput!) {\n  addToProject(input: $input) {\n    ...Project\n    __typename\n  }\n}'

class RemoveFromProjectMutation(BaseModel):
    """No documentation found for this operation."""
    remove_from_project: Project = Field(alias='removeFromProject')
    'Take entities out of a project; the entities stay'

    class Arguments(BaseModel):
        """Arguments for RemoveFromProject """
        input: ProjectMembersInput

    class Meta:
        """Meta class for RemoveFromProject """
        document = 'fragment Project on Project {\n  descriptors\n  id\n  name\n  description\n  __typename\n}\n\nmutation RemoveFromProject($input: ProjectMembersInput!) {\n  removeFromProject(input: $input) {\n    ...Project\n    __typename\n  }\n}'

class DeleteProjectMutation(BaseModel):
    """No documentation found for this operation."""
    delete_project: ID = Field(alias='deleteProject')
    'Delete a project; its entities stay'

    class Arguments(BaseModel):
        """Arguments for DeleteProject """
        input: DeleteProjectInput

    class Meta:
        """Meta class for DeleteProject """
        document = 'mutation DeleteProject($input: DeleteProjectInput!) {\n  deleteProject(input: $input)\n}'

class UpdateEntityKindMutation(BaseModel):
    """No documentation found for this operation."""
    update_entity_kind: EntityKind = Field(alias='updateEntityKind')
    'Relabel, redescribe or recategorize a kind'

    class Arguments(BaseModel):
        """Arguments for UpdateEntityKind """
        input: UpdateEntityKindInput

    class Meta:
        """Meta class for UpdateEntityKind """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment EntityKind on EntityKind {\n  descriptors\n  id\n  key\n  label\n  description\n  category\n  measurable\n  binds {\n    id\n    key\n    __typename\n  }\n  bears {\n    id\n    key\n    __typename\n  }\n  smiles\n  symbol {\n    hash\n    __typename\n  }\n  identifiers {\n    source\n    accession\n    url\n    __typename\n  }\n  fluoresces\n  stains\n  behaviours {\n    id\n    type\n    target {\n      id\n      key\n      __typename\n    }\n    excitation\n    emission\n    absorbance\n    stainVector\n    offer {\n      vendor\n      catalogNumber\n      packSize\n      url\n      __typename\n    }\n    __typename\n  }\n  attributes {\n    ...Parameter\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateEntityKind($input: UpdateEntityKindInput!) {\n  updateEntityKind(input: $input) {\n    ...EntityKind\n    __typename\n  }\n}'

class UpdateProtocolMutation(BaseModel):
    """No documentation found for this operation."""
    update_protocol: Protocol = Field(alias='updateProtocol')
    'Edit a protocol; the save is its next version, and recorded events keep theirs'

    class Arguments(BaseModel):
        """Arguments for UpdateProtocol """
        input: UpdateProtocolInput

    class Meta:
        """Meta class for UpdateProtocol """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment Protocol on Protocol {\n  descriptors\n  id\n  name\n  symbol {\n    hash\n    source\n    __typename\n  }\n  description\n  document\n  action\n  roles {\n    key\n    direction\n    madeFrom\n    kinds {\n      id\n      key\n      label\n      __typename\n    }\n    categories\n    min\n    max\n    parameters {\n      ...Parameter\n      __typename\n    }\n    __typename\n  }\n  parameters {\n    ...Parameter\n    __typename\n  }\n  version {\n    id\n    number\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateProtocol($input: UpdateProtocolInput!) {\n  updateProtocol(input: $input) {\n    ...Protocol\n    __typename\n  }\n}'

class PinProjectMutationPinProject(BaseModel):
    """One piece of work, such as a study: the entities added to it, and everything they are made of"""
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    id: ID
    pinned: bool
    'Whether you pinned it to your home'
    model_config = ConfigDict(frozen=True)

class PinProjectMutation(BaseModel):
    """No documentation found for this operation."""
    pin_project: PinProjectMutationPinProject = Field(alias='pinProject')
    'Pin a project to your home, or unpin it'

    class Arguments(BaseModel):
        """Arguments for PinProject """
        input: PinProjectInput

    class Meta:
        """Meta class for PinProject """
        document = 'mutation PinProject($input: PinProjectInput!) {\n  pinProject(input: $input) {\n    id\n    pinned\n    __typename\n  }\n}'

class DesignProjectMutation(BaseModel):
    """No documentation found for this operation."""
    design_project: ProjectDesign = Field(alias='designProject')
    'Make a project or change its design in one go: name, layout (slots that decide what may be in it, and whom a rule brings in), groups (sorted by recorded events), members to add, users to keep blind'

    class Arguments(BaseModel):
        """Arguments for DesignProject """
        input: DesignProjectInput

    class Meta:
        """Meta class for DesignProject """
        document = 'fragment EventRule on EventRule {\n  protocol\n  role\n  where {\n    parameter\n    equals\n    __typename\n  }\n  has {\n    attribute\n    equals\n    __typename\n  }\n  withKind {\n    id\n    key\n    label\n    __typename\n  }\n  withEntity\n  after\n  before\n  __typename\n}\n\nfragment ProjectDesign on Project {\n  id\n  name\n  blinded\n  owned\n  codeNames\n  layout {\n    key\n    label\n    kinds {\n      id\n      key\n      label\n      __typename\n    }\n    categories\n    min\n    max\n    include {\n      ...EventRule\n      __typename\n    }\n    members {\n      id\n      name\n      __typename\n    }\n    included\n    __typename\n  }\n  groups {\n    key\n    label\n    slot\n    rule {\n      ...EventRule\n      __typename\n    }\n    members {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n  allocation {\n    entity {\n      id\n      name\n      __typename\n    }\n    groups\n    status\n    __typename\n  }\n  blindTo {\n    protocol {\n      id\n      name\n      __typename\n    }\n    hide\n    roles\n    __typename\n  }\n  blindAttributes {\n    kind {\n      id\n      key\n      __typename\n    }\n    attributes\n    __typename\n  }\n  __typename\n}\n\nmutation DesignProject($input: DesignProjectInput!) {\n  designProject(input: $input) {\n    ...ProjectDesign\n    __typename\n  }\n}'

class BlindProjectMutation(BaseModel):
    """No documentation found for this operation."""
    blind_project: ProjectDesign = Field(alias='blindProject')
    "Keep users blind to a project's groups: they see its members by code, not the events that sorted them. Its owner only"

    class Arguments(BaseModel):
        """Arguments for BlindProject """
        input: ProjectBlindInput

    class Meta:
        """Meta class for BlindProject """
        document = 'fragment EventRule on EventRule {\n  protocol\n  role\n  where {\n    parameter\n    equals\n    __typename\n  }\n  has {\n    attribute\n    equals\n    __typename\n  }\n  withKind {\n    id\n    key\n    label\n    __typename\n  }\n  withEntity\n  after\n  before\n  __typename\n}\n\nfragment ProjectDesign on Project {\n  id\n  name\n  blinded\n  owned\n  codeNames\n  layout {\n    key\n    label\n    kinds {\n      id\n      key\n      label\n      __typename\n    }\n    categories\n    min\n    max\n    include {\n      ...EventRule\n      __typename\n    }\n    members {\n      id\n      name\n      __typename\n    }\n    included\n    __typename\n  }\n  groups {\n    key\n    label\n    slot\n    rule {\n      ...EventRule\n      __typename\n    }\n    members {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n  allocation {\n    entity {\n      id\n      name\n      __typename\n    }\n    groups\n    status\n    __typename\n  }\n  blindTo {\n    protocol {\n      id\n      name\n      __typename\n    }\n    hide\n    roles\n    __typename\n  }\n  blindAttributes {\n    kind {\n      id\n      key\n      __typename\n    }\n    attributes\n    __typename\n  }\n  __typename\n}\n\nmutation BlindProject($input: ProjectBlindInput!) {\n  blindProject(input: $input) {\n    ...ProjectDesign\n    __typename\n  }\n}'

class UnblindProjectMutation(BaseModel):
    """No documentation found for this operation."""
    unblind_project: ProjectDesign = Field(alias='unblindProject')
    'Lift the blinding for some users, or for everyone; each lifting is recorded. Its owner only'

    class Arguments(BaseModel):
        """Arguments for UnblindProject """
        input: ProjectBlindInput

    class Meta:
        """Meta class for UnblindProject """
        document = 'fragment EventRule on EventRule {\n  protocol\n  role\n  where {\n    parameter\n    equals\n    __typename\n  }\n  has {\n    attribute\n    equals\n    __typename\n  }\n  withKind {\n    id\n    key\n    label\n    __typename\n  }\n  withEntity\n  after\n  before\n  __typename\n}\n\nfragment ProjectDesign on Project {\n  id\n  name\n  blinded\n  owned\n  codeNames\n  layout {\n    key\n    label\n    kinds {\n      id\n      key\n      label\n      __typename\n    }\n    categories\n    min\n    max\n    include {\n      ...EventRule\n      __typename\n    }\n    members {\n      id\n      name\n      __typename\n    }\n    included\n    __typename\n  }\n  groups {\n    key\n    label\n    slot\n    rule {\n      ...EventRule\n      __typename\n    }\n    members {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n  allocation {\n    entity {\n      id\n      name\n      __typename\n    }\n    groups\n    status\n    __typename\n  }\n  blindTo {\n    protocol {\n      id\n      name\n      __typename\n    }\n    hide\n    roles\n    __typename\n  }\n  blindAttributes {\n    kind {\n      id\n      key\n      __typename\n    }\n    attributes\n    __typename\n  }\n  __typename\n}\n\nmutation UnblindProject($input: ProjectBlindInput!) {\n  unblindProject(input: $input) {\n    ...ProjectDesign\n    __typename\n  }\n}'

class SetPartOfMutation(BaseModel):
    """ What a thing that is part of nothing is in: set once, never moved."""
    set_part_of: Entity = Field(alias='setPartOf')
    'Say what a thing that is part of nothing is in; it and its parts go below it. Said once: a thing already in something is never moved, and a thing cannot be in its own part'

    class Arguments(BaseModel):
        """Arguments for SetPartOf """
        input: SetPartOfInput

    class Meta:
        """Meta class for SetPartOf """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment EntityKind on EntityKind {\n  descriptors\n  id\n  key\n  label\n  description\n  category\n  measurable\n  binds {\n    id\n    key\n    __typename\n  }\n  bears {\n    id\n    key\n    __typename\n  }\n  smiles\n  symbol {\n    hash\n    __typename\n  }\n  identifiers {\n    source\n    accession\n    url\n    __typename\n  }\n  fluoresces\n  stains\n  behaviours {\n    id\n    type\n    target {\n      id\n      key\n      __typename\n    }\n    excitation\n    emission\n    absorbance\n    stainVector\n    offer {\n      vendor\n      catalogNumber\n      packSize\n      url\n      __typename\n    }\n    __typename\n  }\n  attributes {\n    ...Parameter\n    __typename\n  }\n  __typename\n}\n\nfragment Entity on Entity {\n  descriptors\n  id\n  name\n  reference\n  kind {\n    ...EntityKind\n    __typename\n  }\n  partOf {\n    id\n    name\n    __typename\n  }\n  sample {\n    id\n    name\n    __typename\n  }\n  subject {\n    id\n    name\n    __typename\n  }\n  attributes\n  withheldAttributes\n  createdAt\n  __typename\n}\n\nmutation SetPartOf($input: SetPartOfInput!) {\n  setPartOf(input: $input) {\n    ...Entity\n    __typename\n  }\n}'

class ArchiveProjectMutation(BaseModel):
    """No documentation found for this operation."""
    archive_project: ArchivedProject = Field(alias='archiveProject')
    'Archive a project: read-only and out of lists until unarchived. Curators, admins and (unless this mikro says otherwise) its owner'

    class Arguments(BaseModel):
        """Arguments for ArchiveProject """
        input: ArchiveProjectInput

    class Meta:
        """Meta class for ArchiveProject """
        document = 'fragment Archive on Archive {\n  id\n  reason\n  contents\n  createdAt\n  unarchivedAt\n  user {\n    sub\n    __typename\n  }\n  __typename\n}\n\nfragment Project on Project {\n  descriptors\n  id\n  name\n  description\n  __typename\n}\n\nfragment ArchivedProject on Project {\n  ...Project\n  archive {\n    ...Archive\n    __typename\n  }\n  __typename\n}\n\nmutation ArchiveProject($input: ArchiveProjectInput!) {\n  archiveProject(input: $input) {\n    ...ArchivedProject\n    __typename\n  }\n}'

class UnarchiveProjectMutation(BaseModel):
    """No documentation found for this operation."""
    unarchive_project: ArchivedProject = Field(alias='unarchiveProject')
    'Unarchive a project: writable and listed again; the archive keeps who did it'

    class Arguments(BaseModel):
        """Arguments for UnarchiveProject """
        input: UnarchiveProjectInput

    class Meta:
        """Meta class for UnarchiveProject """
        document = 'fragment Archive on Archive {\n  id\n  reason\n  contents\n  createdAt\n  unarchivedAt\n  user {\n    sub\n    __typename\n  }\n  __typename\n}\n\nfragment Project on Project {\n  descriptors\n  id\n  name\n  description\n  __typename\n}\n\nfragment ArchivedProject on Project {\n  ...Project\n  archive {\n    ...Archive\n    __typename\n  }\n  __typename\n}\n\nmutation UnarchiveProject($input: UnarchiveProjectInput!) {\n  unarchiveProject(input: $input) {\n    ...ArchivedProject\n    __typename\n  }\n}'

class BindSpecimenFrameMutation(BaseModel):
    """ The frame becomes the specimen at that event; its first is its main one."""
    bind_specimen_frame: SpecimenFrame = Field(alias='bindSpecimenFrame')
    'Bind a frame to a specimen at an event; structures and reagents have none'

    class Arguments(BaseModel):
        """Arguments for BindSpecimenFrame """
        input: BindSpecimenFrameInput

    class Meta:
        """Meta class for BindSpecimenFrame """
        document = 'fragment SpecimenFrame on SpecimenFrame {\n  id\n  frame {\n    id\n    name\n    __typename\n  }\n  event {\n    id\n    __typename\n  }\n  main\n  aligned\n  createdAt\n  __typename\n}\n\nmutation BindSpecimenFrame($input: BindSpecimenFrameInput!) {\n  bindSpecimenFrame(input: $input) {\n    ...SpecimenFrame\n    __typename\n  }\n}'

class UnbindSpecimenFrameMutation(BaseModel):
    """No documentation found for this operation."""
    unbind_specimen_frame: Entity = Field(alias='unbindSpecimenFrame')
    'Unbind a frame from its specimen'

    class Arguments(BaseModel):
        """Arguments for UnbindSpecimenFrame """
        input: UnbindSpecimenFrameInput

    class Meta:
        """Meta class for UnbindSpecimenFrame """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment EntityKind on EntityKind {\n  descriptors\n  id\n  key\n  label\n  description\n  category\n  measurable\n  binds {\n    id\n    key\n    __typename\n  }\n  bears {\n    id\n    key\n    __typename\n  }\n  smiles\n  symbol {\n    hash\n    __typename\n  }\n  identifiers {\n    source\n    accession\n    url\n    __typename\n  }\n  fluoresces\n  stains\n  behaviours {\n    id\n    type\n    target {\n      id\n      key\n      __typename\n    }\n    excitation\n    emission\n    absorbance\n    stainVector\n    offer {\n      vendor\n      catalogNumber\n      packSize\n      url\n      __typename\n    }\n    __typename\n  }\n  attributes {\n    ...Parameter\n    __typename\n  }\n  __typename\n}\n\nfragment Entity on Entity {\n  descriptors\n  id\n  name\n  reference\n  kind {\n    ...EntityKind\n    __typename\n  }\n  partOf {\n    id\n    name\n    __typename\n  }\n  sample {\n    id\n    name\n    __typename\n  }\n  subject {\n    id\n    name\n    __typename\n  }\n  attributes\n  withheldAttributes\n  createdAt\n  __typename\n}\n\nmutation UnbindSpecimenFrame($input: UnbindSpecimenFrameInput!) {\n  unbindSpecimenFrame(input: $input) {\n    ...Entity\n    __typename\n  }\n}'

class SetReferenceMutation(BaseModel):
    """ A code from the clinic's key list, set once (never a patient number)."""
    set_reference: Entity = Field(alias='setReference')
    'Give an entity its code, once (a study code, never a patient number)'

    class Arguments(BaseModel):
        """Arguments for SetReference """
        input: SetReferenceInput

    class Meta:
        """Meta class for SetReference """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment EntityKind on EntityKind {\n  descriptors\n  id\n  key\n  label\n  description\n  category\n  measurable\n  binds {\n    id\n    key\n    __typename\n  }\n  bears {\n    id\n    key\n    __typename\n  }\n  smiles\n  symbol {\n    hash\n    __typename\n  }\n  identifiers {\n    source\n    accession\n    url\n    __typename\n  }\n  fluoresces\n  stains\n  behaviours {\n    id\n    type\n    target {\n      id\n      key\n      __typename\n    }\n    excitation\n    emission\n    absorbance\n    stainVector\n    offer {\n      vendor\n      catalogNumber\n      packSize\n      url\n      __typename\n    }\n    __typename\n  }\n  attributes {\n    ...Parameter\n    __typename\n  }\n  __typename\n}\n\nfragment Entity on Entity {\n  descriptors\n  id\n  name\n  reference\n  kind {\n    ...EntityKind\n    __typename\n  }\n  partOf {\n    id\n    name\n    __typename\n  }\n  sample {\n    id\n    name\n    __typename\n  }\n  subject {\n    id\n    name\n    __typename\n  }\n  attributes\n  withheldAttributes\n  createdAt\n  __typename\n}\n\nmutation SetReference($input: SetReferenceInput!) {\n  setReference(input: $input) {\n    ...Entity\n    __typename\n  }\n}'

class FromFileLikeMutation(BaseModel):
    """No documentation found for this operation."""
    from_file_like: File = Field(alias='fromFileLike')
    'Create a file from file-like data'

    class Arguments(BaseModel):
        """Arguments for FromFileLike """
        input: FromFileLike

    class Meta:
        """Meta class for FromFileLike """
        document = 'fragment BigFileStore on BigFileStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment File on File {\n  descriptors\n  id\n  name\n  store {\n    ...BigFileStore\n    __typename\n  }\n  __typename\n}\n\nmutation FromFileLike($input: FromFileLike!) {\n  fromFileLike(input: $input) {\n    ...File\n    __typename\n  }\n}'

class CreateFixtureMutation(BaseModel):
    """ `store` is a KulisseLike: hand it a path, an open `.glb` or its bytes and the upload middleware
 puts it in a kulisse store first, whose finish reads and checks the model."""
    create_fixture: Fixture = Field(alias='createFixture')
    'Register a fixture -- a coverslip, a dish, a holder -- from an uploaded binary glTF, in a unit-carrying coordinate system of its own'

    class Arguments(BaseModel):
        """Arguments for CreateFixture """
        input: CreateFixtureInput

    class Meta:
        """Meta class for CreateFixture """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment FixtureLens on FixtureLens {\n  descriptors\n  id\n  name\n  kind\n  fixture {\n    id\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}\n\nfragment KulisseStore on KulisseStore {\n  id\n  key\n  bucket\n  path\n  sizeBytes\n  ref\n  bounds\n  nodes\n  joints\n  warnings\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment Fixture on Fixture {\n  key\n  descriptors\n  id\n  name\n  label\n  bounds\n  createdAt\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...KulisseStore\n    __typename\n  }\n  fullLens {\n    ...FixtureLens\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}\n\nmutation CreateFixture($input: CreateFixtureInput!) {\n  createFixture(input: $input) {\n    ...Fixture\n    __typename\n  }\n}'

class CreateDerivedFixtureMutation(BaseModel):
    """No documentation found for this operation."""
    create_derived_fixture: Fixture = Field(alias='createDerivedFixture')
    "Create a fixture computed from other data: named by its primary source and `key`, filed with that source, placed through its derivation edges. The only way to make a derived fixture; `createFixture` makes roots. A person's version (a mask corrected by hand) passes `judgedFrom` instead of `derivedFrom`; that needs `mikro_judge`"

    class Arguments(BaseModel):
        """Arguments for CreateDerivedFixture """
        input: CreateDerivedFixtureInput

    class Meta:
        """Meta class for CreateDerivedFixture """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment FixtureLens on FixtureLens {\n  descriptors\n  id\n  name\n  kind\n  fixture {\n    id\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}\n\nfragment KulisseStore on KulisseStore {\n  id\n  key\n  bucket\n  path\n  sizeBytes\n  ref\n  bounds\n  nodes\n  joints\n  warnings\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment Fixture on Fixture {\n  key\n  descriptors\n  id\n  name\n  label\n  bounds\n  createdAt\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...KulisseStore\n    __typename\n  }\n  fullLens {\n    ...FixtureLens\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}\n\nmutation CreateDerivedFixture($input: CreateDerivedFixtureInput!) {\n  createDerivedFixture(input: $input) {\n    ...Fixture\n    __typename\n  }\n}'

class DeleteFixtureMutation(BaseModel):
    """No documentation found for this operation."""
    delete_fixture: ID = Field(alias='deleteFixture')
    'Delete an existing fixture'

    class Arguments(BaseModel):
        """Arguments for DeleteFixture """
        input: DeleteFixtureInput

    class Meta:
        """Meta class for DeleteFixture """
        document = 'mutation DeleteFixture($input: DeleteFixtureInput!) {\n  deleteFixture(input: $input)\n}'

class CreateFolderMutation(BaseModel):
    """No documentation found for this operation."""
    create_folder: Folder = Field(alias='createFolder')
    'Create a new folder to organize data'

    class Arguments(BaseModel):
        """Arguments for CreateFolder """
        input: CreateFolderInput

    class Meta:
        """Meta class for CreateFolder """
        document = 'fragment Folder on Folder {\n  descriptors\n  id\n  name\n  description\n  parent {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nmutation CreateFolder($input: CreateFolderInput!) {\n  createFolder(input: $input) {\n    ...Folder\n    __typename\n  }\n}'

class EnsureFolderMutation(BaseModel):
    """No documentation found for this operation."""
    ensure_folder: Folder = Field(alias='ensureFolder')
    'Create a new folder to organize data'

    class Arguments(BaseModel):
        """Arguments for EnsureFolder """
        input: CreateFolderInput

    class Meta:
        """Meta class for EnsureFolder """
        document = 'fragment Folder on Folder {\n  descriptors\n  id\n  name\n  description\n  parent {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nmutation EnsureFolder($input: CreateFolderInput!) {\n  ensureFolder(input: $input) {\n    ...Folder\n    __typename\n  }\n}'

class UpdateFolderMutation(BaseModel):
    """No documentation found for this operation."""
    update_folder: Folder = Field(alias='updateFolder')
    'Update folder metadata'

    class Arguments(BaseModel):
        """Arguments for UpdateFolder """
        input: ChangeFolderInput

    class Meta:
        """Meta class for UpdateFolder """
        document = 'fragment Folder on Folder {\n  descriptors\n  id\n  name\n  description\n  parent {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateFolder($input: ChangeFolderInput!) {\n  updateFolder(input: $input) {\n    ...Folder\n    __typename\n  }\n}'

class RevertFolderMutation(BaseModel):
    """No documentation found for this operation."""
    revert_folder: Folder = Field(alias='revertFolder')
    'Revert folder to a previous version'

    class Arguments(BaseModel):
        """Arguments for RevertFolder """
        input: RevertInput

    class Meta:
        """Meta class for RevertFolder """
        document = 'fragment Folder on Folder {\n  descriptors\n  id\n  name\n  description\n  parent {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nmutation RevertFolder($input: RevertInput!) {\n  revertFolder(input: $input) {\n    ...Folder\n    __typename\n  }\n}'

class CreateGridMutation(BaseModel):
    """No documentation found for this operation."""
    create_grid: Grid = Field(alias='createGrid')
    "Create a grid over an existing space whose one or two enumerating axes (INDEX, CHANNEL, CATEGORY) are its rows and columns: members in order, a value as each cell's colour"

    class Arguments(BaseModel):
        """Arguments for CreateGrid """
        input: CreateGridInput

    class Meta:
        """Meta class for CreateGrid """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment GridLayer on GridLayer {\n  id\n  kind\n  name\n  grid {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  colormap\n  min\n  max\n  placement\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    __typename\n  }\n  ... on HeatmapGridLayer {\n    heatmapLens: lens {\n      id\n      name\n    }\n  }\n  ... on CellsGridLayer {\n    cellsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    cellsTable: tableDataset {\n      id\n      name\n    }\n    valueColumn\n    valueUnit\n  }\n  __typename\n}\n\nfragment Grid on Grid {\n  descriptors\n  id\n  name\n  description\n  rowAxis {\n    ...Axis\n    __typename\n  }\n  columnAxis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  gridLayers: layers {\n    ...GridLayer\n    __typename\n  }\n  __typename\n}\n\nmutation CreateGrid($input: CreateGridInput!) {\n  createGrid(input: $input) {\n    ...Grid\n    __typename\n  }\n}'

class CreateGridFromCoordinateSystemMutation(BaseModel):
    """No documentation found for this operation."""
    create_grid_from_coordinate_system: Grid = Field(alias='createGridFromCoordinateSystem')
    'Bootstrap a grid over an existing space, drawing each sparse matrix and array covering its axes as a heatmap and each table as cells. Authors no edges'

    class Arguments(BaseModel):
        """Arguments for CreateGridFromCoordinateSystem """
        input: CreateGridFromCoordinateSystemInput

    class Meta:
        """Meta class for CreateGridFromCoordinateSystem """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment GridLayer on GridLayer {\n  id\n  kind\n  name\n  grid {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  colormap\n  min\n  max\n  placement\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    __typename\n  }\n  ... on HeatmapGridLayer {\n    heatmapLens: lens {\n      id\n      name\n    }\n  }\n  ... on CellsGridLayer {\n    cellsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    cellsTable: tableDataset {\n      id\n      name\n    }\n    valueColumn\n    valueUnit\n  }\n  __typename\n}\n\nfragment Grid on Grid {\n  descriptors\n  id\n  name\n  description\n  rowAxis {\n    ...Axis\n    __typename\n  }\n  columnAxis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  gridLayers: layers {\n    ...GridLayer\n    __typename\n  }\n  __typename\n}\n\nmutation CreateGridFromCoordinateSystem($input: CreateGridFromCoordinateSystemInput!) {\n  createGridFromCoordinateSystem(input: $input) {\n    ...Grid\n    __typename\n  }\n}'

class UpdateGridMutation(BaseModel):
    """No documentation found for this operation."""
    update_grid: Grid = Field(alias='updateGrid')
    'Rename or re-describe a grid. Its world is fixed'

    class Arguments(BaseModel):
        """Arguments for UpdateGrid """
        input: UpdateGridInput

    class Meta:
        """Meta class for UpdateGrid """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment GridLayer on GridLayer {\n  id\n  kind\n  name\n  grid {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  colormap\n  min\n  max\n  placement\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    __typename\n  }\n  ... on HeatmapGridLayer {\n    heatmapLens: lens {\n      id\n      name\n    }\n  }\n  ... on CellsGridLayer {\n    cellsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    cellsTable: tableDataset {\n      id\n      name\n    }\n    valueColumn\n    valueUnit\n  }\n  __typename\n}\n\nfragment Grid on Grid {\n  descriptors\n  id\n  name\n  description\n  rowAxis {\n    ...Axis\n    __typename\n  }\n  columnAxis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  gridLayers: layers {\n    ...GridLayer\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateGrid($input: UpdateGridInput!) {\n  updateGrid(input: $input) {\n    ...Grid\n    __typename\n  }\n}'

class DeleteGridMutation(BaseModel):
    """No documentation found for this operation."""
    delete_grid: ID = Field(alias='deleteGrid')
    "Delete a grid and its layers. The data they drew and the grid's world are untouched"

    class Arguments(BaseModel):
        """Arguments for DeleteGrid """
        input: DeleteGridInput

    class Meta:
        """Meta class for DeleteGrid """
        document = 'mutation DeleteGrid($input: DeleteGridInput!) {\n  deleteGrid(input: $input)\n}'

class CreateHeatmapGridLayerMutation(BaseModel):
    """ An array or a sparse matrix, one cell per position: genes against cells."""
    create_heatmap_grid_layer: GridLayerHeatmapGridLayer = Field(alias='createHeatmapGridLayer')
    "Draw an array or a sparse matrix in a grid: one cell per position along the grid's axes, coloured by the value there -- genes against cells"

    class Arguments(BaseModel):
        """Arguments for CreateHeatmapGridLayer """
        input: CreateHeatmapGridLayerInput

    class Meta:
        """Meta class for CreateHeatmapGridLayer """
        document = 'fragment GridLayer on GridLayer {\n  id\n  kind\n  name\n  grid {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  colormap\n  min\n  max\n  placement\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    __typename\n  }\n  ... on HeatmapGridLayer {\n    heatmapLens: lens {\n      id\n      name\n    }\n  }\n  ... on CellsGridLayer {\n    cellsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    cellsTable: tableDataset {\n      id\n      name\n    }\n    valueColumn\n    valueUnit\n  }\n  __typename\n}\n\nmutation CreateHeatmapGridLayer($input: CreateHeatmapGridLayerInput!) {\n  createHeatmapGridLayer(input: $input) {\n    ...GridLayer\n    __typename\n  }\n}'

class CreateCellsGridLayerMutation(BaseModel):
    """ A table's rows, one cell each, coloured by a numeric column."""
    create_cells_grid_layer: GridLayerCellsGridLayer = Field(alias='createCellsGridLayer')
    "Draw a table's rows in a grid: one cell per row at its position along the grid's axes, coloured by a numeric column -- a long-form table's mean per cell and channel"

    class Arguments(BaseModel):
        """Arguments for CreateCellsGridLayer """
        input: CreateCellsGridLayerInput

    class Meta:
        """Meta class for CreateCellsGridLayer """
        document = 'fragment GridLayer on GridLayer {\n  id\n  kind\n  name\n  grid {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  colormap\n  min\n  max\n  placement\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    __typename\n  }\n  ... on HeatmapGridLayer {\n    heatmapLens: lens {\n      id\n      name\n    }\n  }\n  ... on CellsGridLayer {\n    cellsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    cellsTable: tableDataset {\n      id\n      name\n    }\n    valueColumn\n    valueUnit\n  }\n  __typename\n}\n\nmutation CreateCellsGridLayer($input: CreateCellsGridLayerInput!) {\n  createCellsGridLayer(input: $input) {\n    ...GridLayer\n    __typename\n  }\n}'

class UpdateGridLayerMutationUpdateGridLayerBase(BaseModel):
    """A layer drawn in a grid: a lens placed in the grid's world, covering its rows and columns, each cell coloured by a value. It carries view state only; where its data sits (`asAffine`, `placement`) is derived from the graph on read. The concrete kind says what it reads: HeatmapGridLayer an array or a sparse matrix, CellsGridLayer a table's rows"""
    model_config = ConfigDict(frozen=True)

class UpdateGridLayerMutationUpdateGridLayerBaseCellsGridLayer(GridLayerCellsGridLayer, UpdateGridLayerMutationUpdateGridLayerBase, BaseModel):
    """A layer that draws a table's rows as cells: each row at its position along the grid's axes (the table's frame), coloured by the value of `valueColumn`. Example: a long-form `(cell, c, mean)` table, cells against channels coloured by `mean`; a plate's `(row, column)` wells coloured by a readout"""
    typename: Literal['CellsGridLayer'] = Field(alias='__typename', default='CellsGridLayer', exclude=True)

class UpdateGridLayerMutationUpdateGridLayerBaseHeatmapGridLayer(GridLayerHeatmapGridLayer, UpdateGridLayerMutationUpdateGridLayerBase, BaseModel):
    """A layer that draws an array or a sparse matrix as a heatmap: its lens leaves free exactly the grid's axes, and each position is a cell coloured by the value there. Example: a sparse matrix of genes against cells, read through its whole lens"""
    typename: Literal['HeatmapGridLayer'] = Field(alias='__typename', default='HeatmapGridLayer', exclude=True)

class UpdateGridLayerMutationUpdateGridLayerBaseCatchAll(GridLayerCatch, UpdateGridLayerMutationUpdateGridLayerBase, BaseModel):
    """Catch all class for UpdateGridLayerMutationUpdateGridLayerBase"""
    typename: str = Field(alias='__typename', exclude=True)

class UpdateGridLayerMutation(BaseModel):
    """No documentation found for this operation."""
    update_grid_layer: Annotated[UpdateGridLayerMutationUpdateGridLayerBaseCellsGridLayer | UpdateGridLayerMutationUpdateGridLayerBaseHeatmapGridLayer, Field(discriminator='typename')] | UpdateGridLayerMutationUpdateGridLayerBaseCatchAll = Field(alias='updateGridLayer')
    'Restyle a grid layer. View state only'

    class Arguments(BaseModel):
        """Arguments for UpdateGridLayer """
        input: UpdateGridLayerInput

    class Meta:
        """Meta class for UpdateGridLayer """
        document = 'fragment GridLayer on GridLayer {\n  id\n  kind\n  name\n  grid {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  colormap\n  min\n  max\n  placement\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    __typename\n  }\n  ... on HeatmapGridLayer {\n    heatmapLens: lens {\n      id\n      name\n    }\n  }\n  ... on CellsGridLayer {\n    cellsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    cellsTable: tableDataset {\n      id\n      name\n    }\n    valueColumn\n    valueUnit\n  }\n  __typename\n}\n\nmutation UpdateGridLayer($input: UpdateGridLayerInput!) {\n  updateGridLayer(input: $input) {\n    ...GridLayer\n    __typename\n  }\n}'

class DeleteGridLayerMutation(BaseModel):
    """No documentation found for this operation."""
    delete_grid_layer: ID = Field(alias='deleteGridLayer')
    'Delete a grid layer. Deletes nothing it drew'

    class Arguments(BaseModel):
        """Arguments for DeleteGridLayer """
        input: DeleteGridLayerInput

    class Meta:
        """Meta class for DeleteGridLayer """
        document = 'mutation DeleteGridLayer($input: DeleteGridLayerInput!) {\n  deleteGridLayer(input: $input)\n}'

class EnsureInstrumentMutation(BaseModel):
    """ Idempotent: the same optics come back as the same instrument, with the same ref."""
    ensure_instrument: Instrument = Field(alias='ensureInstrument')
    "Store an instrument -- a microscope's optics, alternatives included -- by its content: the existing one when the same optics were stored before. Name it from an optikit state by its `ref`"

    class Arguments(BaseModel):
        """Arguments for EnsureInstrument """
        input: InstrumentInput

    class Meta:
        """Meta class for EnsureInstrument """
        document = 'fragment EmHardware on EmHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on EmSource {\n      emitter\n      material\n      energySpread\n    }\n    ... on EmLens {\n      role\n      sphericalAberration\n      chromaticAberration\n      focalLength\n    }\n    ... on EmAperture {\n      role\n      diameter\n    }\n    ... on EmCorrector {\n      role\n      corrects\n    }\n    ... on EmMonochromator {\n      energySpread\n    }\n    ... on EmEnergyFilter {\n      inColumn\n    }\n    ... on EmDetector {\n      detectorType\n      pixelSize\n    }\n    ... on EmStage {\n      maxTilt\n      cryo\n    }\n    ... on EmIonColumn {\n      species\n    }\n    ... on EmCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}\n\nfragment MrHardware on MrHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on MrMagnet {\n      fieldStrength\n      bore\n    }\n    ... on MrGradient {\n      maxAmplitude\n      maxSlewRate\n    }\n    ... on MrCoil {\n      coilType\n      transmits\n      receives\n      channels\n      nuclei\n    }\n    ... on MrCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}\n\nfragment Instrument on Instrument {\n  id\n  ref\n  name\n  modality\n  createdAt\n  mrHardware {\n    ...MrHardware\n    __typename\n  }\n  emHardware {\n    ...EmHardware\n    __typename\n  }\n  graph {\n    elements {\n      id\n      label\n      kind\n      manufacturer\n      model\n      serialNumber\n      partKey\n      asset\n      __typename\n    }\n    edges {\n      id\n      sourceElementId\n      sourcePortId\n      targetElementId\n      targetPortId\n      __typename\n    }\n    groups {\n      name\n      elements\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nmutation EnsureInstrument($input: InstrumentInput!) {\n  ensureInstrument(input: $input) {\n    ...Instrument\n    __typename\n  }\n}'

class EnsureMrInstrumentMutation(BaseModel):
    """No documentation found for this operation."""
    ensure_mr_instrument: Instrument = Field(alias='ensureMrInstrument')
    "Store an MR scanner in typed parts -- magnet, gradients, coils, or CUSTOM -- by its content: the existing one when the same hardware was stored before. Name it from an mr state by its `ref`, and its parts from the pulse train's steps"

    class Arguments(BaseModel):
        """Arguments for EnsureMrInstrument """
        input: MrHardwareInput

    class Meta:
        """Meta class for EnsureMrInstrument """
        document = 'fragment EmHardware on EmHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on EmSource {\n      emitter\n      material\n      energySpread\n    }\n    ... on EmLens {\n      role\n      sphericalAberration\n      chromaticAberration\n      focalLength\n    }\n    ... on EmAperture {\n      role\n      diameter\n    }\n    ... on EmCorrector {\n      role\n      corrects\n    }\n    ... on EmMonochromator {\n      energySpread\n    }\n    ... on EmEnergyFilter {\n      inColumn\n    }\n    ... on EmDetector {\n      detectorType\n      pixelSize\n    }\n    ... on EmStage {\n      maxTilt\n      cryo\n    }\n    ... on EmIonColumn {\n      species\n    }\n    ... on EmCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}\n\nfragment MrHardware on MrHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on MrMagnet {\n      fieldStrength\n      bore\n    }\n    ... on MrGradient {\n      maxAmplitude\n      maxSlewRate\n    }\n    ... on MrCoil {\n      coilType\n      transmits\n      receives\n      channels\n      nuclei\n    }\n    ... on MrCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}\n\nfragment Instrument on Instrument {\n  id\n  ref\n  name\n  modality\n  createdAt\n  mrHardware {\n    ...MrHardware\n    __typename\n  }\n  emHardware {\n    ...EmHardware\n    __typename\n  }\n  graph {\n    elements {\n      id\n      label\n      kind\n      manufacturer\n      model\n      serialNumber\n      partKey\n      asset\n      __typename\n    }\n    edges {\n      id\n      sourceElementId\n      sourcePortId\n      targetElementId\n      targetPortId\n      __typename\n    }\n    groups {\n      name\n      elements\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nmutation EnsureMrInstrument($input: MrHardwareInput!) {\n  ensureMrInstrument(input: $input) {\n    ...Instrument\n    __typename\n  }\n}'

class EnsureEmInstrumentMutation(BaseModel):
    """No documentation found for this operation."""
    ensure_em_instrument: Instrument = Field(alias='ensureEmInstrument')
    'Store an electron microscope in typed parts -- source, lenses, apertures, energy filter, detectors, stage, or CUSTOM -- by its content: the existing one when the same hardware was stored before. Name it from an em state by its `ref`'

    class Arguments(BaseModel):
        """Arguments for EnsureEmInstrument """
        input: EmHardwareInput

    class Meta:
        """Meta class for EnsureEmInstrument """
        document = 'fragment EmHardware on EmHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on EmSource {\n      emitter\n      material\n      energySpread\n    }\n    ... on EmLens {\n      role\n      sphericalAberration\n      chromaticAberration\n      focalLength\n    }\n    ... on EmAperture {\n      role\n      diameter\n    }\n    ... on EmCorrector {\n      role\n      corrects\n    }\n    ... on EmMonochromator {\n      energySpread\n    }\n    ... on EmEnergyFilter {\n      inColumn\n    }\n    ... on EmDetector {\n      detectorType\n      pixelSize\n    }\n    ... on EmStage {\n      maxTilt\n      cryo\n    }\n    ... on EmIonColumn {\n      species\n    }\n    ... on EmCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}\n\nfragment MrHardware on MrHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on MrMagnet {\n      fieldStrength\n      bore\n    }\n    ... on MrGradient {\n      maxAmplitude\n      maxSlewRate\n    }\n    ... on MrCoil {\n      coilType\n      transmits\n      receives\n      channels\n      nuclei\n    }\n    ... on MrCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}\n\nfragment Instrument on Instrument {\n  id\n  ref\n  name\n  modality\n  createdAt\n  mrHardware {\n    ...MrHardware\n    __typename\n  }\n  emHardware {\n    ...EmHardware\n    __typename\n  }\n  graph {\n    elements {\n      id\n      label\n      kind\n      manufacturer\n      model\n      serialNumber\n      partKey\n      asset\n      __typename\n    }\n    edges {\n      id\n      sourceElementId\n      sourcePortId\n      targetElementId\n      targetPortId\n      __typename\n    }\n    groups {\n      name\n      elements\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nmutation EnsureEmInstrument($input: EmHardwareInput!) {\n  ensureEmInstrument(input: $input) {\n    ...Instrument\n    __typename\n  }\n}'

class UpdateInstrumentMutation(BaseModel):
    """ A label only: the ref and optics stay."""
    update_instrument: Instrument = Field(alias='updateInstrument')
    "Name an instrument, e.g. 'LSM 980, room 2.14'. The name is a label: its ref and optics stay"

    class Arguments(BaseModel):
        """Arguments for UpdateInstrument """
        input: UpdateInstrumentInput

    class Meta:
        """Meta class for UpdateInstrument """
        document = 'fragment EmHardware on EmHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on EmSource {\n      emitter\n      material\n      energySpread\n    }\n    ... on EmLens {\n      role\n      sphericalAberration\n      chromaticAberration\n      focalLength\n    }\n    ... on EmAperture {\n      role\n      diameter\n    }\n    ... on EmCorrector {\n      role\n      corrects\n    }\n    ... on EmMonochromator {\n      energySpread\n    }\n    ... on EmEnergyFilter {\n      inColumn\n    }\n    ... on EmDetector {\n      detectorType\n      pixelSize\n    }\n    ... on EmStage {\n      maxTilt\n      cryo\n    }\n    ... on EmIonColumn {\n      species\n    }\n    ... on EmCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}\n\nfragment MrHardware on MrHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on MrMagnet {\n      fieldStrength\n      bore\n    }\n    ... on MrGradient {\n      maxAmplitude\n      maxSlewRate\n    }\n    ... on MrCoil {\n      coilType\n      transmits\n      receives\n      channels\n      nuclei\n    }\n    ... on MrCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}\n\nfragment Instrument on Instrument {\n  id\n  ref\n  name\n  modality\n  createdAt\n  mrHardware {\n    ...MrHardware\n    __typename\n  }\n  emHardware {\n    ...EmHardware\n    __typename\n  }\n  graph {\n    elements {\n      id\n      label\n      kind\n      manufacturer\n      model\n      serialNumber\n      partKey\n      asset\n      __typename\n    }\n    edges {\n      id\n      sourceElementId\n      sourcePortId\n      targetElementId\n      targetPortId\n      __typename\n    }\n    groups {\n      name\n      elements\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateInstrument($input: UpdateInstrumentInput!) {\n  updateInstrument(input: $input) {\n    ...Instrument\n    __typename\n  }\n}'

class MergePartsMutation(BaseModel):
    """No documentation found for this operation."""
    merge_parts: Part = Field(alias='mergeParts')
    'Merge parts found to be one piece of hardware: they become aliases of one, and every lookup follows. Keys, instruments and refs stay'

    class Arguments(BaseModel):
        """Arguments for MergeParts """
        into: ID
        parts: list[ID]

    class Meta:
        """Meta class for MergeParts """
        document = 'fragment Part on Part {\n  id\n  key\n  kind\n  label\n  manufacturer\n  model\n  serialNumber\n  createdAt\n  standsFor {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nmutation MergeParts($into: ID!, $parts: [ID!]!) {\n  mergeParts(input: { into: $into, parts: $parts }) {\n    ...Part\n    __typename\n  }\n}'

class UnmergePartMutation(BaseModel):
    """No documentation found for this operation."""
    unmerge_part: Part = Field(alias='unmergePart')
    'Take a part out of the one it was merged into: it stands for itself again'

    class Arguments(BaseModel):
        """Arguments for UnmergePart """
        id: ID

    class Meta:
        """Meta class for UnmergePart """
        document = 'fragment Part on Part {\n  id\n  key\n  kind\n  label\n  manufacturer\n  model\n  serialNumber\n  createdAt\n  standsFor {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nmutation UnmergePart($id: ID!) {\n  unmergePart(input: { id: $id }) {\n    ...Part\n    __typename\n  }\n}'

class CreateLayerMutation(BaseModel):
    """No documentation found for this operation."""
    create_layer: LayerImageLayer = Field(alias='createLayer')
    'Create a general image layer: array (lens) data rendered through a composable render graph. The kind for a layer that actually composites -- several channels together, an authored transfer curve, a tint, per-channel opacity. For a recipe of fixed shape, createIntensityLayer, createRgbLayer, createVolumeLayer and createPhasorLayer make a layer of that kind, whose settings are fields rather than a tree'

    class Arguments(BaseModel):
        """Arguments for CreateLayer """
        input: CreateLayerInput

    class Meta:
        """Meta class for CreateLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation CreateLayer($input: CreateLayerInput!) {\n  createLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class CreateIntensityLayerMutation(BaseModel):
    """ One channel through one colormap -- or one solid RGBA tint, for a colour that is a
 measured fact (an emission wavelength, the acquisition software's own choice) and matches
 no named map. The fluorescence workhorse."""
    create_intensity_layer: LayerIntensityLayer = Field(alias='createIntensityLayer')
    'Create an intensity layer: one channel of a lens through one colormap -- or one solid RGBA tint, for a colour that is a measured fact rather than a choice -- with contrast limits and gamma. The fluorescence workhorse, and its own kind -- its settings are fields, not a render graph, because there is nothing here to composite'

    class Arguments(BaseModel):
        """Arguments for CreateIntensityLayer """
        input: CreateIntensityLayerInput

    class Meta:
        """Meta class for CreateIntensityLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation CreateIntensityLayer($input: CreateIntensityLayerInput!) {\n  createIntensityLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class CreateVolumeLayerMutation(BaseModel):
    """ The same layer drawn through z rather than flat. A projection collapses an axis, it does
 not composite anything, so this returns an IntensityLayer with `projectionMode` set
 rather than a kind of its own."""
    create_volume_layer: LayerIntensityLayer = Field(alias='createVolumeLayer')
    'Create a single-channel layer rendered as a 3D volume projection (MIP / attenuated-MIP / volume / isosurface). Returns an IntensityLayer with `projectionMode` set, not a kind of its own: a projection collapses z, it does not composite anything, so it is a setting on one channel. Update it with updateIntensityLayer'

    class Arguments(BaseModel):
        """Arguments for CreateVolumeLayer """
        input: CreateVolumeLayerInput

    class Meta:
        """Meta class for CreateVolumeLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation CreateVolumeLayer($input: CreateVolumeLayerInput!) {\n  createVolumeLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class CreateRgbLayerMutation(BaseModel):
    """ Three channels as the red, green and blue of one picture. Never inferred and always
 stated: a flat three-channel image is a three-marker fluorescence acquisition far more
 often than a photograph, and the two are indistinguishable as graphs. Note the server
 forces NORMAL blending here -- a photograph sits *over* what is beneath it -- and takes
 no `blending` argument at all."""
    create_rgb_layer: LayerRgbLayer = Field(alias='createRgbLayer')
    'Create an RGB layer: three channels of a lens as the red, green and blue components of one picture -- a photograph, a brightfield slide -- sharing one pair of contrast limits. Its own kind rather than a three-channel render graph, because as a graph it is indistinguishable from three fluorescence markers somebody tinted red, green and blue, which is the commoner reading. Never inferred from that shape: a bootstrapped scene reaches this kind only on evidence ingest recorded -- channels labelled red, green and blue, or arrays read out of a PNG -- so state it here for a photograph that arrived with neither'

    class Arguments(BaseModel):
        """Arguments for CreateRgbLayer """
        input: CreateRgbLayerInput

    class Meta:
        """Meta class for CreateRgbLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation CreateRgbLayer($input: CreateRgbLayerInput!) {\n  createRgbLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class CreateLabelLayerMutation(BaseModel):
    """No documentation found for this operation."""
    create_label_layer: LayerLabelLayer = Field(alias='createLabelLayer')
    "Create a label layer that renders an instance / segmentation map -- an array whose values are discrete object ids. Its own layer kind, not an image layer: ids take a hashed colour, a transparent background value and an optional `colorBy` over the table they key into, and none of an image's contrast limits, gamma or colormaps"

    class Arguments(BaseModel):
        """Arguments for CreateLabelLayer """
        input: CreateLabelLayerInput

    class Meta:
        """Meta class for CreateLabelLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation CreateLabelLayer($input: CreateLabelLayerInput!) {\n  createLabelLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class DeleteLayerMutation(BaseModel):
    """ Removes the layer from its scene; the data it drew stays. Answers the removed layer's id."""
    delete_layer: ID = Field(alias='deleteLayer')
    'Delete an existing layer'

    class Arguments(BaseModel):
        """Arguments for DeleteLayer """
        input: DeleteLayerInput

    class Meta:
        """Meta class for DeleteLayer """
        document = 'mutation DeleteLayer($input: DeleteLayerInput!) {\n  deleteLayer(input: $input)\n}'

class CreateMeshLayerMutation(BaseModel):
    """No documentation found for this operation."""
    create_mesh_layer: LayerMeshLayer = Field(alias='createMeshLayer')
    'Create a layer that renders a 3D mesh (surface reconstruction / isosurface) in a scene'

    class Arguments(BaseModel):
        """Arguments for CreateMeshLayer """
        input: CreateMeshLayerInput

    class Meta:
        """Meta class for CreateMeshLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation CreateMeshLayer($input: CreateMeshLayerInput!) {\n  createMeshLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class UpdateMeshLayerMutation(BaseModel):
    """No documentation found for this operation."""
    update_mesh_layer: LayerMeshLayer = Field(alias='updateMeshLayer')
    'Retune how a mesh layer is drawn: its material, wireframe, compositing, and which table column colours its objects. A patch -- an omitted field keeps its value'

    class Arguments(BaseModel):
        """Arguments for UpdateMeshLayer """
        input: UpdateMeshLayerInput

    class Meta:
        """Meta class for UpdateMeshLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation UpdateMeshLayer($input: UpdateMeshLayerInput!) {\n  updateMeshLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class CreateFixtureLayerMutation(BaseModel):
    """ A fixture's own materials are drawn unless `materialColor` overrides all of them; an update
 that sends `materialColor: null` returns to them, one that omits it keeps the override."""
    create_fixture_layer: LayerFixtureLayer = Field(alias='createFixtureLayer')
    'Create a layer that renders a fixture in a scene'

    class Arguments(BaseModel):
        """Arguments for CreateFixtureLayer """
        input: CreateFixtureLayerInput

    class Meta:
        """Meta class for CreateFixtureLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation CreateFixtureLayer($input: CreateFixtureLayerInput!) {\n  createFixtureLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class UpdateFixtureLayerMutation(BaseModel):
    """No documentation found for this operation."""
    update_fixture_layer: LayerFixtureLayer = Field(alias='updateFixtureLayer')
    'Retune how a fixture layer is drawn: its material override, wireframe and compositing. A patch -- an omitted field keeps its value'

    class Arguments(BaseModel):
        """Arguments for UpdateFixtureLayer """
        input: UpdateFixtureLayerInput

    class Meta:
        """Meta class for UpdateFixtureLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation UpdateFixtureLayer($input: UpdateFixtureLayerInput!) {\n  updateFixtureLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class CreateNetworkLayerMutation(BaseModel):
    """ A node/edge network -- a traced arbor, a vessel tree, a connectome -- rather than a surface.
 Its own mutation and not a mesh layer with a flag, for the reason the two collections are two
 stores: konnektion holds a segment list and fabriks a triangle list, and nothing about either
 blob distinguishes them once they are the same field."""
    create_network_layer: LayerNetworkLayer = Field(alias='createNetworkLayer')
    'Create a layer that renders a node/edge network -- a traced arbor, a vessel tree, a connectome -- in a scene'

    class Arguments(BaseModel):
        """Arguments for CreateNetworkLayer """
        input: CreateNetworkLayerInput

    class Meta:
        """Meta class for CreateNetworkLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation CreateNetworkLayer($input: CreateNetworkLayerInput!) {\n  createNetworkLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class UpdateNetworkLayerMutation(BaseModel):
    """No documentation found for this operation."""
    update_network_layer: LayerNetworkLayer = Field(alias='updateNetworkLayer')
    'Retune how a network layer is drawn: its colour, its widths, whether direction and nodes are drawn, and the compositing it takes part in. A patch -- an omitted field keeps its value'

    class Arguments(BaseModel):
        """Arguments for UpdateNetworkLayer """
        input: UpdateNetworkLayerInput

    class Meta:
        """Meta class for UpdateNetworkLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation UpdateNetworkLayer($input: UpdateNetworkLayerInput!) {\n  updateNetworkLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class UpdateLabelLayerMutation(BaseModel):
    """ Retune a label layer after creation -- above all, switch or republish its colour picker.
 The server has had this mutation since the picker landed; no document ever asked for it,
 which is why a label layer's colouring was write-once-at-create from Python."""
    update_label_layer: LayerLabelLayer = Field(alias='updateLabelLayer')
    "Update a label layer's render settings -- the selection, contour, hashing seed or `colorBy`. A patch: what is not sent keeps its current value"

    class Arguments(BaseModel):
        """Arguments for UpdateLabelLayer """
        input: UpdateLabelLayerInput

    class Meta:
        """Meta class for UpdateLabelLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation UpdateLabelLayer($input: UpdateLabelLayerInput!) {\n  updateLabelLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class CreatePointLayerMutation(BaseModel):
    """ A point cloud drawn from a table dataset's coordinate columns. Its objects ARE
 rows of that table, so a colouring by one of its own columns needs no FIELD
 edge — which is the one way this layer differs from the other two kinds."""
    create_point_layer: LayerPointLayer = Field(alias='createPointLayer')
    'Create a layer that renders a point cloud (e.g. SMLM localisations, centroids) from columns of a table'

    class Arguments(BaseModel):
        """Arguments for CreatePointLayer """
        input: CreatePointLayerInput

    class Meta:
        """Meta class for CreatePointLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation CreatePointLayer($input: CreatePointLayerInput!) {\n  createPointLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class UpdatePointLayerMutation(BaseModel):
    """ Retune it afterwards — above all, switch or republish its colour picker. The
 pickers are replaced wholesale: `[]` clears, an omitted field leaves alone."""
    update_point_layer: LayerPointLayer = Field(alias='updatePointLayer')
    'Retune a point layer after creation -- above all, switch or republish its colour picker.'

    class Arguments(BaseModel):
        """Arguments for UpdatePointLayer """
        input: UpdatePointLayerInput

    class Meta:
        """Meta class for UpdatePointLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation UpdatePointLayer($input: UpdatePointLayerInput!) {\n  updatePointLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class CreateTrackLayerMutation(BaseModel):
    """ Trajectories from a table dataset, one polyline per value of its TRACK_ID column.
 The trajectory itself is the table's declaration — coordinate, track and time
 columns are derived, never stored per layer — so the input only styles it."""
    create_track_layer: LayerTrackLayer = Field(alias='createTrackLayer')
    'Create a layer that renders trajectories from columns of a table, grouped by a track id'

    class Arguments(BaseModel):
        """Arguments for CreateTrackLayer """
        input: CreateTrackLayerInput

    class Meta:
        """Meta class for CreateTrackLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation CreateTrackLayer($input: CreateTrackLayerInput!) {\n  createTrackLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class UpdateTrackLayerMutation(BaseModel):
    """No documentation found for this operation."""
    update_track_layer: LayerTrackLayer = Field(alias='updateTrackLayer')
    'Retune a track layer after creation -- its line width, its colouring column and the compositing it takes part in.'

    class Arguments(BaseModel):
        """Arguments for UpdateTrackLayer """
        input: UpdateTrackLayerInput

    class Meta:
        """Meta class for UpdateTrackLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation UpdateTrackLayer($input: UpdateTrackLayerInput!) {\n  updateTrackLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class CreateAnnotationLayerMutation(BaseModel):
    """ An annotation collection in another scene, optionally coloured by a table it keys."""
    create_annotation_layer: LayerAnnotationLayer = Field(alias='createAnnotationLayer')
    "Create a layer that renders an annotation collection's drawn shapes in a scene. The explicit path for a second scene: the collection's system must already be registered into that scene's world"

    class Arguments(BaseModel):
        """Arguments for CreateAnnotationLayer """
        input: CreateAnnotationLayerInput

    class Meta:
        """Meta class for CreateAnnotationLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation CreateAnnotationLayer($input: CreateAnnotationLayerInput!) {\n  createAnnotationLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class UpdateAnnotationLayerMutation(BaseModel):
    """ Switch or republish its colour picker; `[]` clears, an omitted field leaves alone."""
    update_annotation_layer: LayerAnnotationLayer = Field(alias='updateAnnotationLayer')
    'Retune how an annotation layer is drawn: its colour picker over the tables the collection keys, and its compositing. A patch -- an omitted field keeps its value'

    class Arguments(BaseModel):
        """Arguments for UpdateAnnotationLayer """
        input: UpdateAnnotationLayerInput

    class Meta:
        """Meta class for UpdateAnnotationLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation UpdateAnnotationLayer($input: UpdateAnnotationLayerInput!) {\n  updateAnnotationLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class CreateLensMutation(BaseModel):
    """ Every create here is get-or-create: a lens is one row per container and normalized
 selection, so asking for the same selection twice answers with the same id."""
    create_lens: ArrayLens = Field(alias='createLens')
    "The array lens making a selection over a dataset by slices: the one that exists for that selection, or a new one with its coordinate system and its edge back into the dataset's grid"

    class Arguments(BaseModel):
        """Arguments for CreateLens """
        input: CreateLensInput

    class Meta:
        """Meta class for CreateLens """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Slice on Slice {\n  axis\n  start\n  stop\n  step\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayLens on ArrayLens {\n  descriptors\n  id\n  name\n  label\n  kind\n  dataset {\n    id\n    axisNames\n    dataArrays {\n      id\n      level\n      store {\n        ...ZarrStore\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  shape\n  axisNames\n  voxelSize {\n    axis\n    size\n    unit\n    type\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  slices {\n    ...Slice\n    __typename\n  }\n  __typename\n}\n\nmutation CreateLens($input: CreateLensInput!) {\n  createLens(input: $input) {\n    ...ArrayLens\n    __typename\n  }\n}'

class CreateTableLensMutation(BaseModel):
    """No documentation found for this operation."""
    create_table_lens: TableLens = Field(alias='createTableLens')
    "The lens keeping these windows of a table dataset's columns -- a coordinate (a region of space) or a numeric measurement (a gate, `area >= 50`): the one that exists, or a new one. It lives in the table's own space"

    class Arguments(BaseModel):
        """Arguments for CreateTableLens """
        input: CreateTableLensInput

    class Meta:
        """Meta class for CreateTableLens """
        document = 'fragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment TableLens on TableLens {\n  descriptors\n  id\n  name\n  kind\n  tableDataset {\n    id\n    name\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}\n\nmutation CreateTableLens($input: CreateTableLensInput!) {\n  createTableLens(input: $input) {\n    ...TableLens\n    __typename\n  }\n}'

class CreateSparseLensMutation(BaseModel):
    """No documentation found for this operation."""
    create_sparse_lens: SparseLens = Field(alias='createSparseLens')
    "The lens keeping these windows of a sparse dataset's axes: the one that exists, or a new one. A subset of positions, never a re-indexing"

    class Arguments(BaseModel):
        """Arguments for CreateSparseLens """
        input: CreateSparseLensInput

    class Meta:
        """Meta class for CreateSparseLens """
        document = 'fragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment SparseLens on SparseLens {\n  descriptors\n  id\n  name\n  kind\n  sparseDataset {\n    id\n    name\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  spec\n  __typename\n}\n\nmutation CreateSparseLens($input: CreateSparseLensInput!) {\n  createSparseLens(input: $input) {\n    ...SparseLens\n    __typename\n  }\n}'

class CreateMeshLensMutation(BaseModel):
    """No documentation found for this operation."""
    create_mesh_lens: MeshLens = Field(alias='createMeshLens')
    "The lens keeping these windows of a mesh collection's own space: the one that exists, or a new one"

    class Arguments(BaseModel):
        """Arguments for CreateMeshLens """
        input: CreateMeshLensInput

    class Meta:
        """Meta class for CreateMeshLens """
        document = 'fragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment MeshLens on MeshLens {\n  descriptors\n  id\n  name\n  kind\n  meshCollection {\n    id\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}\n\nmutation CreateMeshLens($input: CreateMeshLensInput!) {\n  createMeshLens(input: $input) {\n    ...MeshLens\n    __typename\n  }\n}'

class CreateNetworkLensMutation(BaseModel):
    """No documentation found for this operation."""
    create_network_lens: NetworkLens = Field(alias='createNetworkLens')
    "The lens keeping these windows of a network collection's own space: the one that exists, or a new one"

    class Arguments(BaseModel):
        """Arguments for CreateNetworkLens """
        input: CreateNetworkLensInput

    class Meta:
        """Meta class for CreateNetworkLens """
        document = 'fragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment NetworkLens on NetworkLens {\n  descriptors\n  id\n  name\n  kind\n  networkCollection {\n    id\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}\n\nmutation CreateNetworkLens($input: CreateNetworkLensInput!) {\n  createNetworkLens(input: $input) {\n    ...NetworkLens\n    __typename\n  }\n}'

class CreateFixtureLensMutation(BaseModel):
    """ A clip box, in the model's own axes and unit."""
    create_fixture_lens: FixtureLens = Field(alias='createFixtureLens')
    "The lens keeping these windows of a fixture's own space -- a clip box: the one that exists, or a new one"

    class Arguments(BaseModel):
        """Arguments for CreateFixtureLens """
        input: CreateFixtureLensInput

    class Meta:
        """Meta class for CreateFixtureLens """
        document = 'fragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment FixtureLens on FixtureLens {\n  descriptors\n  id\n  name\n  kind\n  fixture {\n    id\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}\n\nmutation CreateFixtureLens($input: CreateFixtureLensInput!) {\n  createFixtureLens(input: $input) {\n    ...FixtureLens\n    __typename\n  }\n}'

class CreateAnnotationLensMutation(BaseModel):
    """No documentation found for this operation."""
    create_annotation_lens: AnnotationLens = Field(alias='createAnnotationLens')
    "The lens keeping these windows of an annotation collection's drawing space: the one that exists, or a new one"

    class Arguments(BaseModel):
        """Arguments for CreateAnnotationLens """
        input: CreateAnnotationLensInput

    class Meta:
        """Meta class for CreateAnnotationLens """
        document = 'fragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment AnnotationLens on AnnotationLens {\n  descriptors\n  id\n  name\n  kind\n  annotationCollection {\n    id\n    name\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}\n\nmutation CreateAnnotationLens($input: CreateAnnotationLensInput!) {\n  createAnnotationLens(input: $input) {\n    ...AnnotationLens\n    __typename\n  }\n}'

class SetPositionLabelMutationSetPositionLabelBase(BaseModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    label: str
    'What to call this lens in a list on one line, never empty: its `title`, its `origin` when the title is not already it, and its `detail` (`GFP · cells.zarr · y[0:32]`); a whole lens is called by its container. The title comes first because a row is cut at its end. A reader that lays the parts out itself asks for them instead'
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    model_config = ConfigDict(frozen=True)

class SetPositionLabelMutationSetPositionLabelBaseAnnotationLens(SetPositionLabelMutationSetPositionLabelBase, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class SetPositionLabelMutationSetPositionLabelBaseArrayLens(SetPositionLabelMutationSetPositionLabelBase, Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class SetPositionLabelMutationSetPositionLabelBaseFixtureLens(SetPositionLabelMutationSetPositionLabelBase, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class SetPositionLabelMutationSetPositionLabelBaseMeshLens(SetPositionLabelMutationSetPositionLabelBase, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class SetPositionLabelMutationSetPositionLabelBaseNetworkLens(SetPositionLabelMutationSetPositionLabelBase, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class SetPositionLabelMutationSetPositionLabelBaseSparseLens(SetPositionLabelMutationSetPositionLabelBase, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class SetPositionLabelMutationSetPositionLabelBaseTableLens(SetPositionLabelMutationSetPositionLabelBase, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class SetPositionLabelMutationSetPositionLabelBaseCatchAll(SetPositionLabelMutationSetPositionLabelBase, BaseModel):
    """Catch all class for SetPositionLabelMutationSetPositionLabelBase"""
    typename: str = Field(alias='__typename', exclude=True)

class SetPositionLabelMutation(BaseModel):
    """ A lens has no name of its own: this names the positions it pins (a channel, a frame), and
 every lens pinning them -- its crops, the sub-lens a scene draws the channel through -- is
 called by it. Null or blank removes the name, and what ingest recorded names them again."""
    set_position_label: Annotated[SetPositionLabelMutationSetPositionLabelBaseAnnotationLens | SetPositionLabelMutationSetPositionLabelBaseArrayLens | SetPositionLabelMutationSetPositionLabelBaseFixtureLens | SetPositionLabelMutationSetPositionLabelBaseMeshLens | SetPositionLabelMutationSetPositionLabelBaseNetworkLens | SetPositionLabelMutationSetPositionLabelBaseSparseLens | SetPositionLabelMutationSetPositionLabelBaseTableLens, Field(discriminator='typename')] | SetPositionLabelMutationSetPositionLabelBaseCatchAll = Field(alias='setPositionLabel')
    'Name the positions a lens pins (a channel, a frame), or remove the name: how a lens is named. The name sits at the coordinate anchor of those positions, beside what ingest recorded there, and every lens pinning them -- this one, its crops, the sub-lens a scene draws the channel through -- is called by it (`Lens.name`). A crop is named by the annotation it was cut to, a container by its own name'

    class Arguments(BaseModel):
        """Arguments for SetPositionLabel """
        input: SetPositionLabelInput

    class Meta:
        """Meta class for SetPositionLabel """
        document = 'mutation SetPositionLabel($input: SetPositionLabelInput!) {\n  setPositionLabel(input: $input) {\n    id\n    name\n    label\n    kind\n    __typename\n  }\n}'

class SetLensDefaultSceneMutationSetLensDefaultSceneDefaultScene(SceneTrait, BaseModel):
    """A composition that shows **where**: every screen axis is an axis of its world -- a place, with a time or space axis -- and each layer is placed there by the graph's edges, so refining a registration moves what is drawn. Values are drawn as appearance: an image's intensity as colour, a table's `area` as the colour or size of its points. The counterpart of a chart, which shows *how much*: there values are drawn as position. The same table lens may be drawn both ways -- nuclei at their `(y, x)` on the image here, at `(area, volume)` in a VALUES chart. If rotating the view makes sense, it is a scene. The scene carries no units of its own -- they are per-axis, on the axes of its world system"""
    __identifier__: ClassVar[Literal['@mikro/scene']] = '@mikro/scene'
    typename: Literal['Scene'] = Field(alias='__typename', default='Scene', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBase(BaseModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    id: ID
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    default_scene: SetLensDefaultSceneMutationSetLensDefaultSceneDefaultScene | None = Field(default=None, alias='defaultScene')
    "The scene to open for this lens: its own nomination (`setLensDefaultScene`, or `createSceneFromLens`), falling back to its container's whole lens' while it has none. A container's nomination is its whole lens', so a whole lens answers for the container. A nomination, not a derivation"
    model_config = ConfigDict(frozen=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseAnnotationLens(SetLensDefaultSceneMutationSetLensDefaultSceneBase, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseArrayLens(SetLensDefaultSceneMutationSetLensDefaultSceneBase, Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseFixtureLens(SetLensDefaultSceneMutationSetLensDefaultSceneBase, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseMeshLens(SetLensDefaultSceneMutationSetLensDefaultSceneBase, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseNetworkLens(SetLensDefaultSceneMutationSetLensDefaultSceneBase, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseSparseLens(SetLensDefaultSceneMutationSetLensDefaultSceneBase, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseTableLens(SetLensDefaultSceneMutationSetLensDefaultSceneBase, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class SetLensDefaultSceneMutationSetLensDefaultSceneBaseCatchAll(SetLensDefaultSceneMutationSetLensDefaultSceneBase, BaseModel):
    """Catch all class for SetLensDefaultSceneMutationSetLensDefaultSceneBase"""
    typename: str = Field(alias='__typename', exclude=True)

class SetLensDefaultSceneMutation(BaseModel):
    """No documentation found for this operation."""
    set_lens_default_scene: Annotated[SetLensDefaultSceneMutationSetLensDefaultSceneBaseAnnotationLens | SetLensDefaultSceneMutationSetLensDefaultSceneBaseArrayLens | SetLensDefaultSceneMutationSetLensDefaultSceneBaseFixtureLens | SetLensDefaultSceneMutationSetLensDefaultSceneBaseMeshLens | SetLensDefaultSceneMutationSetLensDefaultSceneBaseNetworkLens | SetLensDefaultSceneMutationSetLensDefaultSceneBaseSparseLens | SetLensDefaultSceneMutationSetLensDefaultSceneBaseTableLens, Field(discriminator='typename')] | SetLensDefaultSceneMutationSetLensDefaultSceneBaseCatchAll = Field(alias='setLensDefaultScene')
    "Nominate the scene to open for a lens, and take its thumbnail from. Null clears it. On an unsliced lens this writes its dataset's nomination: the lens is the dataset, looked at whole"

    class Arguments(BaseModel):
        """Arguments for SetLensDefaultScene """
        input: SetLensDefaultSceneInput

    class Meta:
        """Meta class for SetLensDefaultScene """
        document = 'mutation SetLensDefaultScene($input: SetLensDefaultSceneInput!) {\n  setLensDefaultScene(input: $input) {\n    id\n    kind\n    defaultScene {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n}'

class DeleteLensMutation(BaseModel):
    """ Refused for a container's whole lens, and while a layer draws through the lens."""
    delete_lens: ID = Field(alias='deleteLens')
    "Delete a lens of any kind. Refused while a layer draws through it, and for a container's whole lens"

    class Arguments(BaseModel):
        """Arguments for DeleteLens """
        input: DeleteLensInput

    class Meta:
        """Meta class for DeleteLens """
        document = 'mutation DeleteLens($input: DeleteLensInput!) {\n  deleteLens(input: $input)\n}'

class SetDefaultDisplayMutationSetDefaultDisplay(BaseModel):
    """How the values at an anchor's coordinates are drawn unless a layer says otherwise: what a new intensity layer over them takes for what it leaves unset, and what data derived from them inherits (the colour through any but a CATEGORIZED derivation, the window only through IDENTICAL ones)"""
    typename: Literal['DefaultDisplay'] = Field(alias='__typename', default='DefaultDisplay', exclude=True)
    id: ID
    colormap: ColorMap | None = Field(default=None)
    "The colormap; 'intensity' beside a tint"
    color: tuple[int, ...] | None = Field(default=None)
    'A solid RGBA tint, four components 0..255'
    clim_min: float | None = Field(default=None, alias='climMin')
    'Lower contrast limit'
    clim_max: float | None = Field(default=None, alias='climMax')
    'Upper contrast limit'
    gamma: float | None = Field(default=None)
    'Gamma correction'
    model_config = ConfigDict(frozen=True)

class SetDefaultDisplayMutation(BaseModel):
    """No documentation found for this operation."""
    set_default_display: SetDefaultDisplayMutationSetDefaultDisplay | None = Field(default=None, alias='setDefaultDisplay')
    "Set how a channel is drawn unless a layer says otherwise -- from fields, or from an intensity layer ('make this the default') -- or remove it by naming a lens and no field. It sits at the channel's coordinate anchor; every intensity layer created over the channel without a colour, and data derived from it, reads it"

    class Arguments(BaseModel):
        """Arguments for SetDefaultDisplay """
        input: SetDefaultDisplayInput

    class Meta:
        """Meta class for SetDefaultDisplay """
        document = 'mutation SetDefaultDisplay($input: SetDefaultDisplayInput!) {\n  setDefaultDisplay(input: $input) {\n    id\n    colormap\n    color\n    climMin\n    climMax\n    gamma\n    __typename\n  }\n}'

class CreateMeshCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    create_mesh_collection: MeshCollection = Field(alias='createMeshCollection')
    'Register an immutable mesh collection against a coordinate system'

    class Arguments(BaseModel):
        """Arguments for CreateMeshCollection """
        input: CreateMeshCollectionInput

    class Meta:
        """Meta class for CreateMeshCollection """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment FabriksStore on FabriksStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment MeshCollection on MeshCollection {\n  key\n  descriptors\n  id\n  name\n  label\n  specVersion\n  grid\n  encoding\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...FabriksStore\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}\n\nmutation CreateMeshCollection($input: CreateMeshCollectionInput!) {\n  createMeshCollection(input: $input) {\n    ...MeshCollection\n    __typename\n  }\n}'

class CreateDerivedMeshCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    create_derived_mesh_collection: MeshCollection = Field(alias='createDerivedMeshCollection')
    "Create a mesh collection computed from other data: named by its primary source and `key`, filed with that source, placed through its derivation edges. The only way to make a derived mesh collection; `createMeshCollection` makes roots. A person's version (a mask corrected by hand) passes `judgedFrom` instead of `derivedFrom`; that needs `mikro_judge`"

    class Arguments(BaseModel):
        """Arguments for CreateDerivedMeshCollection """
        input: CreateDerivedMeshCollectionInput

    class Meta:
        """Meta class for CreateDerivedMeshCollection """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment FabriksStore on FabriksStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment MeshCollection on MeshCollection {\n  key\n  descriptors\n  id\n  name\n  label\n  specVersion\n  grid\n  encoding\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...FabriksStore\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}\n\nmutation CreateDerivedMeshCollection($input: CreateDerivedMeshCollectionInput!) {\n  createDerivedMeshCollection(input: $input) {\n    ...MeshCollection\n    __typename\n  }\n}'

class DeleteMeshCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    delete_mesh_collection: ID = Field(alias='deleteMeshCollection')
    'Delete an existing mesh collection'

    class Arguments(BaseModel):
        """Arguments for DeleteMeshCollection """
        input: DeleteMeshCollectionInput

    class Meta:
        """Meta class for DeleteMeshCollection """
        document = 'mutation DeleteMeshCollection($input: DeleteMeshCollectionInput!) {\n  deleteMeshCollection(input: $input)\n}'

class CreateNetworkCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    create_network_collection: NetworkCollection = Field(alias='createNetworkCollection')
    'Register an immutable network collection from an uploaded konnektion store, in a coordinate system of its own'

    class Arguments(BaseModel):
        """Arguments for CreateNetworkCollection """
        input: CreateNetworkCollectionInput

    class Meta:
        """Meta class for CreateNetworkCollection """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment KonnektionStore on KonnektionStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  attributes\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment NetworkCollection on NetworkCollection {\n  key\n  descriptors\n  id\n  name\n  label\n  specVersion\n  grid\n  encoding\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...KonnektionStore\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}\n\nmutation CreateNetworkCollection($input: CreateNetworkCollectionInput!) {\n  createNetworkCollection(input: $input) {\n    ...NetworkCollection\n    __typename\n  }\n}'

class CreateDerivedNetworkCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    create_derived_network_collection: NetworkCollection = Field(alias='createDerivedNetworkCollection')
    "Create a network collection computed from other data: named by its primary source and `key`, filed with that source, placed through its derivation edges. The only way to make a derived network collection; `createNetworkCollection` makes roots. A person's version (a mask corrected by hand) passes `judgedFrom` instead of `derivedFrom`; that needs `mikro_judge`"

    class Arguments(BaseModel):
        """Arguments for CreateDerivedNetworkCollection """
        input: CreateDerivedNetworkCollectionInput

    class Meta:
        """Meta class for CreateDerivedNetworkCollection """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment KonnektionStore on KonnektionStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  attributes\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment NetworkCollection on NetworkCollection {\n  key\n  descriptors\n  id\n  name\n  label\n  specVersion\n  grid\n  encoding\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...KonnektionStore\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}\n\nmutation CreateDerivedNetworkCollection($input: CreateDerivedNetworkCollectionInput!) {\n  createDerivedNetworkCollection(input: $input) {\n    ...NetworkCollection\n    __typename\n  }\n}'

class DeleteNetworkCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    delete_network_collection: ID = Field(alias='deleteNetworkCollection')
    'Delete an existing network collection'

    class Arguments(BaseModel):
        """Arguments for DeleteNetworkCollection """
        input: DeleteNetworkCollectionInput

    class Meta:
        """Meta class for DeleteNetworkCollection """
        document = 'mutation DeleteNetworkCollection($input: DeleteNetworkCollectionInput!) {\n  deleteNetworkCollection(input: $input)\n}'

class CreatePhasorLayerMutation(BaseModel):
    """No documentation found for this operation."""
    create_phasor_layer: LayerPhasorLayer = Field(alias='createPhasorLayer')
    'Create a phasor layer, reducing one axis of a lens to a phasor and coloring each pixel by it: a lifetime overlay over a FLIM (microtime) cube, or a spectral one over a hyperspectral cube. For a phasor composited *with* an ordinary intensity channel, use createLayer with a PhasorNode in the graph'

    class Arguments(BaseModel):
        """Arguments for CreatePhasorLayer """
        input: CreatePhasorLayerInput

    class Meta:
        """Meta class for CreatePhasorLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nmutation CreatePhasorLayer($input: CreatePhasorLayerInput!) {\n  createPhasorLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'

class CreatePhasorHistogramMutation(BaseModel):
    """No documentation found for this operation."""
    create_phasor_histogram: PhasorHistogram = Field(alias='createPhasorHistogram')
    'Attach a phasor distribution (the 2D g/s density at one axis and harmonic) to a dataset, so a client can range a phasor overlay without reading the cube'

    class Arguments(BaseModel):
        """Arguments for CreatePhasorHistogram """
        input: CreatePhasorHistogramInput

    class Meta:
        """Meta class for CreatePhasorHistogram """
        document = 'fragment PhasorHistogram on PhasorHistogram {\n  id\n  axis\n  harmonic\n  bins\n  gMin\n  gMax\n  sMin\n  sMax\n  total\n  calibrated\n  counts\n  profile\n  __typename\n}\n\nmutation CreatePhasorHistogram($input: CreatePhasorHistogramInput!) {\n  createPhasorHistogram(input: $input) {\n    ...PhasorHistogram\n    __typename\n  }\n}'

class CreatePhasorCalibrationMutation(BaseModel):
    """No documentation found for this operation."""
    create_phasor_calibration: PhasorCalibration = Field(alias='createPhasorCalibration')
    'Attach an instrument-response correction to a dataset, taking a raw phasor to a calibrated one'

    class Arguments(BaseModel):
        """Arguments for CreatePhasorCalibration """
        input: CreatePhasorCalibrationInput

    class Meta:
        """Meta class for CreatePhasorCalibration """
        document = 'fragment PhasorCalibration on PhasorCalibration {\n  id\n  axis\n  harmonic\n  phaseOffset\n  modulationFactor\n  reference\n  __typename\n}\n\nmutation CreatePhasorCalibration($input: CreatePhasorCalibrationInput!) {\n  createPhasorCalibration(input: $input) {\n    ...PhasorCalibration\n    __typename\n  }\n}'

class CreateSetupMutation(BaseModel):
    """No documentation found for this operation."""
    create_setup: Setup = Field(alias='createSetup')
    "Make a setup -- a physical setup whose instruments are revisions of each other, e.g. 'Prisma, room 0.12' -- and group instruments in it"

    class Arguments(BaseModel):
        """Arguments for CreateSetup """
        input: CreateSetupInput

    class Meta:
        """Meta class for CreateSetup """
        document = 'fragment Setup on Setup {\n  id\n  name\n  category\n  description\n  frames {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nmutation CreateSetup($input: CreateSetupInput!) {\n  createSetup(input: $input) {\n    ...Setup\n    __typename\n  }\n}'

class UpdateSetupMutation(BaseModel):
    """No documentation found for this operation."""
    update_setup: Setup = Field(alias='updateSetup')
    'Rename or describe a setup'

    class Arguments(BaseModel):
        """Arguments for UpdateSetup """
        input: UpdateSetupInput

    class Meta:
        """Meta class for UpdateSetup """
        document = 'fragment Setup on Setup {\n  id\n  name\n  category\n  description\n  frames {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateSetup($input: UpdateSetupInput!) {\n  updateSetup(input: $input) {\n    ...Setup\n    __typename\n  }\n}'

class RecordStockCheckMutation(BaseModel):
    """No documentation found for this operation."""
    record_stock_check: StockCheck = Field(alias='recordStockCheck')
    'Record how much of a counted entity is there: its stock estimate starts again from it'

    class Arguments(BaseModel):
        """Arguments for RecordStockCheck """
        input: RecordStockCheckInput

    class Meta:
        """Meta class for RecordStockCheck """
        document = 'fragment StockCheck on StockCheck {\n  id\n  amount\n  at\n  note\n  entity {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nmutation RecordStockCheck($input: RecordStockCheckInput!) {\n  recordStockCheck(input: $input) {\n    ...StockCheck\n    __typename\n  }\n}'

class DeleteStockCheckMutation(BaseModel):
    """No documentation found for this operation."""
    delete_stock_check: ID = Field(alias='deleteStockCheck')
    'Delete a stock check'

    class Arguments(BaseModel):
        """Arguments for DeleteStockCheck """
        input: DeleteStockCheckInput

    class Meta:
        """Meta class for DeleteStockCheck """
        document = 'mutation DeleteStockCheck($input: DeleteStockCheckInput!) {\n  deleteStockCheck(input: $input)\n}'

class CreatePlannedEventMutation(BaseModel):
    """No documentation found for this operation."""
    create_planned_event: tuple[PlannedEvent, ...] = Field(alias='createPlannedEvent')
    'Plan an event on the lab calendar, or a repeat of them'

    class Arguments(BaseModel):
        """Arguments for CreatePlannedEvent """
        input: CreatePlannedEventInput

    class Meta:
        """Meta class for CreatePlannedEvent """
        document = 'fragment PlannedParticipant on PlannedParticipant {\n  id\n  role\n  count\n  entity {\n    id\n    name\n    __typename\n  }\n  kind {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nfragment PlannedEvent on PlannedEvent {\n  id\n  category\n  status\n  name\n  start\n  end\n  parameters\n  note\n  reason\n  series\n  offsetDays\n  overdue\n  protocol {\n    id\n    name\n    __typename\n  }\n  setup {\n    id\n    name\n    __typename\n  }\n  assignee {\n    id\n    sub\n    __typename\n  }\n  event {\n    id\n    __typename\n  }\n  afterPlan {\n    id\n    __typename\n  }\n  afterEvent {\n    id\n    __typename\n  }\n  participants {\n    ...PlannedParticipant\n    __typename\n  }\n  __typename\n}\n\nmutation CreatePlannedEvent($input: CreatePlannedEventInput!) {\n  createPlannedEvent(input: $input) {\n    ...PlannedEvent\n    __typename\n  }\n}'

class UpdatePlannedEventMutation(BaseModel):
    """No documentation found for this operation."""
    update_planned_event: PlannedEvent = Field(alias='updatePlannedEvent')
    'Edit an open plan; the plans after it move with it'

    class Arguments(BaseModel):
        """Arguments for UpdatePlannedEvent """
        input: UpdatePlannedEventInput

    class Meta:
        """Meta class for UpdatePlannedEvent """
        document = 'fragment PlannedParticipant on PlannedParticipant {\n  id\n  role\n  count\n  entity {\n    id\n    name\n    __typename\n  }\n  kind {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nfragment PlannedEvent on PlannedEvent {\n  id\n  category\n  status\n  name\n  start\n  end\n  parameters\n  note\n  reason\n  series\n  offsetDays\n  overdue\n  protocol {\n    id\n    name\n    __typename\n  }\n  setup {\n    id\n    name\n    __typename\n  }\n  assignee {\n    id\n    sub\n    __typename\n  }\n  event {\n    id\n    __typename\n  }\n  afterPlan {\n    id\n    __typename\n  }\n  afterEvent {\n    id\n    __typename\n  }\n  participants {\n    ...PlannedParticipant\n    __typename\n  }\n  __typename\n}\n\nmutation UpdatePlannedEvent($input: UpdatePlannedEventInput!) {\n  updatePlannedEvent(input: $input) {\n    ...PlannedEvent\n    __typename\n  }\n}'

class SetPlannedEventStatusMutation(BaseModel):
    """No documentation found for this operation."""
    set_planned_event_status: PlannedEvent = Field(alias='setPlannedEventStatus')
    'Skip, cancel or reopen a plan'

    class Arguments(BaseModel):
        """Arguments for SetPlannedEventStatus """
        input: SetPlannedEventStatusInput

    class Meta:
        """Meta class for SetPlannedEventStatus """
        document = 'fragment PlannedParticipant on PlannedParticipant {\n  id\n  role\n  count\n  entity {\n    id\n    name\n    __typename\n  }\n  kind {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nfragment PlannedEvent on PlannedEvent {\n  id\n  category\n  status\n  name\n  start\n  end\n  parameters\n  note\n  reason\n  series\n  offsetDays\n  overdue\n  protocol {\n    id\n    name\n    __typename\n  }\n  setup {\n    id\n    name\n    __typename\n  }\n  assignee {\n    id\n    sub\n    __typename\n  }\n  event {\n    id\n    __typename\n  }\n  afterPlan {\n    id\n    __typename\n  }\n  afterEvent {\n    id\n    __typename\n  }\n  participants {\n    ...PlannedParticipant\n    __typename\n  }\n  __typename\n}\n\nmutation SetPlannedEventStatus($input: SetPlannedEventStatusInput!) {\n  setPlannedEventStatus(input: $input) {\n    ...PlannedEvent\n    __typename\n  }\n}'

class DeletePlannedEventMutation(BaseModel):
    """No documentation found for this operation."""
    delete_planned_event: ID = Field(alias='deletePlannedEvent')
    'Delete a plan'

    class Arguments(BaseModel):
        """Arguments for DeletePlannedEvent """
        input: DeletePlannedEventInput

    class Meta:
        """Meta class for DeletePlannedEvent """
        document = 'mutation DeletePlannedEvent($input: DeletePlannedEventInput!) {\n  deletePlannedEvent(input: $input)\n}'

class CreateScheduleTemplateMutation(BaseModel):
    """No documentation found for this operation."""
    create_schedule_template: ScheduleTemplate = Field(alias='createScheduleTemplate')
    'Make a reusable experiment timeline'

    class Arguments(BaseModel):
        """Arguments for CreateScheduleTemplate """
        input: CreateScheduleTemplateInput

    class Meta:
        """Meta class for CreateScheduleTemplate """
        document = 'fragment ScheduleTemplate on ScheduleTemplate {\n  id\n  name\n  description\n  steps {\n    key\n    category\n    protocol\n    name\n    after\n    offsetDays\n    setup\n    parameters\n    participants {\n      role\n      subject\n      kind\n      count\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nmutation CreateScheduleTemplate($input: CreateScheduleTemplateInput!) {\n  createScheduleTemplate(input: $input) {\n    ...ScheduleTemplate\n    __typename\n  }\n}'

class UpdateScheduleTemplateMutation(BaseModel):
    """No documentation found for this operation."""
    update_schedule_template: ScheduleTemplate = Field(alias='updateScheduleTemplate')
    'Edit a schedule; plans made from it stay'

    class Arguments(BaseModel):
        """Arguments for UpdateScheduleTemplate """
        input: UpdateScheduleTemplateInput

    class Meta:
        """Meta class for UpdateScheduleTemplate """
        document = 'fragment ScheduleTemplate on ScheduleTemplate {\n  id\n  name\n  description\n  steps {\n    key\n    category\n    protocol\n    name\n    after\n    offsetDays\n    setup\n    parameters\n    participants {\n      role\n      subject\n      kind\n      count\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateScheduleTemplate($input: UpdateScheduleTemplateInput!) {\n  updateScheduleTemplate(input: $input) {\n    ...ScheduleTemplate\n    __typename\n  }\n}'

class DeleteScheduleTemplateMutation(BaseModel):
    """No documentation found for this operation."""
    delete_schedule_template: ID = Field(alias='deleteScheduleTemplate')
    'Delete a schedule; plans made from it stay'

    class Arguments(BaseModel):
        """Arguments for DeleteScheduleTemplate """
        input: DeleteScheduleTemplateInput

    class Meta:
        """Meta class for DeleteScheduleTemplate """
        document = 'mutation DeleteScheduleTemplate($input: DeleteScheduleTemplateInput!) {\n  deleteScheduleTemplate(input: $input)\n}'

class ApplyScheduleMutation(BaseModel):
    """No documentation found for this operation."""
    apply_schedule: tuple[PlannedEvent, ...] = Field(alias='applySchedule')
    "Plan a schedule's steps for each of these entities"

    class Arguments(BaseModel):
        """Arguments for ApplySchedule """
        input: ApplyScheduleInput

    class Meta:
        """Meta class for ApplySchedule """
        document = 'fragment PlannedParticipant on PlannedParticipant {\n  id\n  role\n  count\n  entity {\n    id\n    name\n    __typename\n  }\n  kind {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nfragment PlannedEvent on PlannedEvent {\n  id\n  category\n  status\n  name\n  start\n  end\n  parameters\n  note\n  reason\n  series\n  offsetDays\n  overdue\n  protocol {\n    id\n    name\n    __typename\n  }\n  setup {\n    id\n    name\n    __typename\n  }\n  assignee {\n    id\n    sub\n    __typename\n  }\n  event {\n    id\n    __typename\n  }\n  afterPlan {\n    id\n    __typename\n  }\n  afterEvent {\n    id\n    __typename\n  }\n  participants {\n    ...PlannedParticipant\n    __typename\n  }\n  __typename\n}\n\nmutation ApplySchedule($input: ApplyScheduleInput!) {\n  applySchedule(input: $input) {\n    ...PlannedEvent\n    __typename\n  }\n}'

class BindSetupFrameMutation(BaseModel):
    """No documentation found for this operation."""
    bind_setup_frame: Setup = Field(alias='bindSetupFrame')
    "Make a space a setup's own frame (its stage, its bore)"

    class Arguments(BaseModel):
        """Arguments for BindSetupFrame """
        input: BindSetupFrameInput

    class Meta:
        """Meta class for BindSetupFrame """
        document = 'fragment Setup on Setup {\n  id\n  name\n  category\n  description\n  frames {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nmutation BindSetupFrame($input: BindSetupFrameInput!) {\n  bindSetupFrame(input: $input) {\n    ...Setup\n    __typename\n  }\n}'

class UnbindSetupFrameMutation(BaseModel):
    """No documentation found for this operation."""
    unbind_setup_frame: Setup = Field(alias='unbindSetupFrame')
    "Make a space no longer a setup's frame"

    class Arguments(BaseModel):
        """Arguments for UnbindSetupFrame """
        input: UnbindSetupFrameInput

    class Meta:
        """Meta class for UnbindSetupFrame """
        document = 'fragment Setup on Setup {\n  id\n  name\n  category\n  description\n  frames {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nmutation UnbindSetupFrame($input: UnbindSetupFrameInput!) {\n  unbindSetupFrame(input: $input) {\n    ...Setup\n    __typename\n  }\n}'

class RecordReadoutExportMutationRecordReadoutExportReadout(BaseModel):
    """One version of a project's readout: its rows (a slot's members) and its measures. Values are read, never stored"""
    typename: Literal['ProjectReadout'] = Field(alias='__typename', default='ProjectReadout', exclude=True)
    version: int
    model_config = ConfigDict(frozen=True)

class RecordReadoutExportMutationRecordReadoutExport(BaseModel):
    """A readout written out as a table: which version, of how many members, into which table"""
    typename: Literal['ReadoutExport'] = Field(alias='__typename', default='ReadoutExport', exclude=True)
    id: ID
    rows: int
    readout: RecordReadoutExportMutationRecordReadoutExportReadout
    'The version it read'
    model_config = ConfigDict(frozen=True)

class RecordReadoutExportMutation(BaseModel):
    """ Say a table is what a readout version read: an export's last step."""
    record_readout_export: RecordReadoutExportMutationRecordReadoutExport = Field(alias='recordReadoutExport')
    "Say a table is what a project's readout read (its version, how many members): what an export does once it has written the table. Refused to anyone blind to the project"

    class Arguments(BaseModel):
        """Arguments for RecordReadoutExport """
        input: RecordReadoutExportInput

    class Meta:
        """Meta class for RecordReadoutExport """
        document = 'mutation RecordReadoutExport($input: RecordReadoutExportInput!) {\n  recordReadoutExport(input: $input) {\n    id\n    rows\n    readout {\n      version\n      __typename\n    }\n    __typename\n  }\n}'

class SetProjectReadoutMutationSetProjectReadout(BaseModel):
    """One version of a project's readout: its rows (a slot's members) and its measures. Values are read, never stored"""
    typename: Literal['ProjectReadout'] = Field(alias='__typename', default='ProjectReadout', exclude=True)
    id: ID
    version: int
    measures: tuple[ReadoutMeasure, ...]
    model_config = ConfigDict(frozen=True)

class SetProjectReadoutMutation(BaseModel):
    """ A new version of a project's readout: its rows (a slot's members) and measures. Its owner only."""
    set_project_readout: SetProjectReadoutMutationSetProjectReadout = Field(alias='setProjectReadout')
    "Set what a project's members are read by: its readout's rows and measures, as a new version (unless nothing changed). Its owner only"

    class Arguments(BaseModel):
        """Arguments for SetProjectReadout """
        input: SetProjectReadoutInput

    class Meta:
        """Meta class for SetProjectReadout """
        document = 'fragment ReadoutPath on ReadoutPath {\n  feature\n  protocol\n  steps {\n    app\n    action\n    kinds\n    direct\n    __typename\n  }\n  pick\n  __typename\n}\n\nfragment ReadoutMeasure on ReadoutMeasure {\n  key\n  label\n  feature\n  source\n  sourceKey\n  protocol\n  unit\n  aggregate\n  path {\n    ...ReadoutPath\n    __typename\n  }\n  __typename\n}\n\nmutation SetProjectReadout($input: SetProjectReadoutInput!) {\n  setProjectReadout(input: $input) {\n    id\n    version\n    measures {\n      ...ReadoutMeasure\n      __typename\n    }\n    __typename\n  }\n}'

class CreateScalarDatasetMutation(BaseModel):
    """ No `transform` in `derivedFrom` / `judgedFrom`: a scalar's space has no axes, so every edge is UNMAPPABLE."""
    create_scalar_dataset: ScalarDataset = Field(alias='createScalarDataset')
    'Record one value (a quantity or a code) in a space of its own with no axes, derived from what it was computed from. A value a person states (`org/cluster_count`) passes `judgedFrom` instead; that needs `mikro_judge`'

    class Arguments(BaseModel):
        """Arguments for CreateScalarDataset """
        input: ScalarInput

    class Meta:
        """Meta class for CreateScalarDataset """
        document = 'fragment ScalarDataset on ScalarDataset {\n  descriptors\n  id\n  name\n  key\n  magnitude\n  unit\n  code\n  origin\n  supersedes {\n    id\n    __typename\n  }\n  createdAt\n  __typename\n}\n\nmutation CreateScalarDataset($input: ScalarInput!) {\n  createScalarDataset(input: $input) {\n    ...ScalarDataset\n    __typename\n  }\n}'

class CreateScalarDatasetsMutation(BaseModel):
    """No documentation found for this operation."""
    create_scalar_datasets: tuple[ScalarDataset, ...] = Field(alias='createScalarDatasets')
    'Record many scalars in one transaction'

    class Arguments(BaseModel):
        """Arguments for CreateScalarDatasets """
        input: CreateScalarDatasetsInput

    class Meta:
        """Meta class for CreateScalarDatasets """
        document = 'fragment ScalarDataset on ScalarDataset {\n  descriptors\n  id\n  name\n  key\n  magnitude\n  unit\n  code\n  origin\n  supersedes {\n    id\n    __typename\n  }\n  createdAt\n  __typename\n}\n\nmutation CreateScalarDatasets($input: CreateScalarDatasetsInput!) {\n  createScalarDatasets(input: $input) {\n    ...ScalarDataset\n    __typename\n  }\n}'

class DeleteScalarDatasetMutation(BaseModel):
    """No documentation found for this operation."""
    delete_scalar_dataset: ID = Field(alias='deleteScalarDataset')
    'Delete a scalar. One a correction supersedes is kept while the correction stands'

    class Arguments(BaseModel):
        """Arguments for DeleteScalarDataset """
        input: DeleteScalarDatasetInput

    class Meta:
        """Meta class for DeleteScalarDataset """
        document = 'mutation DeleteScalarDataset($input: DeleteScalarDatasetInput!) {\n  deleteScalarDataset(input: $input)\n}'

class CreateSceneMutation(BaseModel):
    """No documentation found for this operation."""
    create_scene: Scene = Field(alias='createScene')
    'Create a new scene over a world coordinate system: an adopted existing system, or an ordinary SHARED one created for it (never owned by the scene -- it outlives it)'

    class Arguments(BaseModel):
        """Arguments for CreateScene """
        input: CreateSceneInput

    class Meta:
        """Meta class for CreateScene """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nmutation CreateScene($input: CreateSceneInput!) {\n  createScene(input: $input) {\n    ...Scene\n    __typename\n  }\n}'

class CreateSceneFromCoordinateSystemMutation(BaseModel):
    """No documentation found for this operation."""
    create_scene_from_coordinate_system: Scene = Field(alias='createSceneFromCoordinateSystem')
    "Bootstrap a renderable scene over an existing coordinate system: a shared space (its registered sources become layers, up to the policy's nchildren) or an owned system such as a dataset's intrinsic grid or a physical space (the container's own data becomes the layer). The scene adopts the system as its world; no edges are authored. This is how a dataset is staged -- pass `intrinsicSystem` to render in pixels, or a physical space it is registered into to render at physical scale"

    class Arguments(BaseModel):
        """Arguments for CreateSceneFromCoordinateSystem """
        input: CreateSceneFromCoordinateSystemInput

    class Meta:
        """Meta class for CreateSceneFromCoordinateSystem """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nmutation CreateSceneFromCoordinateSystem($input: CreateSceneFromCoordinateSystemInput!) {\n  createSceneFromCoordinateSystem(input: $input) {\n    ...Scene\n    __typename\n  }\n}'

class UpdateSceneMutation(BaseModel):
    """No documentation found for this operation."""
    update_scene: Scene = Field(alias='updateScene')
    "Set a scene's viewer preferences: how a client should open it"

    class Arguments(BaseModel):
        """Arguments for UpdateScene """
        input: UpdateSceneInput

    class Meta:
        """Meta class for UpdateScene """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateScene($input: UpdateSceneInput!) {\n  updateScene(input: $input) {\n    ...Scene\n    __typename\n  }\n}'

class ClearSceneMutation(BaseModel):
    """No documentation found for this operation."""
    clear_scene: Scene = Field(alias='clearScene')
    'Delete every layer of a scene, keeping the scene itself. A pure view-state reset: no coordinate system, registration or dataset is touched, and other scenes over the same space never notice'

    class Arguments(BaseModel):
        """Arguments for ClearScene """
        input: ClearSceneInput

    class Meta:
        """Meta class for ClearScene """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nmutation ClearScene($input: ClearSceneInput!) {\n  clearScene(input: $input) {\n    ...Scene\n    __typename\n  }\n}'

class ReorderLayersMutation(BaseModel):
    """ Restacks a scene: every layer once, back to front."""
    reorder_layers: Scene = Field(alias='reorderLayers')
    "Restack a scene's layers: pass all of them, back to front, and each one's `order` becomes its position. A list that misses a layer or names another scene's is refused"

    class Arguments(BaseModel):
        """Arguments for ReorderLayers """
        input: ReorderLayersInput

    class Meta:
        """Meta class for ReorderLayers """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nmutation ReorderLayers($input: ReorderLayersInput!) {\n  reorderLayers(input: $input) {\n    ...Scene\n    __typename\n  }\n}'

class DeleteSceneMutation(BaseModel):
    """No documentation found for this operation."""
    delete_scene: ID = Field(alias='deleteScene')
    'Delete an existing scene'

    class Arguments(BaseModel):
        """Arguments for DeleteScene """
        input: DeleteSceneInput

    class Meta:
        """Meta class for DeleteScene """
        document = 'mutation DeleteScene($input: DeleteSceneInput!) {\n  deleteScene(input: $input)\n}'

class CreateSceneFromLensMutation(BaseModel):
    """ Stages one array lens -- a crop, a sub-volume or the whole array -- one layer per
 channel. Staging a sliced lens' *space* instead would draw its whole dataset."""
    create_scene_from_lens: Scene = Field(alias='createSceneFromLens')
    "Bootstrap a renderable scene showing one lens of any kind: a crop, a sub-volume or the whole array as one layer per channel; a window over a table as a point or track layer; a window over a mesh, network or annotation collection as that layer. Composes in the dataset's intrinsic grid, or the container's own space, unless `world` names another space the lens reaches"

    class Arguments(BaseModel):
        """Arguments for CreateSceneFromLens """
        input: CreateSceneFromLensInput

    class Meta:
        """Meta class for CreateSceneFromLens """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nmutation CreateSceneFromLens($input: CreateSceneFromLensInput!) {\n  createSceneFromLens(input: $input) {\n    ...Scene\n    __typename\n  }\n}'

class AutoVisualizeMutationAutoVisualizeBase(BaseModel):
    """A composition: something that draws data through lenses, names it by id and owns none of it. A **scene** shows *where* -- every screen axis is an axis of its world, data is placed there by the graph's edges, and values are drawn as appearance (colour, size). A **chart** shows *how much* -- values are drawn as position, and at most one axis is drawn from its world: an AXIS chart draws its one axis (intensity against `t`), a VALUES chart draws its rows at the values of their columns (nuclei at `area` against `volume`), its world saying whose rows. Only what every kind has is here -- the layers differ per kind, so select them on the concrete type"""
    model_config = ConfigDict(frozen=True)

class AutoVisualizeMutationAutoVisualizeBaseChart(Chart, AutoVisualizeMutationAutoVisualizeBase, ChartTrait, BaseModel):
    """A composition that shows **how much**: values drawn as position. The counterpart of a scene, which shows **where**: in a scene every screen axis is a world axis, data is placed by the graph's edges and values are drawn as appearance (a colour, a size); in a chart at most one axis is drawn from the world and every other position is a value. Every chart has a world -- the domain its layers' rows live in -- and every layer is placed into it. An **AXIS** chart draws its world, one metric axis with a unit, and lays TRACE, SERIES and ANNOTATION layers along it: a timelapse's intensity against `t`. A **VALUES** chart does not draw its world, which says whose rows -- a table's space, usually its INDEX axis -- and its POINTS and DISTRIBUTION layers draw those rows at the values of the columns they name: nuclei at `area` against `volume`, a histogram of `area` per `condition`. Two layers in one VALUES world are about the same rows (a table and the PCA derived from it). The same table lens may be drawn as a scene, at its `(y, x)` coloured by `area`, and as a chart at `(area, volume)`. A chart names data through lenses and owns none of it; if rotating its view would mix units, it is a chart, and if it would not, a scene"""
    __identifier__: ClassVar[Literal['@mikro/chart']] = '@mikro/chart'
    typename: Literal['Chart'] = Field(alias='__typename', default='Chart', exclude=True)

class AutoVisualizeMutationAutoVisualizeBaseGrid(Grid, AutoVisualizeMutationAutoVisualizeBase, GridTrait, BaseModel):
    """A composition that shows **which**: its rows and columns are the members of its world's one or two enumerating axes (INDEX, CHANNEL, CATEGORY), in order and with no distance between them, and a value is drawn as a cell's colour. Beside a scene, which shows *where* (screen axes a place), and a chart, which shows *how much* (values as position): row 3 of a grid comes after row 2, it is not one unit from it. Examples: a sparse matrix of genes against cells as a heatmap; a long-form table's mean per cell and channel; a plate's wells. It adopts its world -- the space whose members it lays out -- names data through lenses and owns none of it"""
    __identifier__: ClassVar[Literal['@mikro/grid']] = '@mikro/grid'
    typename: Literal['Grid'] = Field(alias='__typename', default='Grid', exclude=True)

class AutoVisualizeMutationAutoVisualizeBaseScene(Scene, AutoVisualizeMutationAutoVisualizeBase, SceneTrait, BaseModel):
    """A composition that shows **where**: every screen axis is an axis of its world -- a place, with a time or space axis -- and each layer is placed there by the graph's edges, so refining a registration moves what is drawn. Values are drawn as appearance: an image's intensity as colour, a table's `area` as the colour or size of its points. The counterpart of a chart, which shows *how much*: there values are drawn as position. The same table lens may be drawn both ways -- nuclei at their `(y, x)` on the image here, at `(area, volume)` in a VALUES chart. If rotating the view makes sense, it is a scene. The scene carries no units of its own -- they are per-axis, on the axes of its world system"""
    __identifier__: ClassVar[Literal['@mikro/scene']] = '@mikro/scene'
    typename: Literal['Scene'] = Field(alias='__typename', default='Scene', exclude=True)

class AutoVisualizeMutationAutoVisualizeBaseCatchAll(AutoVisualizeMutationAutoVisualizeBase, BaseModel):
    """Catch all class for AutoVisualizeMutationAutoVisualizeBase"""
    typename: str = Field(alias='__typename', exclude=True)

class AutoVisualizeMutation(BaseModel):
    """ Shows a space as whichever composition fits it: a chart over exactly one metric,
 unit-carrying axis, a grid over two enumerating axes, a scene otherwise."""
    auto_visualize: Annotated[AutoVisualizeMutationAutoVisualizeBaseChart | AutoVisualizeMutationAutoVisualizeBaseGrid | AutoVisualizeMutationAutoVisualizeBaseScene, Field(discriminator='typename')] | AutoVisualizeMutationAutoVisualizeBaseCatchAll = Field(alias='autoVisualize')
    'Show a coordinate system or a lens as whichever composition fits it: a chart over a space with exactly one metric, unit-carrying axis, a grid over two enumerating axes, a scene over any other space with a time or space axis. Bootstrapped from what already resides in the space; authors no edges'

    class Arguments(BaseModel):
        """Arguments for AutoVisualize """
        input: AutoVisualizeInput

    class Meta:
        """Meta class for AutoVisualize """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment GridLayer on GridLayer {\n  id\n  kind\n  name\n  grid {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  colormap\n  min\n  max\n  placement\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    __typename\n  }\n  ... on HeatmapGridLayer {\n    heatmapLens: lens {\n      id\n      name\n    }\n  }\n  ... on CellsGridLayer {\n    cellsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    cellsTable: tableDataset {\n      id\n      name\n    }\n    valueColumn\n    valueUnit\n  }\n  __typename\n}\n\nfragment Chart on Chart {\n  descriptors\n  id\n  name\n  description\n  layout\n  axis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  layers {\n    ...ChartLayer\n    __typename\n  }\n  __typename\n}\n\nfragment Grid on Grid {\n  descriptors\n  id\n  name\n  description\n  rowAxis {\n    ...Axis\n    __typename\n  }\n  columnAxis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  gridLayers: layers {\n    ...GridLayer\n    __typename\n  }\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nmutation AutoVisualize($input: AutoVisualizeInput!) {\n  autoVisualize(input: $input) {\n    ... on Scene {\n      ...Scene\n    }\n    ... on Chart {\n      ...Chart\n    }\n    ... on Grid {\n      ...Grid\n    }\n    __typename\n  }\n}'

class CreateSceneSnapshotMutation(BaseModel):
    """No documentation found for this operation."""
    create_scene_snapshot: SceneSnapshot = Field(alias='createSceneSnapshot')
    'Adopt an uploaded media file as a pre-rendered picture of a scene'

    class Arguments(BaseModel):
        """Arguments for CreateSceneSnapshot """
        input: SceneSnapshotInput

    class Meta:
        """Meta class for CreateSceneSnapshot """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment MediaStore on MediaStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nfragment SceneSnapshot on SceneSnapshot {\n  descriptors\n  id\n  name\n  scene {\n    ...Scene\n    __typename\n  }\n  store {\n    ...MediaStore\n    __typename\n  }\n  __typename\n}\n\nmutation CreateSceneSnapshot($input: SceneSnapshotInput!) {\n  createSceneSnapshot(input: $input) {\n    ...SceneSnapshot\n    __typename\n  }\n}'

class DeleteSceneSnapshotMutation(BaseModel):
    """No documentation found for this operation."""
    delete_scene_snapshot: ID = Field(alias='deleteSceneSnapshot')
    'Delete an existing scene snapshot'

    class Arguments(BaseModel):
        """Arguments for DeleteSceneSnapshot """
        input: DeleteSceneSnapshotInput

    class Meta:
        """Meta class for DeleteSceneSnapshot """
        document = 'mutation DeleteSceneSnapshot($input: DeleteSceneSnapshotInput!) {\n  deleteSceneSnapshot(input: $input)\n}'

class PinSceneSnapshotMutation(BaseModel):
    """No documentation found for this operation."""
    pin_scene_snapshot: SceneSnapshot = Field(alias='pinSceneSnapshot')
    'Pin a scene snapshot for quick access'

    class Arguments(BaseModel):
        """Arguments for PinSceneSnapshot """
        input: PinSceneSnapshotInput

    class Meta:
        """Meta class for PinSceneSnapshot """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment MediaStore on MediaStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nfragment SceneSnapshot on SceneSnapshot {\n  descriptors\n  id\n  name\n  scene {\n    ...Scene\n    __typename\n  }\n  store {\n    ...MediaStore\n    __typename\n  }\n  __typename\n}\n\nmutation PinSceneSnapshot($input: PinSceneSnapshotInput!) {\n  pinSceneSnapshot(input: $input) {\n    ...SceneSnapshot\n    __typename\n  }\n}'

class CreateSparseDatasetMutation(BaseModel):
    """No documentation found for this operation."""
    create_sparse_dataset: SparseDataset = Field(alias='createSparseDataset')
    "Create a sparse dataset from one uploaded sparse store, which holds the matrix in one or more layouts. A sparse matrix is a grid of numbers with no row labels and no column labels, so **every axis says what its positions are** through its own `identifiedBy` -- a source whose own contents are the ids (which authors a FIELD edge, and is what makes the matrix reachable from a layer over that source), or the table whose rows they are (which authors a foreign key and no edge). Carried on the axis, identified-exactly-once is a property of the input rather than a rule this enforces. Nothing about the matrix itself is declared: the spec, the shape, each layout's encoding and its chunking were read from the store when its upload was finished, and are checked against these axes rather than taken from them"

    class Arguments(BaseModel):
        """Arguments for CreateSparseDataset """
        input: CreateSparseDatasetInput

    class Meta:
        """Meta class for CreateSparseDataset """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment SparseStore on SparseStore {\n  id\n  key\n  bucket\n  path\n  spec\n  shape\n  layouts {\n    path\n    encoding\n    encodingVersion\n    indexedAxis\n    indexOrder\n    nnz\n    dtype\n    chunks\n    rangeReadable\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment SparseArray on SparseArray {\n  id\n  indexedAxis\n  indexedAxisName\n  path\n  store {\n    ...SparseStore\n    __typename\n  }\n  __typename\n}\n\nfragment SparseAxisReference on SparseAxisReference {\n  id\n  axis\n  references {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment SparseDataset on SparseDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  axisNames\n  shape\n  indexableAxes\n  arrays {\n    ...SparseArray\n    __typename\n  }\n  axisReferences {\n    ...SparseAxisReference\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nmutation CreateSparseDataset($input: CreateSparseDatasetInput!) {\n  createSparseDataset(input: $input) {\n    ...SparseDataset\n    __typename\n  }\n}'

class CreateDerivedSparseDatasetMutation(BaseModel):
    """No documentation found for this operation."""
    create_derived_sparse_dataset: SparseDataset = Field(alias='createDerivedSparseDataset')
    "Create a sparse dataset computed from other data: named by its primary source and `key`, filed with that source, placed through its derivation edges. The only way to make a derived sparse dataset; `createSparseDataset` makes roots. A person's version (a mask corrected by hand) passes `judgedFrom` instead of `derivedFrom`; that needs `mikro_judge`"

    class Arguments(BaseModel):
        """Arguments for CreateDerivedSparseDataset """
        input: CreateDerivedSparseDatasetInput

    class Meta:
        """Meta class for CreateDerivedSparseDataset """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment SparseStore on SparseStore {\n  id\n  key\n  bucket\n  path\n  spec\n  shape\n  layouts {\n    path\n    encoding\n    encodingVersion\n    indexedAxis\n    indexOrder\n    nnz\n    dtype\n    chunks\n    rangeReadable\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment SparseArray on SparseArray {\n  id\n  indexedAxis\n  indexedAxisName\n  path\n  store {\n    ...SparseStore\n    __typename\n  }\n  __typename\n}\n\nfragment SparseAxisReference on SparseAxisReference {\n  id\n  axis\n  references {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment SparseDataset on SparseDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  axisNames\n  shape\n  indexableAxes\n  arrays {\n    ...SparseArray\n    __typename\n  }\n  axisReferences {\n    ...SparseAxisReference\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nmutation CreateDerivedSparseDataset($input: CreateDerivedSparseDatasetInput!) {\n  createDerivedSparseDataset(input: $input) {\n    ...SparseDataset\n    __typename\n  }\n}'

class UpdateSparseDatasetMutation(BaseModel):
    """No documentation found for this operation."""
    update_sparse_dataset: SparseDataset = Field(alias='updateSparseDataset')
    'Rename a sparse dataset or redescribe it -- the whole of what is editable. Its stores, axes and coordinate system are fixed at creation; a recomputation is a new dataset'

    class Arguments(BaseModel):
        """Arguments for UpdateSparseDataset """
        input: UpdateSparseDatasetInput

    class Meta:
        """Meta class for UpdateSparseDataset """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment SparseStore on SparseStore {\n  id\n  key\n  bucket\n  path\n  spec\n  shape\n  layouts {\n    path\n    encoding\n    encodingVersion\n    indexedAxis\n    indexOrder\n    nnz\n    dtype\n    chunks\n    rangeReadable\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment SparseArray on SparseArray {\n  id\n  indexedAxis\n  indexedAxisName\n  path\n  store {\n    ...SparseStore\n    __typename\n  }\n  __typename\n}\n\nfragment SparseAxisReference on SparseAxisReference {\n  id\n  axis\n  references {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment SparseDataset on SparseDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  axisNames\n  shape\n  indexableAxes\n  arrays {\n    ...SparseArray\n    __typename\n  }\n  axisReferences {\n    ...SparseAxisReference\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nmutation UpdateSparseDataset($input: UpdateSparseDatasetInput!) {\n  updateSparseDataset(input: $input) {\n    ...SparseDataset\n    __typename\n  }\n}'

class DeleteSparseDatasetMutation(BaseModel):
    """No documentation found for this operation."""
    delete_sparse_dataset: ID = Field(alias='deleteSparseDataset')
    'Delete an existing sparse dataset'

    class Arguments(BaseModel):
        """Arguments for DeleteSparseDataset """
        input: DeleteSparseDatasetInput

    class Meta:
        """Meta class for DeleteSparseDataset """
        document = 'mutation DeleteSparseDataset($input: DeleteSparseDatasetInput!) {\n  deleteSparseDataset(input: $input)\n}'

class CreateTableDatasetMutation(BaseModel):
    """No documentation found for this operation."""
    create_table_dataset: TableDataset = Field(alias='createTableDataset')
    'Create a table dataset from a Parquet store. Its declared coordinate columns become the axes of a coordinate system it owns, which lets a localization table be placed in a scene; a table with no coordinate columns is a measurement table whose rows enumerate objects and whose lineage edge is UNMAPPABLE'

    class Arguments(BaseModel):
        """Arguments for CreateTableDataset """
        input: CreateTableDatasetInput

    class Meta:
        """Meta class for CreateTableDataset """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ParquetStore on ParquetStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment TableDataset on TableDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  store {\n    ...ParquetStore\n    __typename\n  }\n  columns {\n    id\n    order\n    name\n    dtype\n    role\n    axisType\n    unit\n    longName\n    references {\n      id\n      __typename\n    }\n    nodeReferences {\n      id\n      __typename\n    }\n    variesOver\n    bounds {\n      axis\n      side\n      __typename\n    }\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  axisNames\n  provenanceMetadata\n  visualizations {\n    __typename\n    id\n    name\n  }\n  __typename\n}\n\nmutation CreateTableDataset($input: CreateTableDatasetInput!) {\n  createTableDataset(input: $input) {\n    ...TableDataset\n    __typename\n  }\n}'

class CreateDerivedTableDatasetMutation(BaseModel):
    """No documentation found for this operation."""
    create_derived_table_dataset: TableDataset = Field(alias='createDerivedTableDataset')
    "Create a table dataset computed from other data: named by its primary source and `key`, filed with that source, placed through its derivation edges. The only way to make a derived table dataset; `createTableDataset` makes roots. A person's version (a mask corrected by hand) passes `judgedFrom` instead of `derivedFrom`; that needs `mikro_judge`"

    class Arguments(BaseModel):
        """Arguments for CreateDerivedTableDataset """
        input: CreateDerivedTableDatasetInput

    class Meta:
        """Meta class for CreateDerivedTableDataset """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ParquetStore on ParquetStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment TableDataset on TableDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  store {\n    ...ParquetStore\n    __typename\n  }\n  columns {\n    id\n    order\n    name\n    dtype\n    role\n    axisType\n    unit\n    longName\n    references {\n      id\n      __typename\n    }\n    nodeReferences {\n      id\n      __typename\n    }\n    variesOver\n    bounds {\n      axis\n      side\n      __typename\n    }\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  axisNames\n  provenanceMetadata\n  visualizations {\n    __typename\n    id\n    name\n  }\n  __typename\n}\n\nmutation CreateDerivedTableDataset($input: CreateDerivedTableDatasetInput!) {\n  createDerivedTableDataset(input: $input) {\n    ...TableDataset\n    __typename\n  }\n}'

class UpdateTableDatasetMutation(BaseModel):
    """No documentation found for this operation."""
    update_table_dataset: TableDataset = Field(alias='updateTableDataset')
    'Rename a table dataset or redescribe it -- the whole of what is editable. Its store, columns and coordinate system are fixed at creation; a recomputation is a new table'

    class Arguments(BaseModel):
        """Arguments for UpdateTableDataset """
        input: UpdateTableDatasetInput

    class Meta:
        """Meta class for UpdateTableDataset """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ParquetStore on ParquetStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment TableDataset on TableDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  store {\n    ...ParquetStore\n    __typename\n  }\n  columns {\n    id\n    order\n    name\n    dtype\n    role\n    axisType\n    unit\n    longName\n    references {\n      id\n      __typename\n    }\n    nodeReferences {\n      id\n      __typename\n    }\n    variesOver\n    bounds {\n      axis\n      side\n      __typename\n    }\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  axisNames\n  provenanceMetadata\n  visualizations {\n    __typename\n    id\n    name\n  }\n  __typename\n}\n\nmutation UpdateTableDataset($input: UpdateTableDatasetInput!) {\n  updateTableDataset(input: $input) {\n    ...TableDataset\n    __typename\n  }\n}'

class DeleteTableDatasetMutation(BaseModel):
    """No documentation found for this operation."""
    delete_table_dataset: ID = Field(alias='deleteTableDataset')
    'Delete an existing table dataset'

    class Arguments(BaseModel):
        """Arguments for DeleteTableDataset """
        input: DeleteTableDatasetInput

    class Meta:
        """Meta class for DeleteTableDataset """
        document = 'mutation DeleteTableDataset($input: DeleteTableDatasetInput!) {\n  deleteTableDataset(input: $input)\n}'

class CreateTransformationMutationCreateTransformationBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    model_config = ConfigDict(frozen=True)

class CreateTransformationMutationCreateTransformationBaseAffineTransformation(TransformationAffineTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseByDimensionTransformation(TransformationByDimensionTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseIdentityTransformation(TransformationIdentityTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseMapAxisTransformation(TransformationMapAxisTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseRotationTransformation(TransformationRotationTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseScaleTransformation(TransformationScaleTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseSequenceTransformation(TransformationSequenceTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseTranslationTransformation(TransformationTranslationTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseUnmappableTransformation(TransformationUnmappableTransformation, CreateTransformationMutationCreateTransformationBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class CreateTransformationMutationCreateTransformationBaseCatchAll(TransformationCatch, CreateTransformationMutationCreateTransformationBase, BaseModel):
    """Catch all class for CreateTransformationMutationCreateTransformationBase"""
    typename: str = Field(alias='__typename', exclude=True)

class CreateTransformationMutation(BaseModel):
    """No documentation found for this operation."""
    create_transformation: Annotated[CreateTransformationMutationCreateTransformationBaseAffineTransformation | CreateTransformationMutationCreateTransformationBaseByDimensionTransformation | CreateTransformationMutationCreateTransformationBaseIdentityTransformation | CreateTransformationMutationCreateTransformationBaseMapAxisTransformation | CreateTransformationMutationCreateTransformationBaseRotationTransformation | CreateTransformationMutationCreateTransformationBaseScaleTransformation | CreateTransformationMutationCreateTransformationBaseSequenceTransformation | CreateTransformationMutationCreateTransformationBaseTranslationTransformation | CreateTransformationMutationCreateTransformationBaseUnmappableTransformation, Field(discriminator='typename')] | CreateTransformationMutationCreateTransformationBaseCatchAll = Field(alias='createTransformation')
    'Create one edge of the coordinate graph, mapping an input coordinate system to an output one. This is where registration lives'

    class Arguments(BaseModel):
        """Arguments for CreateTransformation """
        input: CreateTransformationInput

    class Meta:
        """Meta class for CreateTransformation """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nmutation CreateTransformation($input: CreateTransformationInput!) {\n  createTransformation(input: $input) {\n    ...Transformation\n    __typename\n  }\n}'

class UpdateTransformationMutationUpdateTransformationBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    model_config = ConfigDict(frozen=True)

class UpdateTransformationMutationUpdateTransformationBaseAffineTransformation(TransformationAffineTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseByDimensionTransformation(TransformationByDimensionTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseIdentityTransformation(TransformationIdentityTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseMapAxisTransformation(TransformationMapAxisTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseRotationTransformation(TransformationRotationTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseScaleTransformation(TransformationScaleTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseSequenceTransformation(TransformationSequenceTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseTranslationTransformation(TransformationTranslationTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseUnmappableTransformation(TransformationUnmappableTransformation, UpdateTransformationMutationUpdateTransformationBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class UpdateTransformationMutationUpdateTransformationBaseCatchAll(TransformationCatch, UpdateTransformationMutationUpdateTransformationBase, BaseModel):
    """Catch all class for UpdateTransformationMutationUpdateTransformationBase"""
    typename: str = Field(alias='__typename', exclude=True)

class UpdateTransformationMutation(BaseModel):
    """No documentation found for this operation."""
    update_transformation: Annotated[UpdateTransformationMutationUpdateTransformationBaseAffineTransformation | UpdateTransformationMutationUpdateTransformationBaseByDimensionTransformation | UpdateTransformationMutationUpdateTransformationBaseIdentityTransformation | UpdateTransformationMutationUpdateTransformationBaseMapAxisTransformation | UpdateTransformationMutationUpdateTransformationBaseRotationTransformation | UpdateTransformationMutationUpdateTransformationBaseScaleTransformation | UpdateTransformationMutationUpdateTransformationBaseSequenceTransformation | UpdateTransformationMutationUpdateTransformationBaseTranslationTransformation | UpdateTransformationMutationUpdateTransformationBaseUnmappableTransformation, Field(discriminator='typename')] | UpdateTransformationMutationUpdateTransformationBaseCatchAll = Field(alias='updateTransformation')
    "Refine a transformation's parameters, bumping its version"

    class Arguments(BaseModel):
        """Arguments for UpdateTransformation """
        input: UpdateTransformationInput

    class Meta:
        """Meta class for UpdateTransformation """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nmutation UpdateTransformation($input: UpdateTransformationInput!) {\n  updateTransformation(input: $input) {\n    ...Transformation\n    __typename\n  }\n}'

class DeleteTransformationMutation(BaseModel):
    """No documentation found for this operation."""
    delete_transformation: ID = Field(alias='deleteTransformation')
    'Delete an existing transformation'

    class Arguments(BaseModel):
        """Arguments for DeleteTransformation """
        input: DeleteTransformationInput

    class Meta:
        """Meta class for DeleteTransformation """
        document = 'mutation DeleteTransformation($input: DeleteTransformationInput!) {\n  deleteTransformation(input: $input)\n}'

class ExportLineageMutation(BaseModel):
    """No documentation found for this operation."""
    export_lineage: LineageExport = Field(alias='exportLineage')
    "Sign the lineage of some roots with this instance's key and log it: a manifest of every node by digest, in a DSSE envelope. Refused while any node's bytes are not hashed or a digest is not final. A signed claim that this instance recorded this, not a backup"

    class Arguments(BaseModel):
        """Arguments for ExportLineage """
        input: ExportLineageInput

    class Meta:
        """Meta class for ExportLineage """
        document = 'fragment LineageExport on LineageExport {\n  id\n  sequence\n  digest\n  previous\n  roots\n  nodeCount\n  keyid\n  envelope\n  keys\n  createdAt\n  __typename\n}\n\nmutation ExportLineage($input: ExportLineageInput!) {\n  exportLineage(input: $input) {\n    ...LineageExport\n    __typename\n  }\n}'

class TrustHubMutation(BaseModel):
    """No documentation found for this operation."""
    trust_hub: TrustedHub = Field(alias='trustHub')
    "Believe a hub: pin the keys its instances sign lineage with, replacing those pinned before. Get them from the hub itself; a bundle's own keys prove nothing"

    class Arguments(BaseModel):
        """Arguments for TrustHub """
        input: TrustHubInput

    class Meta:
        """Meta class for TrustHub """
        document = 'fragment TrustedHub on TrustedHub {\n  id\n  hub\n  name\n  keys\n  createdAt\n  __typename\n}\n\nmutation TrustHub($input: TrustHubInput!) {\n  trustHub(input: $input) {\n    ...TrustedHub\n    __typename\n  }\n}'

class UntrustHubMutation(BaseModel):
    """No documentation found for this operation."""
    untrust_hub: ID = Field(alias='untrustHub')
    'Stop believing a hub'

    class Arguments(BaseModel):
        """Arguments for UntrustHub """
        id: ID

    class Meta:
        """Meta class for UntrustHub """
        document = 'mutation UntrustHub($id: ID!) {\n  untrustHub(id: $id)\n}'

class CommitImportMutation(BaseModel):
    """No documentation found for this operation."""
    commit_import: ImportReport = Field(alias='commitImport')
    'Take in a signed bundle: check it against the trusted hubs, then make each node this organization does not hold from the stores uploaded for it, attached to what it was made from. A node already held by its bytes is attached to, never made twice. A node made must come out with the digest that was signed, or nothing is imported. For now only single-level array datasets are made; the rest is reported as skipped'

    class Arguments(BaseModel):
        """Arguments for CommitImport """
        input: CommitImportInput

    class Meta:
        """Meta class for CommitImport """
        document = 'fragment ImportReport on ImportReport {\n  bundle {\n    id\n    digest\n    keyid\n    createdAt\n    __typename\n  }\n  entries {\n    digest\n    outcome\n    node\n    name\n    reason\n    __typename\n  }\n  __typename\n}\n\nmutation CommitImport($input: CommitImportInput!) {\n  commitImport(input: $input) {\n    ...ImportReport\n    __typename\n  }\n}'

class GetAnchorStatesQuery(BaseModel):
    """ The anchors of a container (`filters: {dataset: {exact: id}}`) with their instrument state."""
    coordinate_anchors: tuple[AnchorState, ...] = Field(alias='coordinateAnchors')
    'List coordinate anchors (the hubs pinning metadata spokes to coordinates of an array, table or sparse dataset)'

    class Arguments(BaseModel):
        """Arguments for GetAnchorStates """
        filters: CoordinateAnchorFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for GetAnchorStates """
        document = 'fragment ElementConfig on ElementConfig {\n  wavelength\n  power\n  intensity\n  repetitionRate\n  pulseWidth\n  pulseDelay\n  band {\n    min\n    max\n    __typename\n  }\n  transmission\n  mode\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  gate {\n    delay\n    width\n    __typename\n  }\n  deadTime\n  timeResolution\n  zoom\n  dwellTime\n  averaging\n  bidirectional\n  focus\n  correctionCollar\n  iris\n  diameter\n  innerDiameter\n  angle\n  period\n  phase\n  frequency\n  position {\n    x\n    y\n    z\n    __typename\n  }\n  temperature\n  humidity\n  co2\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment Nominal on Nominal {\n  wavelength\n  bandwidth\n  tunable {\n    min\n    max\n    __typename\n  }\n  lampType\n  focalLength\n  numericalAperture\n  magnification\n  designTubeLength\n  immersion\n  workingDistance\n  bands {\n    min\n    max\n    __typename\n  }\n  reflects\n  pixelSize\n  width\n  height\n  retardance\n  vortexCharge\n  lineSpacing\n  freeSpectralRange\n  elements\n  modes\n  __typename\n}\n\nfragment DeviceState on DeviceState {\n  label\n  kind\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment ElementState on ElementState {\n  element\n  kind\n  engaged\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  on\n  power\n  wavelength\n  repetitionRate\n  intensity\n  open\n  transmission\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  correctionCollar\n  iris\n  focalLength\n  transmittance\n  tiltX\n  tiltY\n  rFraction\n  diameter\n  angle\n  retardance\n  __typename\n}\n\nfragment MrPulseTrain on MrPulseTrain {\n  averages\n  steadyState\n  without\n  steps {\n    __typename\n    kind\n    at\n    duration\n    component\n    inferred\n    ... on MrPrepareStep {\n      preparation\n      flipAngle\n    }\n    ... on MrExciteStep {\n      flipAngle\n      variableFlipAngle\n      thickness\n    }\n    ... on MrRefocusStep {\n      flipAngle\n    }\n    ... on MrDiffuseStep {\n      gradientDuration\n      gradientSeparation\n    }\n    ... on MrReadStep {\n      trajectory\n      pixelBandwidth\n      echoTrainLength\n      partialFourier\n      partialFourierFraction\n    }\n    ... on MrSpoilStep {\n      spoiling\n    }\n  }\n  __typename\n}\n\nfragment PathPiece on LightPathElement {\n  id\n  kind\n  subkind\n  label\n  behaviour\n  customKind\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  nominal {\n    ...Nominal\n    __typename\n  }\n  config {\n    ...ElementConfig\n    __typename\n  }\n  __typename\n}\n\nfragment CtState on CtStateGraph {\n  tubeVoltage\n  tubeCurrent\n  exposureTime\n  exposure\n  acquisition\n  pitch\n  gantryTilt\n  sliceThickness\n  convolutionKernel\n  focalSpot\n  sourceToDetector\n  sourceToIsocenter\n  projections\n  doseIndex\n  contrastAgent\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment EmState on EmStateGraph {\n  mode\n  accelerationVoltage\n  stageBias\n  beamCurrent\n  convergenceAngle\n  defocus\n  magnification\n  cameraLength\n  workingDistance\n  dose\n  doseRate\n  dwellTime\n  exposureTime\n  frames\n  chamberPressure\n  temperature\n  stage {\n    x\n    y\n    z\n    tilt\n    secondTilt\n    rotation\n    __typename\n  }\n  detection {\n    signal\n    component\n    innerAngle\n    outerAngle\n    counting\n    __typename\n  }\n  energyWindow {\n    component\n    loss\n    width\n    __typename\n  }\n  removal {\n    method\n    thickness\n    component\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment Imaging on Imaging {\n  detector\n  magnification {\n    value\n    source\n    missing\n    __typename\n  }\n  pixelAtSample {\n    value\n    source\n    missing\n    __typename\n  }\n  numericalAperture {\n    value\n    source\n    missing\n    __typename\n  }\n  resolution {\n    value\n    source\n    missing\n    __typename\n  }\n  scanMagnification {\n    value\n    source\n    missing\n    __typename\n  }\n  contradicts\n  __typename\n}\n\nfragment LightPath on LightPath {\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  elements {\n    ...PathPiece\n    slot\n    slots {\n      name\n      holds {\n        ...PathPiece\n        __typename\n      }\n      __typename\n    }\n    empty\n    active {\n      ...PathPiece\n      __typename\n    }\n    holds {\n      ...PathPiece\n      __typename\n    }\n    __typename\n  }\n  edges {\n    source\n    target\n    roles\n    photons\n    via\n    distance\n    focused\n    medium\n    field\n    thickness\n    incidence\n    __typename\n  }\n  stated {\n    kind\n    trust\n    basis\n    detector\n    x\n    y\n    pinhole\n    airy\n    wavelength\n    __typename\n  }\n  __typename\n}\n\nfragment MicroscopeState on OptikitStateGraph {\n  instrument\n  elements {\n    ...ElementState\n    __typename\n  }\n  beams {\n    edge\n    wavelength\n    power\n    polarization\n    __typename\n  }\n  stage {\n    x\n    y\n    z\n    __typename\n  }\n  focus\n  temperature\n  humidity\n  co2\n  scan {\n    dwellTime\n    zoom\n    averaging\n    bidirectional\n    __typename\n  }\n  channel {\n    excitation\n    emission\n    detection {\n      min\n      max\n      __typename\n    }\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment MrState on MrStateGraph {\n  fieldStrength\n  imagingFrequency\n  nucleus\n  pulseTrain {\n    ...MrPulseTrain\n    __typename\n  }\n  sequence\n  sequenceName\n  acquisition\n  repetitionTime\n  echoTime\n  inversionTime\n  flipAngle\n  phaseEncoding {\n    axis\n    reversed\n    __typename\n  }\n  sliceEncoding {\n    axis\n    reversed\n    __typename\n  }\n  totalReadoutTime\n  inPlaneAcceleration\n  multibandFactor\n  diffusion {\n    bValue\n    direction\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment RigState on RigStateGraph {\n  mode\n  holdingPotential\n  holdingCurrent\n  seriesResistance\n  membraneCapacitance\n  temperature\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment AnchorState on CoordinateAnchor {\n  id\n  coordinates\n  microscope {\n    state {\n      ...MicroscopeState\n      __typename\n    }\n    lightPath {\n      ...LightPath\n      __typename\n    }\n    imaging {\n      ...Imaging\n      __typename\n    }\n    __typename\n  }\n  rig {\n    state {\n      ...RigState\n      __typename\n    }\n    __typename\n  }\n  mr {\n    state {\n      ...MrState\n      __typename\n    }\n    __typename\n  }\n  ct {\n    state {\n      ...CtState\n      __typename\n    }\n    __typename\n  }\n  em {\n    wavelength\n    state {\n      ...EmState\n      __typename\n    }\n    __typename\n  }\n  acquisitionMetadata {\n    metadata\n    __typename\n  }\n  acquisitionWindow {\n    start\n    end\n    __typename\n  }\n  channelLabel {\n    label\n    __typename\n  }\n  positionLabel {\n    label\n    __typename\n  }\n  __typename\n}\n\nquery GetAnchorStates($filters: CoordinateAnchorFilter, $pagination: OffsetPaginationInput) {\n  coordinateAnchors(filters: $filters, pagination: $pagination) {\n    ...AnchorState\n    __typename\n  }\n}'

class GetLensAnchorStatesQueryLensBase(BaseModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    id: ID
    active_anchors: tuple[AnchorState, ...] = Field(alias='activeAnchors')
    "The coordinate anchors inside this selection: an anchor global along an axis, or pinned inside the lens' range on it. Empty for a container kind that carries no anchors (meshes, networks, annotation collections)"
    model_config = ConfigDict(frozen=True)

class GetLensAnchorStatesQueryLensBaseAnnotationLens(GetLensAnchorStatesQueryLensBase, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class GetLensAnchorStatesQueryLensBaseArrayLens(GetLensAnchorStatesQueryLensBase, Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class GetLensAnchorStatesQueryLensBaseFixtureLens(GetLensAnchorStatesQueryLensBase, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class GetLensAnchorStatesQueryLensBaseMeshLens(GetLensAnchorStatesQueryLensBase, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class GetLensAnchorStatesQueryLensBaseNetworkLens(GetLensAnchorStatesQueryLensBase, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class GetLensAnchorStatesQueryLensBaseSparseLens(GetLensAnchorStatesQueryLensBase, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class GetLensAnchorStatesQueryLensBaseTableLens(GetLensAnchorStatesQueryLensBase, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class GetLensAnchorStatesQueryLensBaseCatchAll(GetLensAnchorStatesQueryLensBase, BaseModel):
    """Catch all class for GetLensAnchorStatesQueryLensBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetLensAnchorStatesQuery(BaseModel):
    """ The anchors inside a lens' selection: global ones and those pinned within it."""
    lens: Annotated[GetLensAnchorStatesQueryLensBaseAnnotationLens | GetLensAnchorStatesQueryLensBaseArrayLens | GetLensAnchorStatesQueryLensBaseFixtureLens | GetLensAnchorStatesQueryLensBaseMeshLens | GetLensAnchorStatesQueryLensBaseNetworkLens | GetLensAnchorStatesQueryLensBaseSparseLens | GetLensAnchorStatesQueryLensBaseTableLens, Field(discriminator='typename')] | GetLensAnchorStatesQueryLensBaseCatchAll
    'Get a single lens of any kind by ID'

    class Arguments(BaseModel):
        """Arguments for GetLensAnchorStates """
        lens: ID
        within: list[WindowInput] | None = Field(default=None)

    class Meta:
        """Meta class for GetLensAnchorStates """
        document = 'fragment ElementConfig on ElementConfig {\n  wavelength\n  power\n  intensity\n  repetitionRate\n  pulseWidth\n  pulseDelay\n  band {\n    min\n    max\n    __typename\n  }\n  transmission\n  mode\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  gate {\n    delay\n    width\n    __typename\n  }\n  deadTime\n  timeResolution\n  zoom\n  dwellTime\n  averaging\n  bidirectional\n  focus\n  correctionCollar\n  iris\n  diameter\n  innerDiameter\n  angle\n  period\n  phase\n  frequency\n  position {\n    x\n    y\n    z\n    __typename\n  }\n  temperature\n  humidity\n  co2\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment Nominal on Nominal {\n  wavelength\n  bandwidth\n  tunable {\n    min\n    max\n    __typename\n  }\n  lampType\n  focalLength\n  numericalAperture\n  magnification\n  designTubeLength\n  immersion\n  workingDistance\n  bands {\n    min\n    max\n    __typename\n  }\n  reflects\n  pixelSize\n  width\n  height\n  retardance\n  vortexCharge\n  lineSpacing\n  freeSpectralRange\n  elements\n  modes\n  __typename\n}\n\nfragment DeviceState on DeviceState {\n  label\n  kind\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment ElementState on ElementState {\n  element\n  kind\n  engaged\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  on\n  power\n  wavelength\n  repetitionRate\n  intensity\n  open\n  transmission\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  correctionCollar\n  iris\n  focalLength\n  transmittance\n  tiltX\n  tiltY\n  rFraction\n  diameter\n  angle\n  retardance\n  __typename\n}\n\nfragment MrPulseTrain on MrPulseTrain {\n  averages\n  steadyState\n  without\n  steps {\n    __typename\n    kind\n    at\n    duration\n    component\n    inferred\n    ... on MrPrepareStep {\n      preparation\n      flipAngle\n    }\n    ... on MrExciteStep {\n      flipAngle\n      variableFlipAngle\n      thickness\n    }\n    ... on MrRefocusStep {\n      flipAngle\n    }\n    ... on MrDiffuseStep {\n      gradientDuration\n      gradientSeparation\n    }\n    ... on MrReadStep {\n      trajectory\n      pixelBandwidth\n      echoTrainLength\n      partialFourier\n      partialFourierFraction\n    }\n    ... on MrSpoilStep {\n      spoiling\n    }\n  }\n  __typename\n}\n\nfragment PathPiece on LightPathElement {\n  id\n  kind\n  subkind\n  label\n  behaviour\n  customKind\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  nominal {\n    ...Nominal\n    __typename\n  }\n  config {\n    ...ElementConfig\n    __typename\n  }\n  __typename\n}\n\nfragment CtState on CtStateGraph {\n  tubeVoltage\n  tubeCurrent\n  exposureTime\n  exposure\n  acquisition\n  pitch\n  gantryTilt\n  sliceThickness\n  convolutionKernel\n  focalSpot\n  sourceToDetector\n  sourceToIsocenter\n  projections\n  doseIndex\n  contrastAgent\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment EmState on EmStateGraph {\n  mode\n  accelerationVoltage\n  stageBias\n  beamCurrent\n  convergenceAngle\n  defocus\n  magnification\n  cameraLength\n  workingDistance\n  dose\n  doseRate\n  dwellTime\n  exposureTime\n  frames\n  chamberPressure\n  temperature\n  stage {\n    x\n    y\n    z\n    tilt\n    secondTilt\n    rotation\n    __typename\n  }\n  detection {\n    signal\n    component\n    innerAngle\n    outerAngle\n    counting\n    __typename\n  }\n  energyWindow {\n    component\n    loss\n    width\n    __typename\n  }\n  removal {\n    method\n    thickness\n    component\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment Imaging on Imaging {\n  detector\n  magnification {\n    value\n    source\n    missing\n    __typename\n  }\n  pixelAtSample {\n    value\n    source\n    missing\n    __typename\n  }\n  numericalAperture {\n    value\n    source\n    missing\n    __typename\n  }\n  resolution {\n    value\n    source\n    missing\n    __typename\n  }\n  scanMagnification {\n    value\n    source\n    missing\n    __typename\n  }\n  contradicts\n  __typename\n}\n\nfragment LightPath on LightPath {\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  elements {\n    ...PathPiece\n    slot\n    slots {\n      name\n      holds {\n        ...PathPiece\n        __typename\n      }\n      __typename\n    }\n    empty\n    active {\n      ...PathPiece\n      __typename\n    }\n    holds {\n      ...PathPiece\n      __typename\n    }\n    __typename\n  }\n  edges {\n    source\n    target\n    roles\n    photons\n    via\n    distance\n    focused\n    medium\n    field\n    thickness\n    incidence\n    __typename\n  }\n  stated {\n    kind\n    trust\n    basis\n    detector\n    x\n    y\n    pinhole\n    airy\n    wavelength\n    __typename\n  }\n  __typename\n}\n\nfragment MicroscopeState on OptikitStateGraph {\n  instrument\n  elements {\n    ...ElementState\n    __typename\n  }\n  beams {\n    edge\n    wavelength\n    power\n    polarization\n    __typename\n  }\n  stage {\n    x\n    y\n    z\n    __typename\n  }\n  focus\n  temperature\n  humidity\n  co2\n  scan {\n    dwellTime\n    zoom\n    averaging\n    bidirectional\n    __typename\n  }\n  channel {\n    excitation\n    emission\n    detection {\n      min\n      max\n      __typename\n    }\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment MrState on MrStateGraph {\n  fieldStrength\n  imagingFrequency\n  nucleus\n  pulseTrain {\n    ...MrPulseTrain\n    __typename\n  }\n  sequence\n  sequenceName\n  acquisition\n  repetitionTime\n  echoTime\n  inversionTime\n  flipAngle\n  phaseEncoding {\n    axis\n    reversed\n    __typename\n  }\n  sliceEncoding {\n    axis\n    reversed\n    __typename\n  }\n  totalReadoutTime\n  inPlaneAcceleration\n  multibandFactor\n  diffusion {\n    bValue\n    direction\n    __typename\n  }\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment RigState on RigStateGraph {\n  mode\n  holdingPotential\n  holdingCurrent\n  seriesResistance\n  membraneCapacitance\n  temperature\n  devices {\n    ...DeviceState\n    __typename\n  }\n  __typename\n}\n\nfragment AnchorState on CoordinateAnchor {\n  id\n  coordinates\n  microscope {\n    state {\n      ...MicroscopeState\n      __typename\n    }\n    lightPath {\n      ...LightPath\n      __typename\n    }\n    imaging {\n      ...Imaging\n      __typename\n    }\n    __typename\n  }\n  rig {\n    state {\n      ...RigState\n      __typename\n    }\n    __typename\n  }\n  mr {\n    state {\n      ...MrState\n      __typename\n    }\n    __typename\n  }\n  ct {\n    state {\n      ...CtState\n      __typename\n    }\n    __typename\n  }\n  em {\n    wavelength\n    state {\n      ...EmState\n      __typename\n    }\n    __typename\n  }\n  acquisitionMetadata {\n    metadata\n    __typename\n  }\n  acquisitionWindow {\n    start\n    end\n    __typename\n  }\n  channelLabel {\n    label\n    __typename\n  }\n  positionLabel {\n    label\n    __typename\n  }\n  __typename\n}\n\nquery GetLensAnchorStates($lens: ID!, $within: [WindowInput!]) {\n  lens(id: $lens) {\n    id\n    activeAnchors(within: $within) {\n      ...AnchorState\n      __typename\n    }\n    __typename\n  }\n}'

class GetAnimationQuery(BaseModel):
    """No documentation found for this operation."""
    animation: Animation
    'Get a single animation by ID'

    class Arguments(BaseModel):
        """Arguments for GetAnimation """
        id: ID

    class Meta:
        """Meta class for GetAnimation """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CameraState on CameraState {\n  position\n  crossSectionOrientation\n  crossSectionScale\n  projectionOrientation\n  projectionScale\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment AnimationWaypoint on AnimationWaypoint {\n  id\n  order\n  name\n  durationMs\n  easing\n  camera {\n    ...CameraState\n    __typename\n  }\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nfragment Animation on Animation {\n  descriptors\n  id\n  name\n  description\n  scene {\n    ...Scene\n    __typename\n  }\n  waypoints {\n    ...AnimationWaypoint\n    __typename\n  }\n  __typename\n}\n\nquery GetAnimation($id: ID!) {\n  animation(id: $id) {\n    ...Animation\n    __typename\n  }\n}'

class GetAnimationsQuery(BaseModel):
    """No documentation found for this operation."""
    animations: tuple[Animation, ...]
    'List animations (named camera tours through a scene)'

    class Arguments(BaseModel):
        """Arguments for GetAnimations """
        filters: AnimationFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for GetAnimations """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CameraState on CameraState {\n  position\n  crossSectionOrientation\n  crossSectionScale\n  projectionOrientation\n  projectionScale\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment AnimationWaypoint on AnimationWaypoint {\n  id\n  order\n  name\n  durationMs\n  easing\n  camera {\n    ...CameraState\n    __typename\n  }\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nfragment Animation on Animation {\n  descriptors\n  id\n  name\n  description\n  scene {\n    ...Scene\n    __typename\n  }\n  waypoints {\n    ...AnimationWaypoint\n    __typename\n  }\n  __typename\n}\n\nquery GetAnimations($filters: AnimationFilter, $pagination: OffsetPaginationInput) {\n  animations(filters: $filters, pagination: $pagination) {\n    ...Animation\n    __typename\n  }\n}'

class SearchAnimationsQueryOptions(BaseModel):
    """A named camera tour of a scene: the poses a viewer pans through, in order. A view artifact -- it cascades with the scene, no placement walk crosses it, and refining a registration moves the data but never the camera"""
    __identifier__: ClassVar[Literal['@mikro/animation']] = '@mikro/animation'
    typename: Literal['Animation'] = Field(alias='__typename', default='Animation', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchAnimationsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchAnimationsQueryOptions, ...]
    'List animations (named camera tours through a scene)'

    class Arguments(BaseModel):
        """Arguments for SearchAnimations """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchAnimations """
        document = 'query SearchAnimations($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: animations(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class GetAnnotationQuery(BaseModel):
    """No documentation found for this operation."""
    annotation: Annotation
    'Get a single annotation by ID (or by the UUID that was its ID before shapes got integer ids)'

    class Arguments(BaseModel):
        """Arguments for GetAnnotation """
        id: ID

    class Meta:
        """Meta class for GetAnnotation """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Annotation on Annotation {\n  descriptors\n  id\n  index\n  name\n  kind\n  vectors\n  coordinates {\n    name\n    value\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  intrinsicBbox {\n    min\n    max\n    __typename\n  }\n  strokeColor\n  fillColor\n  strokeWidth\n  filled\n  sourceIds\n  origin\n  judgedOn {\n    id\n    __typename\n  }\n  collection {\n    ...AnnotationCollectionRef\n    __typename\n  }\n  __typename\n}\n\nquery GetAnnotation($id: ID!) {\n  annotation(id: $id) {\n    ...Annotation\n    __typename\n  }\n}'

class GetAnnotationLineageQueryAnnotation(AnnotationTrait, BaseModel):
    """A human-drawn shape in an annotation collection's coordinate system. It belongs to the collection, not to a scene: delete the scene and the annotation survives"""
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    id: ID
    derived_from: tuple[AnnotationSource, ...] = Field(alias='derivedFrom')
    "The shapes this one was made from, and how, in the order its creator named them: the other end of `derivedAnnotations`. Empty for a shape drawn from nothing. Shape to shape only -- what *data* a shape was computed from is its collection's `derivedFrom`, and what was computed from it is `derivedResidents`"
    derived_annotations: tuple[Annotation, ...] = Field(alias='derivedAnnotations')
    'The shapes made from this one -- refined, converted, split out of it or merged from it -- oldest first, in any collection. How each was made is on its own `derivedFrom`. Shapes, never containers: data computed from this shape is `derivedResidents`'
    model_config = ConfigDict(frozen=True)

class GetAnnotationLineageQuery(BaseModel):
    """ A shape's own lineage: the shapes it was made from (and how), and the shapes made from it."""
    annotation: GetAnnotationLineageQueryAnnotation
    'Get a single annotation by ID (or by the UUID that was its ID before shapes got integer ids)'

    class Arguments(BaseModel):
        """Arguments for GetAnnotationLineage """
        id: ID

    class Meta:
        """Meta class for GetAnnotationLineage """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Annotation on Annotation {\n  descriptors\n  id\n  index\n  name\n  kind\n  vectors\n  coordinates {\n    name\n    value\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  intrinsicBbox {\n    min\n    max\n    __typename\n  }\n  strokeColor\n  fillColor\n  strokeWidth\n  filled\n  sourceIds\n  origin\n  judgedOn {\n    id\n    __typename\n  }\n  collection {\n    ...AnnotationCollectionRef\n    __typename\n  }\n  __typename\n}\n\nfragment AnnotationSource on AnnotationSource {\n  id\n  relation\n  lens {\n    id\n    __typename\n  }\n  reason\n  createdAt\n  source {\n    id\n    name\n    kind\n    __typename\n  }\n  child {\n    id\n    name\n    kind\n    __typename\n  }\n  __typename\n}\n\nquery GetAnnotationLineage($id: ID!) {\n  annotation(id: $id) {\n    id\n    derivedFrom {\n      ...AnnotationSource\n      __typename\n    }\n    derivedAnnotations {\n      ...Annotation\n      __typename\n    }\n    __typename\n  }\n}'

class GetAnnotationPlacementQueryAnnotation(AnnotationTrait, BaseModel):
    """A human-drawn shape in an annotation collection's coordinate system. It belongs to the collection, not to a scene: delete the scene and the annotation survives"""
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    placement_on: LensPlacement | None = Field(default=None, alias='placementOn')
    "Where this annotation's vertices land on a lens: the route from its drawing space into the lens' space, composed. The one destination a client names, so the server can answer it -- what every app placing a traced path on an image used to walk itself. Null when the two never meet"
    model_config = ConfigDict(frozen=True)

class GetAnnotationPlacementQuery(BaseModel):
    """No documentation found for this operation."""
    annotation: GetAnnotationPlacementQueryAnnotation
    'Get a single annotation by ID (or by the UUID that was its ID before shapes got integer ids)'

    class Arguments(BaseModel):
        """Arguments for GetAnnotationPlacement """
        annotation: ID
        lens: ID

    class Meta:
        """Meta class for GetAnnotationPlacement """
        document = 'fragment LensPlacement on LensPlacement {\n  columns\n  validity\n  problem\n  affine {\n    matrix\n    inputAxes\n    outputAxes\n    __typename\n  }\n  path {\n    inverted\n    transformation {\n      id\n      kind\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nquery GetAnnotationPlacement($annotation: ID!, $lens: ID!) {\n  annotation(id: $annotation) {\n    placementOn(lens: $lens) {\n      ...LensPlacement\n      __typename\n    }\n    __typename\n  }\n}'

class GetPlacedAnnotationsQueryAnnotations(Annotation, BaseModel):
    """A human-drawn shape in an annotation collection's coordinate system. It belongs to the collection, not to a scene: delete the scene and the annotation survives"""
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    placement_on: LensPlacement | None = Field(default=None, alias='placementOn')
    "Where this annotation's vertices land on a lens: the route from its drawing space into the lens' space, composed. The one destination a client names, so the server can answer it -- what every app placing a traced path on an image used to walk itself. Null when the two never meet"
    model_config = ConfigDict(frozen=True)

class GetPlacedAnnotationsQuery(BaseModel):
    """ Listed and placed in one request, so the server builds the world's graph once."""
    annotations: tuple[GetPlacedAnnotationsQueryAnnotations, ...]
    "List annotations (human-drawn shapes, each in its collection's coordinate system)"

    class Arguments(BaseModel):
        """Arguments for GetPlacedAnnotations """
        lens: ID
        filters: AnnotationFilter | None = Field(default=None)

    class Meta:
        """Meta class for GetPlacedAnnotations """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Annotation on Annotation {\n  descriptors\n  id\n  index\n  name\n  kind\n  vectors\n  coordinates {\n    name\n    value\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  intrinsicBbox {\n    min\n    max\n    __typename\n  }\n  strokeColor\n  fillColor\n  strokeWidth\n  filled\n  sourceIds\n  origin\n  judgedOn {\n    id\n    __typename\n  }\n  collection {\n    ...AnnotationCollectionRef\n    __typename\n  }\n  __typename\n}\n\nfragment LensPlacement on LensPlacement {\n  columns\n  validity\n  problem\n  affine {\n    matrix\n    inputAxes\n    outputAxes\n    __typename\n  }\n  path {\n    inverted\n    transformation {\n      id\n      kind\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nquery GetPlacedAnnotations($lens: ID!, $filters: AnnotationFilter) {\n  annotations(filters: $filters) {\n    ...Annotation\n    placementOn(lens: $lens) {\n      ...LensPlacement\n      __typename\n    }\n    __typename\n  }\n}'

class GetAnnotationsQuery(BaseModel):
    """No documentation found for this operation."""
    annotations: tuple[Annotation, ...]
    "List annotations (human-drawn shapes, each in its collection's coordinate system)"

    class Arguments(BaseModel):
        """Arguments for GetAnnotations """
        filters: AnnotationFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for GetAnnotations """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Annotation on Annotation {\n  descriptors\n  id\n  index\n  name\n  kind\n  vectors\n  coordinates {\n    name\n    value\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  intrinsicBbox {\n    min\n    max\n    __typename\n  }\n  strokeColor\n  fillColor\n  strokeWidth\n  filled\n  sourceIds\n  origin\n  judgedOn {\n    id\n    __typename\n  }\n  collection {\n    ...AnnotationCollectionRef\n    __typename\n  }\n  __typename\n}\n\nquery GetAnnotations($filters: AnnotationFilter, $pagination: OffsetPaginationInput) {\n  annotations(filters: $filters, pagination: $pagination) {\n    ...Annotation\n    __typename\n  }\n}'

class GetAnnotationCollectionQuery(BaseModel):
    """No documentation found for this operation."""
    annotation_collection: AnnotationCollection = Field(alias='annotationCollection')
    'Get a single annotation collection by ID'

    class Arguments(BaseModel):
        """Arguments for GetAnnotationCollection """
        id: ID

    class Meta:
        """Meta class for GetAnnotationCollection """
        document = 'fragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}\n\nfragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment Annotation on Annotation {\n  descriptors\n  id\n  index\n  name\n  kind\n  vectors\n  coordinates {\n    name\n    value\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  intrinsicBbox {\n    min\n    max\n    __typename\n  }\n  strokeColor\n  fillColor\n  strokeWidth\n  filled\n  sourceIds\n  origin\n  judgedOn {\n    id\n    __typename\n  }\n  collection {\n    ...AnnotationCollectionRef\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment AnnotationCollection on AnnotationCollection {\n  key\n  descriptors\n  id\n  name\n  description\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  annotations {\n    ...Annotation\n    __typename\n  }\n  __typename\n}\n\nquery GetAnnotationCollection($id: ID!) {\n  annotationCollection(id: $id) {\n    ...AnnotationCollection\n    __typename\n  }\n}'

class GetAnnotationCollectionsQuery(BaseModel):
    """No documentation found for this operation."""
    annotation_collections: tuple[AnnotationCollection, ...] = Field(alias='annotationCollections')
    'List annotation collections (named sets of human-drawn shapes, each owning the coordinate system they are drawn in)'

    class Arguments(BaseModel):
        """Arguments for GetAnnotationCollections """
        filters: AnnotationCollectionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for GetAnnotationCollections """
        document = 'fragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}\n\nfragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment Annotation on Annotation {\n  descriptors\n  id\n  index\n  name\n  kind\n  vectors\n  coordinates {\n    name\n    value\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  intrinsicBbox {\n    min\n    max\n    __typename\n  }\n  strokeColor\n  fillColor\n  strokeWidth\n  filled\n  sourceIds\n  origin\n  judgedOn {\n    id\n    __typename\n  }\n  collection {\n    ...AnnotationCollectionRef\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment AnnotationCollection on AnnotationCollection {\n  key\n  descriptors\n  id\n  name\n  description\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  annotations {\n    ...Annotation\n    __typename\n  }\n  __typename\n}\n\nquery GetAnnotationCollections($filters: AnnotationCollectionFilter, $pagination: OffsetPaginationInput) {\n  annotationCollections(filters: $filters, pagination: $pagination) {\n    ...AnnotationCollection\n    __typename\n  }\n}'

class SearchAnnotationCollectionsQueryOptions(BaseModel):
    """A named set of human-drawn annotations, owning the coordinate system they are drawn in. The CRUD counterpart of a table dataset's machine-produced rows: shapes a person draws and edits, sharing one drawing space and one registration story"""
    __identifier__: ClassVar[Literal['@mikro/annotationcollection']] = '@mikro/annotationcollection'
    typename: Literal['AnnotationCollection'] = Field(alias='__typename', default='AnnotationCollection', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchAnnotationCollectionsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchAnnotationCollectionsQueryOptions, ...]
    'List annotation collections (named sets of human-drawn shapes, each owning the coordinate system they are drawn in)'

    class Arguments(BaseModel):
        """Arguments for SearchAnnotationCollections """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchAnnotationCollections """
        document = 'query SearchAnnotationCollections($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: annotationCollections(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class SearchAnnotationsQueryOptions(AnnotationTrait, BaseModel):
    """A human-drawn shape in an annotation collection's coordinate system. It belongs to the collection, not to a scene: delete the scene and the annotation survives"""
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchAnnotationsQuery(BaseModel):
    """ What a port's picker asks. `$requires` is the port's own constraints, handed on
 unchanged by the frontend, so a port typed on paths is offered the paths."""
    options: tuple[SearchAnnotationsQueryOptions, ...]
    "List annotations (human-drawn shapes, each in its collection's coordinate system)"

    class Arguments(BaseModel):
        """Arguments for SearchAnnotations """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchAnnotations """
        document = 'query SearchAnnotations($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: annotations(\n    filters: { search: $search, ids: $values, requires: $requires }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class GetArrayDatasetQuery(BaseModel):
    """No documentation found for this operation."""
    array_dataset: ArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(BaseModel):
        """Arguments for GetArrayDataset """
        id: ID

    class Meta:
        """Meta class for GetArrayDataset """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayDataset on ArrayDataset {\n  key\n  descriptors\n  id\n  name\n  axisNames\n  shape\n  multiscale\n  acquisitionStart\n  acquisitionEnd\n  intrinsicSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  dataArrays {\n    id\n    level\n    shape\n    chunkShape\n    store {\n      ...ZarrStore\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nquery GetArrayDataset($id: ID!) {\n  arrayDataset(id: $id) {\n    ...ArrayDataset\n    __typename\n  }\n}'

class GetArrayDatasetsQuery(BaseModel):
    """No documentation found for this operation."""
    array_datasets: tuple[ArrayDataset, ...] = Field(alias='arrayDatasets')
    'List array datasets (N-dimensional arrays with named dimensions and anchored metadata)'

    class Arguments(BaseModel):
        """Arguments for GetArrayDatasets """
        filters: ArrayDatasetFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for GetArrayDatasets """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayDataset on ArrayDataset {\n  key\n  descriptors\n  id\n  name\n  axisNames\n  shape\n  multiscale\n  acquisitionStart\n  acquisitionEnd\n  intrinsicSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  dataArrays {\n    id\n    level\n    shape\n    chunkShape\n    store {\n      ...ZarrStore\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nquery GetArrayDatasets($filters: ArrayDatasetFilter, $pagination: OffsetPaginationInput) {\n  arrayDatasets(filters: $filters, pagination: $pagination) {\n    ...ArrayDataset\n    __typename\n  }\n}'

class GetMeasuredArrayDatasetsQuery(BaseModel):
    """ Datasets by what they measure: `about` an entity, through a `channel`."""
    measured_array_datasets: tuple[ArrayDataset, ...] = Field(alias='measuredArrayDatasets')
    'List array datasets, filtered also by what they are about: `about` takes an entity filter (what underwent which protocol with what applied, where it is stored, ...)'

    class Arguments(BaseModel):
        """Arguments for GetMeasuredArrayDatasets """
        filters: MeasuredArrayDatasetFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for GetMeasuredArrayDatasets """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayDataset on ArrayDataset {\n  key\n  descriptors\n  id\n  name\n  axisNames\n  shape\n  multiscale\n  acquisitionStart\n  acquisitionEnd\n  intrinsicSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  dataArrays {\n    id\n    level\n    shape\n    chunkShape\n    store {\n      ...ZarrStore\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nquery GetMeasuredArrayDatasets($filters: MeasuredArrayDatasetFilter, $pagination: OffsetPaginationInput) {\n  measuredArrayDatasets(filters: $filters, pagination: $pagination) {\n    ...ArrayDataset\n    __typename\n  }\n}'

class GetPlacedArrayDatasetsQueryArrayDatasets(ArrayDataset, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    placement_on: LensPlacement | None = Field(default=None, alias='placementOn')
    "Where this dataset's voxels land on a lens: the route from its pixel grid into the lens' space, composed -- what pastes a crop's segmentation back into the image it was cut from. Null when the two never meet"
    model_config = ConfigDict(frozen=True)

class GetPlacedArrayDatasetsQuery(BaseModel):
    """ Found and placed in one request, so the server builds the graphs once."""
    array_datasets: tuple[GetPlacedArrayDatasetsQueryArrayDatasets, ...] = Field(alias='arrayDatasets')
    'List array datasets (N-dimensional arrays with named dimensions and anchored metadata)'

    class Arguments(BaseModel):
        """Arguments for GetPlacedArrayDatasets """
        lens: ID
        filters: ArrayDatasetFilter | None = Field(default=None)

    class Meta:
        """Meta class for GetPlacedArrayDatasets """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayDataset on ArrayDataset {\n  key\n  descriptors\n  id\n  name\n  axisNames\n  shape\n  multiscale\n  acquisitionStart\n  acquisitionEnd\n  intrinsicSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  dataArrays {\n    id\n    level\n    shape\n    chunkShape\n    store {\n      ...ZarrStore\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment LensPlacement on LensPlacement {\n  columns\n  validity\n  problem\n  affine {\n    matrix\n    inputAxes\n    outputAxes\n    __typename\n  }\n  path {\n    inverted\n    transformation {\n      id\n      kind\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nquery GetPlacedArrayDatasets($lens: ID!, $filters: ArrayDatasetFilter) {\n  arrayDatasets(filters: $filters) {\n    ...ArrayDataset\n    placementOn(lens: $lens) {\n      ...LensPlacement\n      __typename\n    }\n    __typename\n  }\n}'

class GetShapeLabelsQueryArrayDatasetDerivedFromShapes(BaseModel):
    """One shape a derivation edge names, and the label value it became"""
    typename: Literal['DerivationShape'] = Field(alias='__typename', default='DerivationShape', exclude=True)
    label: int | None = Field(default=None)
    "The value the shape's voxels carry in the derived data; null when the data was only computed along or within it"
    annotation: Annotation | None = Field(default=None)
    'The shape; null once it is deleted'
    model_config = ConfigDict(frozen=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    shapes: tuple[GetShapeLabelsQueryArrayDatasetDerivedFromShapes, ...]
    "(derivation edges into an annotation collection's space) The shapes this data was computed from: the ROI a crop was cut to, the path an image was straightened along (no label), or the shapes whose ids a label map carries (each with its label). Empty on every other edge. A record of the act and no part of the map"
    model_config = ConfigDict(frozen=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseAffineTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseByDimensionTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseIdentityTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseMapAxisTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseRotationTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseScaleTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseSequenceTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseTranslationTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseUnmappableTransformation(GetShapeLabelsQueryArrayDatasetDerivedFromBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class GetShapeLabelsQueryArrayDatasetDerivedFromBaseCatchAll(GetShapeLabelsQueryArrayDatasetDerivedFromBase, BaseModel):
    """Catch all class for GetShapeLabelsQueryArrayDatasetDerivedFromBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetShapeLabelsQueryArrayDataset(DatasetTrait, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    derived_from: tuple[Annotated[GetShapeLabelsQueryArrayDatasetDerivedFromBaseAffineTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseByDimensionTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseIdentityTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseMapAxisTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseRotationTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseScaleTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseSequenceTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseTranslationTransformation | GetShapeLabelsQueryArrayDatasetDerivedFromBaseUnmappableTransformation, Field(discriminator='typename')] | GetShapeLabelsQueryArrayDatasetDerivedFromBaseCatchAll, ...] = Field(alias='derivedFrom')
    "The edges from this dataset's pixel grid back into the lenses it was computed from, when it is a derived dataset: one for a deconvolution or a resample, several for a fusion of channels or tiles. Empty for a dataset that was acquired rather than derived. The order is the priority its creator declared: the first edge is the primary parent, the one that places the dataset. They are edges, not labels: each carries the map itself, so a client can compose it -- and they are why a derived dataset inherits its sources' placements instead of needing its own registration"
    model_config = ConfigDict(frozen=True)

class GetShapeLabelsQuery(BaseModel):
    """ Which shape each label value of a label map is: the members of its derivation edges."""
    array_dataset: GetShapeLabelsQueryArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(BaseModel):
        """Arguments for GetShapeLabels """
        id: ID

    class Meta:
        """Meta class for GetShapeLabels """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment AnnotationCollectionRef on AnnotationCollection {\n  id\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Annotation on Annotation {\n  descriptors\n  id\n  index\n  name\n  kind\n  vectors\n  coordinates {\n    name\n    value\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  intrinsicBbox {\n    min\n    max\n    __typename\n  }\n  strokeColor\n  fillColor\n  strokeWidth\n  filled\n  sourceIds\n  origin\n  judgedOn {\n    id\n    __typename\n  }\n  collection {\n    ...AnnotationCollectionRef\n    __typename\n  }\n  __typename\n}\n\nquery GetShapeLabels($id: ID!) {\n  arrayDataset(id: $id) {\n    derivedFrom {\n      shapes {\n        label\n        annotation {\n          ...Annotation\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n}'

class SearchArrayDatasetsQueryOptions(DatasetTrait, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchArrayDatasetsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchArrayDatasetsQueryOptions, ...]
    'List array datasets (N-dimensional arrays with named dimensions and anchored metadata)'

    class Arguments(BaseModel):
        """Arguments for SearchArrayDatasets """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        fits: list[FitsConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchArrayDatasets """
        document = 'query SearchArrayDatasets($search: String, $values: [ID!], $fits: [FitsConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: arrayDatasets(\n    filters: { search: $search, ids: $values, fits: $fits }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class DerivedPairsQueryDerivedPairs(BaseModel):
    """A source dataset and a dataset made from it along `derivedPairs`' steps: one training pair"""
    typename: Literal['DerivedPair'] = Field(alias='__typename', default='DerivedPair', exclude=True)
    source: ArrayDataset
    'The dataset `sources` admitted'
    derived: ArrayDataset
    'What the last step admitted, made from `source`'
    source_lens: ArrayLens | None = Field(default=None, alias='sourceLens')
    'The lens of `source` the first step was computed from -- a channel, a crop, or the whole dataset. Null when that hop was no derivation edge'
    model_config = ConfigDict(frozen=True)

class DerivedPairsQuery(BaseModel):
    """ Training pairs: a source and what was made from it, one direct hop per step."""
    derived_pairs: tuple[DerivedPairsQueryDerivedPairs, ...] = Field(alias='derivedPairs')
    "Pairs of a source dataset and a dataset made from it -- an image and its segmentation, for training. From every dataset `sources` admits, one direct derivation hop per step, each into a dataset that step's filter admits (its app, its task, its segmentation...): the last step's datasets are the pairs. `pick` says what one source with several matches keeps. Refuses rather than cuts a pair short: too many sources or ways is an error"

    class Arguments(BaseModel):
        """Arguments for DerivedPairs """
        sources: ArrayDatasetFilter
        steps: list[ArrayDatasetFilter]
        pick: Annotated[DerivedPick | None, GraphQLDefault('ALL')] = Field(default=None)

    class Meta:
        """Meta class for DerivedPairs """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Slice on Slice {\n  axis\n  start\n  stop\n  step\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayDataset on ArrayDataset {\n  key\n  descriptors\n  id\n  name\n  axisNames\n  shape\n  multiscale\n  acquisitionStart\n  acquisitionEnd\n  intrinsicSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  dataArrays {\n    id\n    level\n    shape\n    chunkShape\n    store {\n      ...ZarrStore\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment ArrayLens on ArrayLens {\n  descriptors\n  id\n  name\n  label\n  kind\n  dataset {\n    id\n    axisNames\n    dataArrays {\n      id\n      level\n      store {\n        ...ZarrStore\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  shape\n  axisNames\n  voxelSize {\n    axis\n    size\n    unit\n    type\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  slices {\n    ...Slice\n    __typename\n  }\n  __typename\n}\n\nquery DerivedPairs($sources: ArrayDatasetFilter!, $steps: [ArrayDatasetFilter!]!, $pick: DerivedPick! = ALL) {\n  derivedPairs(sources: $sources, steps: $steps, pick: $pick) {\n    source {\n      ...ArrayDataset\n      __typename\n    }\n    derived {\n      ...ArrayDataset\n      __typename\n    }\n    sourceLens {\n      ...ArrayLens\n      __typename\n    }\n    __typename\n  }\n}'

class PlacedDerivedPairsQueryDerivedPairs(BaseModel):
    """A source dataset and a dataset made from it along `derivedPairs`' steps: one training pair"""
    typename: Literal['DerivedPair'] = Field(alias='__typename', default='DerivedPair', exclude=True)
    source: ArrayDataset
    'The dataset `sources` admitted'
    derived: ArrayDataset
    'What the last step admitted, made from `source`'
    source_lens: ArrayLens | None = Field(default=None, alias='sourceLens')
    'The lens of `source` the first step was computed from -- a channel, a crop, or the whole dataset. Null when that hop was no derivation edge'
    placement: LensPlacement | None = Field(default=None)
    "Where `derived`'s voxels land on `sourceLens` (the whole source when null), composed. Computed per pair: ask only when needed"
    model_config = ConfigDict(frozen=True)

class PlacedDerivedPairsQuery(BaseModel):
    """ `DerivedPairs` with each pair's placement on its source lens: computed per pair."""
    derived_pairs: tuple[PlacedDerivedPairsQueryDerivedPairs, ...] = Field(alias='derivedPairs')
    "Pairs of a source dataset and a dataset made from it -- an image and its segmentation, for training. From every dataset `sources` admits, one direct derivation hop per step, each into a dataset that step's filter admits (its app, its task, its segmentation...): the last step's datasets are the pairs. `pick` says what one source with several matches keeps. Refuses rather than cuts a pair short: too many sources or ways is an error"

    class Arguments(BaseModel):
        """Arguments for PlacedDerivedPairs """
        sources: ArrayDatasetFilter
        steps: list[ArrayDatasetFilter]
        pick: Annotated[DerivedPick | None, GraphQLDefault('ALL')] = Field(default=None)

    class Meta:
        """Meta class for PlacedDerivedPairs """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Slice on Slice {\n  axis\n  start\n  stop\n  step\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayDataset on ArrayDataset {\n  key\n  descriptors\n  id\n  name\n  axisNames\n  shape\n  multiscale\n  acquisitionStart\n  acquisitionEnd\n  intrinsicSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  dataArrays {\n    id\n    level\n    shape\n    chunkShape\n    store {\n      ...ZarrStore\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment ArrayLens on ArrayLens {\n  descriptors\n  id\n  name\n  label\n  kind\n  dataset {\n    id\n    axisNames\n    dataArrays {\n      id\n      level\n      store {\n        ...ZarrStore\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  shape\n  axisNames\n  voxelSize {\n    axis\n    size\n    unit\n    type\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  slices {\n    ...Slice\n    __typename\n  }\n  __typename\n}\n\nfragment LensPlacement on LensPlacement {\n  columns\n  validity\n  problem\n  affine {\n    matrix\n    inputAxes\n    outputAxes\n    __typename\n  }\n  path {\n    inverted\n    transformation {\n      id\n      kind\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nquery PlacedDerivedPairs($sources: ArrayDatasetFilter!, $steps: [ArrayDatasetFilter!]!, $pick: DerivedPick! = ALL) {\n  derivedPairs(sources: $sources, steps: $steps, pick: $pick) {\n    source {\n      ...ArrayDataset\n      __typename\n    }\n    derived {\n      ...ArrayDataset\n      __typename\n    }\n    sourceLens {\n      ...ArrayLens\n      __typename\n    }\n    placement {\n      ...LensPlacement\n      __typename\n    }\n    __typename\n  }\n}'

class GetRecordingQueryArrayDataset(DatasetTrait, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    recorded_with: RecordedWith | None = Field(default=None, alias='recordedWith')
    'What it was recorded with: every part, and how they were connected. Null when nobody said, and on data computed from other data: ask what it was computed from'
    recording: Recording | None = Field(default=None)
    'How it was recorded: what was held, repeated and read, and when. Null when nobody said'
    model_config = ConfigDict(frozen=True)

class GetRecordingQuery(BaseModel):
    """ What a dataset was recorded with, and how."""
    array_dataset: GetRecordingQueryArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(BaseModel):
        """Arguments for GetRecording """
        id: ID

    class Meta:
        """Meta class for GetRecording """
        document = 'fragment ElementConfig on ElementConfig {\n  wavelength\n  power\n  intensity\n  repetitionRate\n  pulseWidth\n  pulseDelay\n  band {\n    min\n    max\n    __typename\n  }\n  transmission\n  mode\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  gate {\n    delay\n    width\n    __typename\n  }\n  deadTime\n  timeResolution\n  zoom\n  dwellTime\n  averaging\n  bidirectional\n  focus\n  correctionCollar\n  iris\n  diameter\n  innerDiameter\n  angle\n  period\n  phase\n  frequency\n  position {\n    x\n    y\n    z\n    __typename\n  }\n  temperature\n  humidity\n  co2\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment Nominal on Nominal {\n  wavelength\n  bandwidth\n  tunable {\n    min\n    max\n    __typename\n  }\n  lampType\n  focalLength\n  numericalAperture\n  magnification\n  designTubeLength\n  immersion\n  workingDistance\n  bands {\n    min\n    max\n    __typename\n  }\n  reflects\n  pixelSize\n  width\n  height\n  retardance\n  vortexCharge\n  lineSpacing\n  freeSpectralRange\n  elements\n  modes\n  __typename\n}\n\nfragment AddedAxisValue on AxisValue {\n  ...PlainAxisValue\n  ... on PiecesValue {\n    knownBy\n    pieces {\n      where {\n        axis\n        start\n        stop\n      }\n      value {\n        ...PlainAxisValue\n      }\n    }\n  }\n  __typename\n}\n\nfragment KeptPositions on Slice {\n  axis\n  start\n  stop\n  step\n  __typename\n}\n\nfragment PathPiece on LightPathElement {\n  id\n  kind\n  subkind\n  label\n  behaviour\n  customKind\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  nominal {\n    ...Nominal\n    __typename\n  }\n  config {\n    ...ElementConfig\n    __typename\n  }\n  __typename\n}\n\nfragment PieceAxisValue on AxisValue {\n  ...PlainAxisValue\n  ... on SumValue {\n    knownBy\n    values {\n      ...AddedAxisValue\n    }\n  }\n  __typename\n}\n\nfragment PlainAxisValue on AxisValue {\n  ... on ConstantValue {\n    knownBy\n    quantity\n    number\n    text\n    flag\n  }\n  ... on LinearValue {\n    knownBy\n    axis\n    start\n    stop\n    step\n  }\n  ... on ListValue {\n    knownBy\n    axes\n    numbers\n    unit\n    texts\n    flags\n  }\n  ... on LookupValue {\n    knownBy\n    dataset\n    axes\n    unit\n    low\n    high\n  }\n  __typename\n}\n\nfragment StatedSettings on HeldSettings {\n  part\n  kind\n  settings {\n    name\n    value {\n      ...AxisValue\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment AxisValue on AxisValue {\n  ...PlainAxisValue\n  ... on SumValue {\n    knownBy\n    values {\n      ...AddedAxisValue\n    }\n  }\n  ... on PiecesValue {\n    knownBy\n    pieces {\n      where {\n        axis\n        start\n        stop\n      }\n      value {\n        ...PieceAxisValue\n      }\n    }\n  }\n  __typename\n}\n\nfragment LightPath on LightPath {\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  elements {\n    ...PathPiece\n    slot\n    slots {\n      name\n      holds {\n        ...PathPiece\n        __typename\n      }\n      __typename\n    }\n    empty\n    active {\n      ...PathPiece\n      __typename\n    }\n    holds {\n      ...PathPiece\n      __typename\n    }\n    __typename\n  }\n  edges {\n    source\n    target\n    roles\n    photons\n    via\n    distance\n    focused\n    medium\n    field\n    thickness\n    incidence\n    __typename\n  }\n  stated {\n    kind\n    trust\n    basis\n    detector\n    x\n    y\n    pinhole\n    airy\n    wavelength\n    __typename\n  }\n  __typename\n}\n\nfragment Part on Part {\n  id\n  key\n  kind\n  label\n  manufacturer\n  model\n  serialNumber\n  createdAt\n  standsFor {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nfragment RecordedBlock on RecordedBlock {\n  index\n  parent\n  kind\n  where {\n    ...KeptPositions\n    __typename\n  }\n  at {\n    ...AxisValue\n    __typename\n  }\n  ... on RecordedLoop {\n    how\n    combined\n    over {\n      ...KeptPositions\n    }\n    name\n    times\n    ordered\n    every {\n      ...AxisValue\n    }\n    starts {\n      ...AxisValue\n    }\n  }\n  ... on RecordedHold {\n    how\n    combined\n    role\n    settings {\n      ...StatedSettings\n    }\n    duration {\n      ...AxisValue\n    }\n  }\n  ... on RecordedRead {\n    part\n    gives\n    into {\n      ...KeptPositions\n    }\n    settings {\n      ...StatedSettings\n    }\n    duration {\n      ...AxisValue\n    }\n    measuredAt {\n      ...AxisValue\n    }\n  }\n  ... on RecordedGroup {\n    how\n    combined\n  }\n  __typename\n}\n\nfragment RecordedCt on CtRecording {\n  acquisition\n  contrastAgent\n  reconstruction {\n    id\n    method\n    __typename\n  }\n  hardware {\n    components {\n      id\n      kind\n      label\n      manufacturer\n      model\n      serialNumber\n      ... on CtTube {\n        anode\n      }\n      ... on CtFilter {\n        material\n        thickness\n      }\n      ... on CtGantry {\n        bore\n      }\n      ... on CtDetector {\n        detectorType\n        rows\n        pixelSize\n      }\n      ... on CtCustomComponent {\n        customKind\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment RecordedEm on EmRecording {\n  mode\n  specimen {\n    id\n    label\n    sectioning\n    __typename\n  }\n  hardware {\n    components {\n      id\n      kind\n      label\n      manufacturer\n      model\n      serialNumber\n      ... on EmSource {\n        emitter\n        material\n        energySpread\n      }\n      ... on EmLens {\n        role\n        sphericalAberration\n        chromaticAberration\n        focalLength\n      }\n      ... on EmAperture {\n        role\n        diameter\n      }\n      ... on EmCorrector {\n        role\n        corrects\n      }\n      ... on EmMonochromator {\n        energySpread\n      }\n      ... on EmEnergyFilter {\n        inColumn\n      }\n      ... on EmDetector {\n        detectorType\n        pixelSize\n        modes\n      }\n      ... on EmStage {\n        maxTilt\n        cryo\n      }\n      ... on EmIonColumn {\n        species\n      }\n      ... on EmCustomComponent {\n        customKind\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment RecordedMr on MrRecording {\n  hardware {\n    components {\n      id\n      kind\n      label\n      manufacturer\n      model\n      serialNumber\n      ... on MrMagnet {\n        fieldStrength\n        bore\n      }\n      ... on MrGradient {\n        maxAmplitude\n        maxSlewRate\n      }\n      ... on MrCoil {\n        coilType\n        transmits\n        receives\n        channels\n      }\n      ... on MrCustomComponent {\n        customKind\n      }\n      __typename\n    }\n    __typename\n  }\n  sequence {\n    id\n    name\n    families\n    acquisition\n    nucleus\n    steadyState\n    without\n    phaseEncoding {\n      axis\n      reversed\n      __typename\n    }\n    sliceEncoding {\n      axis\n      reversed\n      __typename\n    }\n    steps {\n      id\n      kind\n      component\n      inferred\n      preparation\n      trajectory\n      partialFourier\n      spoiling\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment RecordedRig on RigRecording {\n  hardware {\n    components {\n      id\n      kind\n      label\n      manufacturer\n      model\n      serialNumber\n      ... on RigElectrode {\n        electrodeType\n        resistance\n        contacts\n        filling\n      }\n      ... on RigDigitizer {\n        bits\n      }\n      ... on RigCustomComponent {\n        customKind\n      }\n      __typename\n    }\n    connections {\n      source\n      target\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment RecordedWith on RecordedWith {\n  id\n  kind\n  parts {\n    ...Part\n    __typename\n  }\n  lightPath {\n    ...LightPath\n    __typename\n  }\n  mr {\n    ...RecordedMr\n    __typename\n  }\n  em {\n    ...RecordedEm\n    __typename\n  }\n  ct {\n    ...RecordedCt\n    __typename\n  }\n  rig {\n    ...RecordedRig\n    __typename\n  }\n  __typename\n}\n\nfragment Recording on Recording {\n  id\n  startedAt\n  endedAt\n  stated {\n    kind\n    name\n    part\n    value {\n      ...AxisValue\n      __typename\n    }\n    __typename\n  }\n  blocks {\n    ...RecordedBlock\n    __typename\n  }\n  __typename\n}\n\nquery GetRecording($id: ID!) {\n  arrayDataset(id: $id) {\n    id\n    recordedWith {\n      ...RecordedWith\n      __typename\n    }\n    recording {\n      ...Recording\n      __typename\n    }\n    __typename\n  }\n}'

class GetRecordingAtQueryArrayDataset(DatasetTrait, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    recording_at: tuple[ReadoutAt, ...] = Field(alias='recordingAt')
    'Every read that made one position, with what was held meanwhile, when it was, and which way the light went. An axis left out is named by what needs it. `at` can also name a loop of the recording that the data does not show'
    model_config = ConfigDict(frozen=True)

class GetRecordingAtQuery(BaseModel):
    """ Every read that made one position: when, what was held, and what the light met."""
    array_dataset: GetRecordingAtQueryArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(BaseModel):
        """Arguments for GetRecordingAt """
        id: ID
        at: list[CoordinateInput]

    class Meta:
        """Meta class for GetRecordingAt """
        document = 'fragment ElementConfig on ElementConfig {\n  wavelength\n  power\n  intensity\n  repetitionRate\n  pulseWidth\n  pulseDelay\n  band {\n    min\n    max\n    __typename\n  }\n  transmission\n  mode\n  exposure\n  gain\n  offset\n  voltage\n  binning\n  gate {\n    delay\n    width\n    __typename\n  }\n  deadTime\n  timeResolution\n  zoom\n  dwellTime\n  averaging\n  bidirectional\n  focus\n  correctionCollar\n  iris\n  diameter\n  innerDiameter\n  angle\n  period\n  phase\n  frequency\n  position {\n    x\n    y\n    z\n    __typename\n  }\n  temperature\n  humidity\n  co2\n  settings {\n    name\n    quantity\n    number\n    text\n    flag\n    __typename\n  }\n  __typename\n}\n\nfragment Nominal on Nominal {\n  wavelength\n  bandwidth\n  tunable {\n    min\n    max\n    __typename\n  }\n  lampType\n  focalLength\n  numericalAperture\n  magnification\n  designTubeLength\n  immersion\n  workingDistance\n  bands {\n    min\n    max\n    __typename\n  }\n  reflects\n  pixelSize\n  width\n  height\n  retardance\n  vortexCharge\n  lineSpacing\n  freeSpectralRange\n  elements\n  modes\n  __typename\n}\n\nfragment PathPiece on LightPathElement {\n  id\n  kind\n  subkind\n  label\n  behaviour\n  customKind\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  nominal {\n    ...Nominal\n    __typename\n  }\n  config {\n    ...ElementConfig\n    __typename\n  }\n  __typename\n}\n\nfragment Imaging on Imaging {\n  detector\n  magnification {\n    value\n    source\n    missing\n    __typename\n  }\n  pixelAtSample {\n    value\n    source\n    missing\n    __typename\n  }\n  numericalAperture {\n    value\n    source\n    missing\n    __typename\n  }\n  resolution {\n    value\n    source\n    missing\n    __typename\n  }\n  scanMagnification {\n    value\n    source\n    missing\n    __typename\n  }\n  contradicts\n  __typename\n}\n\nfragment LightPath on LightPath {\n  identifiers {\n    app\n    scope\n    value\n    __typename\n  }\n  elements {\n    ...PathPiece\n    slot\n    slots {\n      name\n      holds {\n        ...PathPiece\n        __typename\n      }\n      __typename\n    }\n    empty\n    active {\n      ...PathPiece\n      __typename\n    }\n    holds {\n      ...PathPiece\n      __typename\n    }\n    __typename\n  }\n  edges {\n    source\n    target\n    roles\n    photons\n    via\n    distance\n    focused\n    medium\n    field\n    thickness\n    incidence\n    __typename\n  }\n  stated {\n    kind\n    trust\n    basis\n    detector\n    x\n    y\n    pinhole\n    airy\n    wavelength\n    __typename\n  }\n  __typename\n}\n\nfragment SettingAt on SettingAt {\n  name\n  quantity\n  number\n  text\n  flag\n  knownBy\n  needs\n  lookup {\n    dataset\n    axes\n    indices\n    __typename\n  }\n  __typename\n}\n\nfragment ReadoutAt on ReadoutAt {\n  block\n  part\n  start\n  end\n  after\n  duration {\n    ...SettingAt\n    __typename\n  }\n  needs\n  unsaid\n  held {\n    block\n    part\n    kind\n    relation\n    role\n    duration {\n      ...SettingAt\n      __typename\n    }\n    settings {\n      ...SettingAt\n      __typename\n    }\n    __typename\n  }\n  lightPath {\n    ...LightPath\n    __typename\n  }\n  imaging {\n    ...Imaging\n    __typename\n  }\n  __typename\n}\n\nquery GetRecordingAt($id: ID!, $at: [CoordinateInput!]!) {\n  arrayDataset(id: $id) {\n    id\n    recordingAt(at: $at) {\n      ...ReadoutAt\n      __typename\n    }\n    __typename\n  }\n}'

class GetAtlasQuery(BaseModel):
    """No documentation found for this operation."""
    atlas: Atlas
    'Get an atlas by ID'

    class Arguments(BaseModel):
        """Arguments for GetAtlas """
        id: ID

    class Meta:
        """Meta class for GetAtlas """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ParquetStore on ParquetStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment AtlasVolume on AtlasVolume {\n  id\n  role\n  resolution\n  dataset {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment TableDataset on TableDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  store {\n    ...ParquetStore\n    __typename\n  }\n  columns {\n    id\n    order\n    name\n    dtype\n    role\n    axisType\n    unit\n    longName\n    references {\n      id\n      __typename\n    }\n    nodeReferences {\n      id\n      __typename\n    }\n    variesOver\n    bounds {\n      axis\n      side\n      __typename\n    }\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  axisNames\n  provenanceMetadata\n  visualizations {\n    __typename\n    id\n    name\n  }\n  __typename\n}\n\nfragment Atlas on Atlas {\n  descriptors\n  id\n  name\n  version\n  description\n  source\n  reference\n  species {\n    id\n    key\n    __typename\n  }\n  frame {\n    id\n    name\n    __typename\n  }\n  structureTable {\n    ...TableDataset\n    __typename\n  }\n  volumes {\n    ...AtlasVolume\n    __typename\n  }\n  __typename\n}\n\nquery GetAtlas($id: ID!) {\n  atlas(id: $id) {\n    ...Atlas\n    __typename\n  }\n}'

class ListAtlasesQuery(BaseModel):
    """No documentation found for this operation."""
    atlases: tuple[Atlas, ...]
    'List atlases: shared frames with their volumes and structure tables'

    class Arguments(BaseModel):
        """Arguments for ListAtlases """
        filters: AtlasFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListAtlases """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ParquetStore on ParquetStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment AtlasVolume on AtlasVolume {\n  id\n  role\n  resolution\n  dataset {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment TableDataset on TableDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  store {\n    ...ParquetStore\n    __typename\n  }\n  columns {\n    id\n    order\n    name\n    dtype\n    role\n    axisType\n    unit\n    longName\n    references {\n      id\n      __typename\n    }\n    nodeReferences {\n      id\n      __typename\n    }\n    variesOver\n    bounds {\n      axis\n      side\n      __typename\n    }\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  axisNames\n  provenanceMetadata\n  visualizations {\n    __typename\n    id\n    name\n  }\n  __typename\n}\n\nfragment Atlas on Atlas {\n  descriptors\n  id\n  name\n  version\n  description\n  source\n  reference\n  species {\n    id\n    key\n    __typename\n  }\n  frame {\n    id\n    name\n    __typename\n  }\n  structureTable {\n    ...TableDataset\n    __typename\n  }\n  volumes {\n    ...AtlasVolume\n    __typename\n  }\n  __typename\n}\n\nquery ListAtlases($filters: AtlasFilter, $pagination: OffsetPaginationInput) {\n  atlases(filters: $filters, pagination: $pagination) {\n    ...Atlas\n    __typename\n  }\n}'

class SearchAtlasesQueryOptions(BaseModel):
    """An atlas: a shared frame, the volumes registered into it, and the structure table its annotation volumes key"""
    __identifier__: ClassVar[Literal['@mikro/atlas']] = '@mikro/atlas'
    typename: Literal['Atlas'] = Field(alias='__typename', default='Atlas', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchAtlasesQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchAtlasesQueryOptions, ...]
    'List atlases: shared frames with their volumes and structure tables'

    class Arguments(BaseModel):
        """Arguments for SearchAtlases """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)

    class Meta:
        """Meta class for SearchAtlases """
        document = 'query SearchAtlases($search: String, $values: [ID!]) {\n  options: atlases(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: 10 }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class AtlasClaimedDatasetsQueryAtlasClaimedDatasets(DatasetTrait, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AtlasClaimedDatasetsQueryAtlas(BaseModel):
    """An atlas: a shared frame, the volumes registered into it, and the structure table its annotation volumes key"""
    __identifier__: ClassVar[Literal['@mikro/atlas']] = '@mikro/atlas'
    typename: Literal['Atlas'] = Field(alias='__typename', default='Atlas', exclude=True)
    id: ID
    claimed_datasets: tuple[AtlasClaimedDatasetsQueryAtlasClaimedDatasets, ...] = Field(alias='claimedDatasets')
    'Datasets claimed within any of these structure indices. For one structure or below, pass its subtree'
    model_config = ConfigDict(frozen=True)

class AtlasClaimedDatasetsQuery(BaseModel):
    """ Datasets claimed within any of these indices: pass a subtree for "or below"."""
    atlas: AtlasClaimedDatasetsQueryAtlas
    'Get an atlas by ID'

    class Arguments(BaseModel):
        """Arguments for AtlasClaimedDatasets """
        id: ID
        indices: list[int]

    class Meta:
        """Meta class for AtlasClaimedDatasets """
        document = 'query AtlasClaimedDatasets($id: ID!, $indices: [Int!]!) {\n  atlas(id: $id) {\n    id\n    claimedDatasets(indices: $indices) {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n}'

class AtlasClaimsQueryAtlas(BaseModel):
    """An atlas: a shared frame, the volumes registered into it, and the structure table its annotation volumes key"""
    __identifier__: ClassVar[Literal['@mikro/atlas']] = '@mikro/atlas'
    typename: Literal['Atlas'] = Field(alias='__typename', default='Atlas', exclude=True)
    id: ID
    claims: tuple[int, ...]
    'The structure indices a dataset is claimed within'
    model_config = ConfigDict(frozen=True)

class AtlasClaimsQuery(BaseModel):
    """ The structure indices a dataset is claimed within."""
    atlas: AtlasClaimsQueryAtlas
    'Get an atlas by ID'

    class Arguments(BaseModel):
        """Arguments for AtlasClaims """
        id: ID
        dataset: ID

    class Meta:
        """Meta class for AtlasClaims """
        document = 'query AtlasClaims($id: ID!, $dataset: ID!) {\n  atlas(id: $id) {\n    id\n    claims(dataset: $dataset)\n    __typename\n  }\n}'

class SuggestedAtlasesQuery(BaseModel):
    """ The species' atlases for what a dataset measures (or an entity), the one already used first."""
    suggested_atlases: tuple[Atlas, ...] = Field(alias='suggestedAtlases')
    "Atlases of the species of what a dataset measures, or of an entity, found up its part_of chain; the one its subject's other data is registered in comes first"

    class Arguments(BaseModel):
        """Arguments for SuggestedAtlases """
        dataset: ID | None = Field(default=None)
        entity: ID | None = Field(default=None)

    class Meta:
        """Meta class for SuggestedAtlases """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ParquetStore on ParquetStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment AtlasVolume on AtlasVolume {\n  id\n  role\n  resolution\n  dataset {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment TableDataset on TableDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  store {\n    ...ParquetStore\n    __typename\n  }\n  columns {\n    id\n    order\n    name\n    dtype\n    role\n    axisType\n    unit\n    longName\n    references {\n      id\n      __typename\n    }\n    nodeReferences {\n      id\n      __typename\n    }\n    variesOver\n    bounds {\n      axis\n      side\n      __typename\n    }\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  axisNames\n  provenanceMetadata\n  visualizations {\n    __typename\n    id\n    name\n  }\n  __typename\n}\n\nfragment Atlas on Atlas {\n  descriptors\n  id\n  name\n  version\n  description\n  source\n  reference\n  species {\n    id\n    key\n    __typename\n  }\n  frame {\n    id\n    name\n    __typename\n  }\n  structureTable {\n    ...TableDataset\n    __typename\n  }\n  volumes {\n    ...AtlasVolume\n    __typename\n  }\n  __typename\n}\n\nquery SuggestedAtlases($dataset: ID, $entity: ID) {\n  suggestedAtlases(dataset: $dataset, entity: $entity) {\n    ...Atlas\n    __typename\n  }\n}'

class AttributePlansQueryAttributePlansEdgeInput(CoordinateSystemTrait, BaseModel):
    """A named coordinate space: a node in the transformation graph. Its axes are ordered, and that order is the order of the array's dimensions"""
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansEdgeOutput(CoordinateSystemTrait, BaseModel):
    """A named coordinate space: a node in the transformation graph. Its axes are ordered, and that order is the order of the array's dimensions"""
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansEdge(TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)
    id: ID
    kind: TransformKind
    name: str | None = Field(default=None)
    version: int
    "How many times this edge has been written, counting the row that created it -- so a new edge reads 1. Only comparison is meaningful: this and the edge's `id` together are the cache key for anything derived from the edge, and a change means refetch. It counts the same provenance rows `provenanceEntries` lists, so the audit trail and the token cannot disagree; a rename moves it too, which errs towards refetching something that did not change rather than trusting something that did"
    validity: PlacementValidity
    "How much this map is actually known: VALIDATED for a map the server derived (or one someone checked), INFERRED for numbers read from metadata, MANUAL for an authored registration, UNKNOWN for one its author marked as a guess. A layer's validity is the weakest edge on its path to world"
    input_axes: tuple[str, ...] = Field(alias='inputAxes')
    "The names of the input axes this edge's parameters are ordered by. `scale`, `translation` and the columns of `affine` follow this order -- which is the input system's axis order, NOT the reading layer's axis names, and the two differ often enough that indexing the arrays against them silently misplaces them. A BY_DIMENSION's are its parts' input axes, in part order; an axis it does not name is one it says nothing about"
    output_axes: tuple[str, ...] = Field(alias='outputAxes')
    "The names of the output axes this edge produces. A BY_DIMENSION's are its parts' output axes, in part order: placing a (c,y,x) dataset into a (t,z,y,x) world names y and x, and says nothing about t and z"
    input: AttributePlansQueryAttributePlansEdgeInput
    'The system this edge maps from'
    output: AttributePlansQueryAttributePlansEdgeOutput
    'The system this edge maps to'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansPathTransformationBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    id: ID
    kind: TransformKind
    version: int
    "How many times this edge has been written, counting the row that created it -- so a new edge reads 1. Only comparison is meaningful: this and the edge's `id` together are the cache key for anything derived from the edge, and a change means refetch. It counts the same provenance rows `provenanceEntries` lists, so the audit trail and the token cannot disagree; a rename moves it too, which errs towards refetching something that did not change rather than trusting something that did"
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansPathTransformationBaseAffineTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseByDimensionTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseIdentityTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseMapAxisTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseRotationTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseScaleTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseSequenceTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseTranslationTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseUnmappableTransformation(AttributePlansQueryAttributePlansPathTransformationBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class AttributePlansQueryAttributePlansPathTransformationBaseCatchAll(AttributePlansQueryAttributePlansPathTransformationBase, BaseModel):
    """Catch all class for AttributePlansQueryAttributePlansPathTransformationBase"""
    typename: str = Field(alias='__typename', exclude=True)

class AttributePlansQueryAttributePlansPath(BaseModel):
    """One step of a placement path: a transformation edge, plus whether it is traversed against its stored direction. Each step carries its own map, its own `validity` and its own `invariance`, which is what this shape is for -- a client that only wants the composed answer should ask the layer for `asAffine` instead of composing these itself"""
    typename: Literal['PlacementStep'] = Field(alias='__typename', default='PlacementStep', exclude=True)
    inverted: bool
    'True when the edge is traversed output-to-input, so its map must be inverted before composing. Only ever set on a step that has an inverse -- a rank-changing edge and a warp field are never offered backwards'
    transformation: Annotated[AttributePlansQueryAttributePlansPathTransformationBaseAffineTransformation | AttributePlansQueryAttributePlansPathTransformationBaseByDimensionTransformation | AttributePlansQueryAttributePlansPathTransformationBaseIdentityTransformation | AttributePlansQueryAttributePlansPathTransformationBaseMapAxisTransformation | AttributePlansQueryAttributePlansPathTransformationBaseRotationTransformation | AttributePlansQueryAttributePlansPathTransformationBaseScaleTransformation | AttributePlansQueryAttributePlansPathTransformationBaseSequenceTransformation | AttributePlansQueryAttributePlansPathTransformationBaseTranslationTransformation | AttributePlansQueryAttributePlansPathTransformationBaseUnmappableTransformation, Field(discriminator='typename')] | AttributePlansQueryAttributePlansPathTransformationBaseCatchAll
    'The transformation edge this step walks along'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansSampleSystem(CoordinateSystemTrait, BaseModel):
    """A named coordinate space: a node in the transformation graph. Its axes are ordered, and that order is the order of the array's dimensions"""
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansSampleCollection(BaseModel):
    """A named set of human-drawn annotations, owning the coordinate system they are drawn in. The CRUD counterpart of a table dataset's machine-produced rows: shapes a person draws and edits, sharing one drawing space and one registration story"""
    __identifier__: ClassVar[Literal['@mikro/annotationcollection']] = '@mikro/annotationcollection'
    typename: Literal['AnnotationCollection'] = Field(alias='__typename', default='AnnotationCollection', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansSampleBase(BaseModel):
    """The first half of a plan: where the id comes from. Two substrates implement it, and they differ only in where the answer was materialised -- per pixel in an array, or per geometry row in a mesh collection. Everything a worker needs to bind the lookup is here on the interface; only the store differs, so select it through an `... on ArraySample` / `... on MeshSample` fragment. Either way the plan never says what the id *is* -- the client owns that, because it already has it"""
    consumes: tuple[str, ...]
    "The axes the point is resolved against, in the field system's axis order, e.g. ['y', 'x'] -- what you index an array with, or what your pick resolved for a collection"
    produces: tuple[str, ...]
    "The axis names the resulting id produces, per-edge: two sibling edges off one mask may name their produced axis differently (`i`, `label_id`), so always zip the value against THIS edge's names, never a shared key set"
    passthrough: tuple[str, ...]
    "The axes the edge did not consume, e.g. ['t']: their coordinates pass through by name and join the produced values as lookup keys"
    system: AttributePlansQueryAttributePlansSampleSystem
    "The coordinate system whose contents are the map. Equal to the queried system when the thing's own contents are the map (a label mask, a mesh collection); a different, array-backed system when the map is a separate field. `consumes` is stated in this system's axis order"
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansSampleBaseAnnotationSample(AttributePlansQueryAttributePlansSampleBase, BaseModel):
    """An annotation collection whose shapes carry the ids. **Nothing is sampled at a coordinate here**: the id is the picked shape's `index` -- never its `id`, which addresses the row in the server, not the position along the keyed axis. Only shapes with an area carry one. A headless worker reads the shapes from `collection`"""
    typename: Literal['AnnotationSample'] = Field(alias='__typename', default='AnnotationSample', exclude=True)
    collection: AttributePlansQueryAttributePlansSampleCollection
    'The annotation collection whose shapes are the map. Their `index` is the id'

class AttributePlansQueryAttributePlansSampleBaseArraySample(AttributePlansQueryAttributePlansSampleBase, BaseModel):
    """An array whose values are the map: sample it at the point's coordinates. The client that is already rendering the array reads the value from the chunk it already has; a headless worker fetches it through the store's access grant. Either way the plan never says what is in the array -- the client owns pixels"""
    typename: Literal['ArraySample'] = Field(alias='__typename', default='ArraySample', exclude=True)
    store: ZarrStore
    'The zarr store holding the array (the level-0 store for an intrinsic system). Ask it for an accessGrant to actually read chunks -- credentials never appear in a plan'

class AttributePlansQueryAttributePlansSampleBaseMeshSample(AttributePlansQueryAttributePlansSampleBase, BaseModel):
    """A mesh collection whose geometry carries the ids. **Nothing is sampled at a coordinate here**: an id rides on the geometry row, so a client that picked a surface is already holding one and goes straight to the lookup -- the mesh case of the rule that makes a plan worth caching, that it never costs a round-trip. `consumes` names the axes that pick resolved rather than axes to index anything with. The store is named for a headless worker that did not do the picking and must read the object catalog itself"""
    typename: Literal['MeshSample'] = Field(alias='__typename', default='MeshSample', exclude=True)
    store: FabriksStore
    'The fabriks store holding the collection -- its manifest, both catalogs and every octree level. Ask it for an accessGrant; one grant covers the whole prefix'

class AttributePlansQueryAttributePlansSampleBaseNetworkSample(AttributePlansQueryAttributePlansSampleBase, BaseModel):
    """A network collection whose geometry carries the ids -- `MeshSample`'s sentence over a wireframe. **Nothing is sampled at a coordinate here**: an OBJECT id (one per traced filament or arbor, never per node) rides on the geometry rows and the object catalog, so a client that picked a segment is already holding one and goes straight to the lookup. The store is named for a headless worker that did not do the picking and must read the object catalog itself"""
    typename: Literal['NetworkSample'] = Field(alias='__typename', default='NetworkSample', exclude=True)
    store: KonnektionStore
    'The konnektion store holding the collection -- its manifest, both catalogs and every octree level. Ask it for an accessGrant; one grant covers the whole prefix'

class AttributePlansQueryAttributePlansSampleBaseCatchAll(AttributePlansQueryAttributePlansSampleBase, BaseModel):
    """Catch all class for AttributePlansQueryAttributePlansSampleBase"""
    typename: str = Field(alias='__typename', exclude=True)

class AttributePlansQueryAttributePlansHopsViaColumn(BaseModel):
    """One declared column of a table dataset: its name, dtype and role. A COORDINATE column is also an axis of the table's space"""
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    name: str
    dtype: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsVia(BaseModel):
    """The schema fact one hop crosses. `column`: a `Column.references` hop -- the parent row's column whose values are row ids of the next table -- or, on a hop into a matrix, or a dense array, the parent table's INDEX column whose values are positions along `axis`. `axis`: the matrix axis crossed, in either direction, or the array axis entered. Whichever is set, its name is the name the hop's lookup binds under (`keyColumns[].axis` / `keyHeld`)"""
    typename: Literal['HopVia'] = Field(alias='__typename', default='HopVia', exclude=True)
    column: AttributePlansQueryAttributePlansHopsViaColumn | None = Field(default=None)
    "The column whose values are bound: the parent row's reference column, or its INDEX column when the hop enters a matrix or a dense array"
    axis: str | None = Field(default=None)
    "The axis crossed: the parent slice's value axis when the hop leaves a matrix, the target's indexed axis when it enters one, the array's key axis when it enters a dense array"
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsTable(HasParquestStoreTrait, TableDatasetLensTrait, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsSparseDataset(SparseDatasetTrait, BaseModel):
    """A sparse matrix over two enumerated axes -- objects on one, features on the other -- stored as anndata-spelled zarr groups. It exists because a colouring names one *column*, so a colourable measurement is a column of a table: right for a few hundred features and impossible for a transcriptome, where a feature stops being a schema fact and becomes a data one. **Each axis is identified exactly once**, by its own `identifiedBy` -- a source whose contents are the ids, or the table whose rows the positions are. Its stores, axes and coordinate system are fixed at creation; a recomputation is a new dataset"""
    __identifier__: ClassVar[Literal['@mikro/sparsedataset']] = '@mikro/sparsedataset'
    typename: Literal['SparseDataset'] = Field(alias='__typename', default='SparseDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsArrayDatasetDataArraysStore(HasZarrStoreAccessor, BaseModel):
    """No documentation"""
    __identifier__: ClassVar[Literal['@mikro/zarrstore']] = '@mikro/zarrstore'
    typename: Literal['ZarrStore'] = Field(alias='__typename', default='ZarrStore', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsArrayDatasetDataArrays(DataArrayTrait, BaseModel):
    """One level of a dataset's resolution pyramid: a zarr-backed array, with its own voxel-index coordinate system and a stored edge into the dataset's intrinsic space"""
    typename: Literal['DataArray'] = Field(alias='__typename', default='DataArray', exclude=True)
    id: ID
    level: int
    store: AttributePlansQueryAttributePlansHopsArrayDatasetDataArraysStore
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsArrayDataset(DatasetTrait, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    name: str
    data_arrays: tuple[AttributePlansQueryAttributePlansHopsArrayDatasetDataArrays, ...] = Field(alias='dataArrays')
    'The multiscale data arrays belonging to this dataset'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookupStore(HasParquetStoreAccesor, BaseModel):
    """No documentation"""
    __identifier__: ClassVar[Literal['@mikro/parquetstore']] = '@mikro/parquetstore'
    typename: Literal['ParquetStore'] = Field(alias='__typename', default='ParquetStore', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookupSparseArrayStore(BaseModel):
    """A sparse matrix stored as an anndata-spelled zarr group behind the S3 datalayer: `data`, `indices` and `indptr`, with the encoding, shape and chunking read from the group itself rather than declared. Its `encoding` says which axis `indptr` indexes, and so which question it answers in one contiguous read -- ask the other and there is no range to read at all."""
    __identifier__: ClassVar[Literal['@mikro/sparsestore']] = '@mikro/sparsestore'
    typename: Literal['SparseStore'] = Field(alias='__typename', default='SparseStore', exclude=True)
    id: ID
    key: str
    spec: str | None = Field(default=None)
    'The version of the `sporadik` block this store was accepted under. A spec selects how every byte in the prefix is read, so an unknown one is refused rather than guessed at'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookupSparseArray(BaseModel):
    """One stored layout of a sparse matrix: a store, and which axis its `indptr` indexes. The `DataArray` of this world and deliberately thinner -- two layouts are the same space holding the same values in a different order, so unlike a pyramid level there is no coordinate system and no edge, because there is nothing spatial to state"""
    typename: Literal['SparseArray'] = Field(alias='__typename', default='SparseArray', exclude=True)
    id: ID
    path: str
    "Where this layout sits inside the store's prefix, e.g. `layouts/csr_matrix`. Open the group at this path, not at the store root"
    indexed_axis: int = Field(alias='indexedAxis')
    "Which axis of the dataset this layout's `indptr` indexes, as a position in the declared axis order. Selecting one position along it is a single contiguous read; selecting along the other axis is a scan of everything, which is why a dataset that must answer both questions holds two of these"
    store: AttributePlansQueryAttributePlansHopsLookupSparseArrayStore
    'The store holding this layout. Both layouts of one matrix share it -- one matrix is one upload -- so `path` is what says which of them this is. Ask the store for an access grant and read the three arrays directly'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookupKeyMap(BaseModel):
    """A held id as a position along a dense array's axis: `position = held * scale + offset`. The inverse of the derivation edge that relates the array to the table whose rows the ids are. Computed in floating point, so round to the nearest position; one that is not a whole number within a small tolerance, or lies outside the axis, identifies nothing in the array: the object has no row there"""
    typename: Literal['KeyMap'] = Field(alias='__typename', default='KeyMap', exclude=True)
    scale: float
    'What the held id is multiplied by'
    offset: float
    'What is added after scaling'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookupKeyColumnsColumn(BaseModel):
    """One declared column of a table dataset: its name, dtype and role. A COORDINATE column is also an axis of the table's space"""
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    name: str
    dtype: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookupKeyColumns(BaseModel):
    """One key binding of a lookup: the sampled or passthrough value named `axis` binds the parquet column `column`. For a depth-1 plan the two names coincide by construction (a coordinate column and its derived axis are the same fact), but the worker should always bind by this pair: values live under axis names, columns live in a file, and the plan is the bridge"""
    typename: Literal['PlanKeyColumn'] = Field(alias='__typename', default='PlanKeyColumn', exclude=True)
    axis: str
    'The name the worker holds the value under: a passthrough axis of the sampled array (e.g. `t`) or an axis the sample produced (e.g. `i`)'
    column: AttributePlansQueryAttributePlansHopsLookupKeyColumnsColumn
    'The declared coordinate column this value binds, carrying the parquet column name and its dtype'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookupAttributes(BaseModel):
    """One declared column of a table dataset: its name, dtype and role. A COORDINATE column is also an axis of the table's space"""
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    name: str
    dtype: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsLookup(BaseModel):
    """The lookup half of a hop: read the rows (TABLE), the slice (SPARSE) or the dense row (ARRAY) the held value identifies. There is no statement here, deliberately -- a TABLE lookup is `keyColumns` and `attributes`, and the DuckDB statement is derived from them by the worker (`core/logic/plan_sql.py`, a standard-library-only module the client carries unchanged): `SELECT <attributes> FROM read_parquet(?) WHERE <key> = ? ...`, bound with the parquet path/URL first (from the worker's own access grant) and then the key values in `keyColumns` order; a MANY hop binds lists and selects the keys too. Do not assume one row per point: (t, i) uniqueness is a convention no unique index backs, so the worker gets rows, plural"""
    typename: Literal['LookupStep'] = Field(alias='__typename', default='LookupStep', exclude=True)
    kind: str
    'Which shape this lookup is: `TABLE` for a row of a parquet, `SPARSE` for a slice of a matrix, `ARRAY` for one position of a dense array along `keyAxis`. The fields of the other shapes are null -- a flat discriminator rather than an interface, which over these would carry nothing in common'
    store: AttributePlansQueryAttributePlansHopsLookupStore | None = Field(default=None)
    '(TABLE) The parquet store holding the rows. Ask it for an accessGrant to actually read it -- credentials and locations never appear in a plan'
    sparse_array: AttributePlansQueryAttributePlansHopsLookupSparseArray | None = Field(default=None, alias='sparseArray')
    '(SPARSE) The layout to read. Ask its `store` for an accessGrant, open the group at its `path` -- both layouts of a matrix live in one prefix, so the store alone does not say which -- then make two reads: `indptr[i:i+2]` at the id, and the range those two offsets name in `indices` and `data`. There is no SQL and no database in the path'
    key_axis: str | None = Field(default=None, alias='keyAxis')
    "(SPARSE, ARRAY) The axis the held id is bound to -- what `keyColumns` is for a table. SPARSE: **always the axis that layout's `indptr` indexes**, which is what makes the read one contiguous range; a plan is published over a layout where that holds, or not at all. ARRAY: an INDEX or CHANNEL axis of the hop's `arrayDataset`, the same at every level because such an axis is never downsampled"
    key_held: str | None = Field(default=None, alias='keyHeld')
    "(SPARSE, ARRAY) The name the worker holds the value bound to `keyAxis` under -- what `keyColumns[].axis` is for a table. Equal to `keyAxis` on a landing, where the sample produced it under the axis' name; the parent row's column name on a hop into a matrix or an array"
    value_axes: tuple[str, ...] = Field(alias='valueAxes')
    "(SPARSE) What comes back is indexed by: every position along these axes that carries a value. **Not keys** -- the client supplies nothing for them and receives all of them, which is what makes this one object's whole profile. One axis at rank two, so a returned position is a single coordinate and a row of the table that axis references; two at rank three, where a position is raveled and unravels through `sparseArray.indexOrder` into one coordinate per entry here, in order. (ARRAY) Every other axis of the array, in its own order: read all of each, at the one position along `keyAxis`"
    key_map: AttributePlansQueryAttributePlansHopsLookupKeyMap | None = Field(default=None, alias='keyMap')
    "(ARRAY) The held id as a position along `keyAxis`. A matrix axis *is* the row ids; a dense array's positions relate to them by whatever its derivation edge states (`cell_id = cell + 1`), and this is that edge already inverted. Do not re-derive it from the edge's steps. (TABLE, a SAME_ROWS hop) The held id as the target's INDEX value, when the edge between the two frames relabels it; null when the id is the same in both tables"
    key_columns: tuple[AttributePlansQueryAttributePlansHopsLookupKeyColumns, ...] = Field(alias='keyColumns')
    "(TABLE) The key bindings, in bind order: each names the value the worker holds (by axis name, or by the parent hop's column or axis name) and the parquet column it binds"
    attributes: tuple[AttributePlansQueryAttributePlansHopsLookupAttributes, ...]
    "(TABLE) What the statement selects -- every declared non-coordinate column, never `*`. A column whose `references` names another table holds row ids of that table; the plan's later hops say where they lead"
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsJoinPathTable(HasParquestStoreTrait, TableDatasetLensTrait, BaseModel):
    """A parquet-backed table whose rows are scientific records (segmented objects, localizations, cells). It owns a coordinate system whose axes are its coordinate columns, which is what makes a localization table placeable; a table with no coordinate columns enumerates its rows and its lineage edge is UNMAPPABLE. Its store, its columns and that coordinate system are fixed at creation -- only `name` and `description` can be updated, and a recomputation is a new table rather than an edit of this one. Read the rows directly from the Parquet store with a datalayer access grant rather than paginating through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsJoinPathColumn(BaseModel):
    """One declared column of a table dataset: its name, dtype and role. A COORDINATE column is also an axis of the table's space"""
    typename: Literal['Column'] = Field(alias='__typename', default='Column', exclude=True)
    name: str
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHopsJoinPath(BaseModel):
    """One hop of a join path: the column whose values identify rows of the next table"""
    typename: Literal['ColumnOptionJoinStep'] = Field(alias='__typename', default='ColumnOptionJoinStep', exclude=True)
    table: AttributePlansQueryAttributePlansHopsJoinPathTable
    'The table this hop stands in'
    column: AttributePlansQueryAttributePlansHopsJoinPathColumn
    'The column of it whose `references` identifies rows of the next table'
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlansHops(BaseModel):
    """One step of a plan's chain through record-land. `hops[0]` is the landing -- the key's own target, bound from `sample` -- and every later hop binds from the rows or slice its `parent` returned, under the name `via` states, and lands one declared reference further: a `Column.references`, a matrix axis a table identifies, the same axis walked into the matrix, or a dense array derived from a table with one of its enumerating axes mapped onto the table's row ids. Nothing hops out of an array. Execute in list order; a hop's parent always precedes it. `cardinality` says whether to bind a scalar or a list. The server describes the chain and reads nothing; the client runs it hop by hop with grants it already holds"""
    typename: Literal['Hop'] = Field(alias='__typename', default='Hop', exclude=True)
    index: int
    "This hop's position in `hops`, what a child names as its `parent`"
    parent: int | None = Field(default=None)
    'The hop whose result this one binds from. Null only on `hops[0]`, which binds from `sample`'
    cardinality: HopCardinality
    'ONE: bind each key as a scalar. MANY: bind each as a list (every position a SPARSE parent returned) and expect the keys back per row. A floor: a ONE lookup may still return several rows'
    via: AttributePlansQueryAttributePlansHopsVia | None = Field(default=None)
    "The declared reference this hop crosses. Null on `hops[0]`, whose crossing is the plan's `edge`"
    table: AttributePlansQueryAttributePlansHopsTable | None = Field(default=None)
    'The table this hop lands in: the home of its attributes and their `references`. Exactly one of `table`, `sparseDataset` and `arrayDataset` is set'
    sparse_dataset: AttributePlansQueryAttributePlansHopsSparseDataset | None = Field(default=None, alias='sparseDataset')
    'The matrix this hop lands in, when `lookup.kind` is SPARSE'
    array_dataset: AttributePlansQueryAttributePlansHopsArrayDataset | None = Field(default=None, alias='arrayDataset')
    'The dense array this hop lands in, when `lookup.kind` is ARRAY. Its `dataArrays` are the levels to read from, each with its own `store`; level 0 always has one'
    lookup: AttributePlansQueryAttributePlansHopsLookup
    'How to read what this hop lands in: the rows of a parquet, a slice of a matrix or one position of a dense array'
    join_path: tuple[AttributePlansQueryAttributePlansHopsJoinPath, ...] = Field(alias='joinPath')
    "The picker's name for this hop: the `(table, column)` reference steps from the landing table to here, exactly what a layer's `colorBys[].joinPath` stores -- so a stored colouring finds the hop that resolves it, and its key column, here. Empty on `hops[0]`, and empty once the chain has crossed a matrix, which no `joinPath` can name"
    model_config = ConfigDict(frozen=True)

class AttributePlansQueryAttributePlans(BaseModel):
    """One executable answer to 'what is under this point?': map the point along `path` if the plan is not rooted where you probed, sample the field array, then run the hops -- the landing first, then every declared reference reachable from it, each bound from the one before. Plans are discovered across the fact component -- probe a source image and the plans of the instance mask derived from it are found through the derivation edge -- but never through a registration: which claims compose is a scene's say-so, and this query has no scene. A plan takes no coordinate -- it is the same plan for every point, so fetch it once, cache it, and execute per hover locally with zero round-trips. attributePlans returns instructions, never attributes: anything that wants values runs the plan"""
    typename: Literal['AttributePlan'] = Field(alias='__typename', default='AttributePlan', exclude=True)
    edge: AttributePlansQueryAttributePlansEdge
    "The key this plan was built from: the edge whose dereferencing FIELD part gives the id. The plan's cache key is this edge's (id, version) together with every `path` step's transformation (id, version): the stores and columns of a table are written once, so a deleted or version-bumped edge -- the key, or any step on the way to it -- is the only thing that can stale what a cached plan already says. What it can *reach* still grows: a matrix or a derived array created later extends the chain without touching any of these edges, so refetch when such data arrives"
    path: tuple[AttributePlansQueryAttributePlansPath, ...]
    "The steps from the PROBED system to this plan's root (the key's input system -- equal to `sample.system` when the mask's own pixels are the map). Empty when the plan is rooted where you probed. Compose in order, inverting the flagged steps, to map a probed-space point into the space `consumes` and `passthrough` are stated in -- the same contract as `pathToWorld`. The path crosses derivations, levels, lenses and physical spaces, never a registration"
    sample: Annotated[AttributePlansQueryAttributePlansSampleBaseAnnotationSample | AttributePlansQueryAttributePlansSampleBaseArraySample | AttributePlansQueryAttributePlansSampleBaseMeshSample | AttributePlansQueryAttributePlansSampleBaseNetworkSample, Field(discriminator='typename')] | AttributePlansQueryAttributePlansSampleBaseCatchAll
    'Where the id comes from: an `ArraySample` to read at the (path-mapped) point, or a `MeshSample`/`NetworkSample`/`AnnotationSample` whose id the client already picked'
    hops: tuple[AttributePlansQueryAttributePlansHops, ...]
    "The chain, in execution order. `hops[0]` is the landing: the table or matrix the key's id keys, bound from `sample`. Each later hop crosses one declared reference from a parent hop, up to the query's `maxJoinDepth`. A client that only wants the landing reads `hops[0]`"
    model_config = ConfigDict(frozen=True)

class AttributePlansQuery(BaseModel):
    """ Every attribute plan reachable from one system: one per FIELD edge landing on a table.

 A plan is instructions, never attributes -- map along `path`, get the id from the sample
 step (read the array for an ArraySample, use the picked mesh id for a MeshSample), then
 run the `hops`: the landing first, then every declared reference reachable from it, each
 bound from the one before -- and it takes no coordinate, so a client fetches it once and
 executes it per hover locally. This selection is deliberately lean: the ids and axis
 lists that say *which* map was found, plus the key columns and attributes a worker needs
 to run each hop. Anything wanting the full table metadata queries it by id. The sample
 step is the one exception -- it spreads the whole store fragment, for the codegen reason
 noted below."""
    attribute_plans: tuple[AttributePlansQueryAttributePlans, ...] = Field(alias='attributePlans')
    'Every attribute plan reachable from one system: one per FIELD edge landing on a table, discovered across the fact component -- probe a source image and the plans of the instance mask derived from it come back, each carrying the `path` of steps from the probed system to its root. Registrations are never crossed (no scene, no world). A plan is instructions, never attributes -- map along the path, sample this array, look the value up in this parquet -- and takes no coordinate, so a client fetches it once and executes it per hover against the chunks it is already rendering. Cache it against the FIELD edge plus every path step (ids and versions); `maxDepth` bounds the discovery. Each plan is a chain of `hops`: the landing, then every declared reference reachable from it -- `Column.references` into another table, a matrix axis a table identifies, or the same axis walked into the matrix -- up to `maxJoinDepth` (default 1, at most 4; 0 is the landing alone), each bound from the hop before and executed by the client in order. `tables` keeps only the plans landing on those tables: several runs can key one source, and only the reader can say which it reads. The server reads no store and composes nothing'

    class Arguments(BaseModel):
        """Arguments for AttributePlans """
        system: ID
        max_depth: int | None = Field(validation_alias=AliasChoices('max_depth', 'maxDepth'), serialization_alias='maxDepth', default=None)
        max_join_depth: Annotated[int | None, GraphQLDefault('1')] = Field(validation_alias=AliasChoices('max_join_depth', 'maxJoinDepth'), serialization_alias='maxJoinDepth', default=None)
        tables: list[ID] | None = Field(default=None)

    class Meta:
        """Meta class for AttributePlans """
        document = 'fragment FabriksStore on FabriksStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  __typename\n}\n\nfragment KonnektionStore on KonnektionStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  attributes\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nquery AttributePlans($system: ID!, $maxDepth: Int, $maxJoinDepth: Int! = 1, $tables: [ID!]) {\n  attributePlans(\n    system: $system\n    maxDepth: $maxDepth\n    maxJoinDepth: $maxJoinDepth\n    tables: $tables\n  ) {\n    edge {\n      id\n      kind\n      name\n      version\n      validity\n      inputAxes\n      outputAxes\n      input {\n        id\n        name\n        __typename\n      }\n      output {\n        id\n        name\n        __typename\n      }\n      __typename\n    }\n    path {\n      inverted\n      transformation {\n        id\n        kind\n        version\n        __typename\n      }\n      __typename\n    }\n    sample {\n      consumes\n      produces\n      passthrough\n      system {\n        id\n        name\n        __typename\n      }\n      ... on ArraySample {\n        store {\n          ...ZarrStore\n        }\n      }\n      ... on MeshSample {\n        store {\n          ...FabriksStore\n        }\n      }\n      ... on NetworkSample {\n        store {\n          ...KonnektionStore\n        }\n      }\n      ... on AnnotationSample {\n        collection {\n          id\n        }\n      }\n      __typename\n    }\n    hops {\n      index\n      parent\n      cardinality\n      via {\n        column {\n          name\n          dtype\n          __typename\n        }\n        axis\n        __typename\n      }\n      table {\n        id\n        name\n        __typename\n      }\n      sparseDataset {\n        id\n        name\n        __typename\n      }\n      arrayDataset {\n        id\n        name\n        dataArrays {\n          id\n          level\n          store {\n            id\n            key\n            __typename\n          }\n          __typename\n        }\n        __typename\n      }\n      lookup {\n        kind\n        store {\n          id\n          key\n          __typename\n        }\n        sparseArray {\n          id\n          path\n          indexedAxis\n          store {\n            id\n            key\n            spec\n            __typename\n          }\n          __typename\n        }\n        keyAxis\n        keyHeld\n        valueAxes\n        keyMap {\n          scale\n          offset\n          __typename\n        }\n        keyColumns {\n          axis\n          column {\n            name\n            dtype\n            __typename\n          }\n          __typename\n        }\n        attributes {\n          name\n          dtype\n          __typename\n        }\n        __typename\n      }\n      joinPath {\n        table {\n          id\n          __typename\n        }\n        column {\n          name\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n}'

class GetChartQuery(BaseModel):
    """No documentation found for this operation."""
    chart: Chart
    'Get a single chart by ID'

    class Arguments(BaseModel):
        """Arguments for GetChart """
        id: ID

    class Meta:
        """Meta class for GetChart """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Chart on Chart {\n  descriptors\n  id\n  name\n  description\n  layout\n  axis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  layers {\n    ...ChartLayer\n    __typename\n  }\n  __typename\n}\n\nquery GetChart($id: ID!) {\n  chart(id: $id) {\n    ...Chart\n    __typename\n  }\n}'

class SearchChartsQueryOptions(ChartTrait, BaseModel):
    """A composition that shows **how much**: values drawn as position. The counterpart of a scene, which shows **where**: in a scene every screen axis is a world axis, data is placed by the graph's edges and values are drawn as appearance (a colour, a size); in a chart at most one axis is drawn from the world and every other position is a value. Every chart has a world -- the domain its layers' rows live in -- and every layer is placed into it. An **AXIS** chart draws its world, one metric axis with a unit, and lays TRACE, SERIES and ANNOTATION layers along it: a timelapse's intensity against `t`. A **VALUES** chart does not draw its world, which says whose rows -- a table's space, usually its INDEX axis -- and its POINTS and DISTRIBUTION layers draw those rows at the values of the columns they name: nuclei at `area` against `volume`, a histogram of `area` per `condition`. Two layers in one VALUES world are about the same rows (a table and the PCA derived from it). The same table lens may be drawn as a scene, at its `(y, x)` coloured by `area`, and as a chart at `(area, volume)`. A chart names data through lenses and owns none of it; if rotating its view would mix units, it is a chart, and if it would not, a scene"""
    __identifier__: ClassVar[Literal['@mikro/chart']] = '@mikro/chart'
    typename: Literal['Chart'] = Field(alias='__typename', default='Chart', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchChartsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchChartsQueryOptions, ...]
    'List charts (compositions of data laid out along one metric axis)'

    class Arguments(BaseModel):
        """Arguments for SearchCharts """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchCharts """
        document = 'query SearchCharts($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: charts(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class ListChartsQuery(BaseModel):
    """No documentation found for this operation."""
    charts: tuple[Chart, ...]
    'List charts (compositions of data laid out along one metric axis)'

    class Arguments(BaseModel):
        """Arguments for ListCharts """
        filters: ChartFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListCharts """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Chart on Chart {\n  descriptors\n  id\n  name\n  description\n  layout\n  axis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  layers {\n    ...ChartLayer\n    __typename\n  }\n  __typename\n}\n\nquery ListCharts($filters: ChartFilter, $pagination: OffsetPaginationInput) {\n  charts(filters: $filters, pagination: $pagination) {\n    ...Chart\n    __typename\n  }\n}'

class GetChartLayerQueryChartLayerBase(BaseModel):
    """A layer drawn in a chart. It carries view state only. A placed layer's position along the chart's axis -- `pathToWorld`, `asAffine`, `alongAxis`, `placement`, `placementValidity`, `placementInvariance` -- is derived from the graph on read and stored nowhere, so refining one registration moves every layer that looks through it. A value layer is placed the same way -- its rows into the chart's world, which says they are the same rows as the others' -- and drawn at the values of the columns it names. The concrete kind says what the layer reads: TraceChartLayer an array, SeriesChartLayer a table's value column, AnnotationChartLayer drawn marks -- along the chart's axis -- and PointsChartLayer and DistributionChartLayer a table's columns, by their values -- the kind says which, and one chart may hold both"""
    model_config = ConfigDict(frozen=True)

class GetChartLayerQueryChartLayerBaseAnnotationChartLayer(ChartLayerAnnotationChartLayer, GetChartLayerQueryChartLayerBase, BaseModel):
    """A layer that draws an annotation collection's marks in a chart. One layer per collection: per-mark styling lives on the annotations themselves"""
    typename: Literal['AnnotationChartLayer'] = Field(alias='__typename', default='AnnotationChartLayer', exclude=True)

class GetChartLayerQueryChartLayerBaseDistributionChartLayer(ChartLayerDistributionChartLayer, GetChartLayerQueryChartLayerBase, BaseModel):
    """A layer that summarises the values of one column of a table lens' rows: a HISTOGRAM (`bins`) or a BOX, over every row or once per value of `groupColumn` -- a condition, a cluster, a long-form channel. The rows are placed in the chart's world; their values are the horizontal axis. Example: the `area` of nuclei, one histogram per `condition`"""
    typename: Literal['DistributionChartLayer'] = Field(alias='__typename', default='DistributionChartLayer', exclude=True)

class GetChartLayerQueryChartLayerBasePointsChartLayer(ChartLayerPointsChartLayer, GetChartLayerQueryChartLayerBase, BaseModel):
    """A layer that draws a table lens' rows at the values of its columns: each row a point at (`xColumn`, `yColumn`), and at `zColumn` too for depth -- a scatter. The rows are placed in the chart's world -- whose rows -- and drawn at their values: the position is the measurement, read from the row. A row with a null in a named column is not drawn. MARKERS, or a LINE through the rows sorted along x. Example: nuclei at (`area`, `volume`), through a lens that keeps `area >= 50`"""
    typename: Literal['PointsChartLayer'] = Field(alias='__typename', default='PointsChartLayer', exclude=True)

class GetChartLayerQueryChartLayerBaseSeriesChartLayer(ChartLayerSeriesChartLayer, GetChartLayerQueryChartLayerBase, BaseModel):
    """A layer that reads one numeric column of a table against a coordinate column. The value column is the layer's; the coordinate column is the graph's -- whichever of the table's coordinate columns its registration lays along the chart's axis"""
    typename: Literal['SeriesChartLayer'] = Field(alias='__typename', default='SeriesChartLayer', exclude=True)

class GetChartLayerQueryChartLayerBaseTraceChartLayer(ChartLayerTraceChartLayer, GetChartLayerQueryChartLayerBase, BaseModel):
    """A layer that reads an array along one axis. Its lens leaves one metric axis free -- `alongAxis`, laid along the chart -- and optionally one enumerating axis, `seriesAxis`, drawn as one line per position. Whether it is drawn as a line, markers, both or steps is `mark`"""
    typename: Literal['TraceChartLayer'] = Field(alias='__typename', default='TraceChartLayer', exclude=True)

class GetChartLayerQueryChartLayerBaseCatchAll(ChartLayerCatch, GetChartLayerQueryChartLayerBase, BaseModel):
    """Catch all class for GetChartLayerQueryChartLayerBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetChartLayerQuery(BaseModel):
    """No documentation found for this operation."""
    chart_layer: Annotated[GetChartLayerQueryChartLayerBaseAnnotationChartLayer | GetChartLayerQueryChartLayerBaseDistributionChartLayer | GetChartLayerQueryChartLayerBasePointsChartLayer | GetChartLayerQueryChartLayerBaseSeriesChartLayer | GetChartLayerQueryChartLayerBaseTraceChartLayer, Field(discriminator='typename')] | GetChartLayerQueryChartLayerBaseCatchAll = Field(alias='chartLayer')
    'Get a single chart layer by ID'

    class Arguments(BaseModel):
        """Arguments for GetChartLayer """
        id: ID

    class Meta:
        """Meta class for GetChartLayer """
        document = 'fragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nquery GetChartLayer($id: ID!) {\n  chartLayer(id: $id) {\n    ...ChartLayer\n    __typename\n  }\n}'

class ChartLayersQueryChartLayersBase(BaseModel):
    """A layer drawn in a chart. It carries view state only. A placed layer's position along the chart's axis -- `pathToWorld`, `asAffine`, `alongAxis`, `placement`, `placementValidity`, `placementInvariance` -- is derived from the graph on read and stored nowhere, so refining one registration moves every layer that looks through it. A value layer is placed the same way -- its rows into the chart's world, which says they are the same rows as the others' -- and drawn at the values of the columns it names. The concrete kind says what the layer reads: TraceChartLayer an array, SeriesChartLayer a table's value column, AnnotationChartLayer drawn marks -- along the chart's axis -- and PointsChartLayer and DistributionChartLayer a table's columns, by their values -- the kind says which, and one chart may hold both"""
    model_config = ConfigDict(frozen=True)

class ChartLayersQueryChartLayersBaseAnnotationChartLayer(ChartLayerAnnotationChartLayer, ChartLayersQueryChartLayersBase, BaseModel):
    """A layer that draws an annotation collection's marks in a chart. One layer per collection: per-mark styling lives on the annotations themselves"""
    typename: Literal['AnnotationChartLayer'] = Field(alias='__typename', default='AnnotationChartLayer', exclude=True)

class ChartLayersQueryChartLayersBaseDistributionChartLayer(ChartLayerDistributionChartLayer, ChartLayersQueryChartLayersBase, BaseModel):
    """A layer that summarises the values of one column of a table lens' rows: a HISTOGRAM (`bins`) or a BOX, over every row or once per value of `groupColumn` -- a condition, a cluster, a long-form channel. The rows are placed in the chart's world; their values are the horizontal axis. Example: the `area` of nuclei, one histogram per `condition`"""
    typename: Literal['DistributionChartLayer'] = Field(alias='__typename', default='DistributionChartLayer', exclude=True)

class ChartLayersQueryChartLayersBasePointsChartLayer(ChartLayerPointsChartLayer, ChartLayersQueryChartLayersBase, BaseModel):
    """A layer that draws a table lens' rows at the values of its columns: each row a point at (`xColumn`, `yColumn`), and at `zColumn` too for depth -- a scatter. The rows are placed in the chart's world -- whose rows -- and drawn at their values: the position is the measurement, read from the row. A row with a null in a named column is not drawn. MARKERS, or a LINE through the rows sorted along x. Example: nuclei at (`area`, `volume`), through a lens that keeps `area >= 50`"""
    typename: Literal['PointsChartLayer'] = Field(alias='__typename', default='PointsChartLayer', exclude=True)

class ChartLayersQueryChartLayersBaseSeriesChartLayer(ChartLayerSeriesChartLayer, ChartLayersQueryChartLayersBase, BaseModel):
    """A layer that reads one numeric column of a table against a coordinate column. The value column is the layer's; the coordinate column is the graph's -- whichever of the table's coordinate columns its registration lays along the chart's axis"""
    typename: Literal['SeriesChartLayer'] = Field(alias='__typename', default='SeriesChartLayer', exclude=True)

class ChartLayersQueryChartLayersBaseTraceChartLayer(ChartLayerTraceChartLayer, ChartLayersQueryChartLayersBase, BaseModel):
    """A layer that reads an array along one axis. Its lens leaves one metric axis free -- `alongAxis`, laid along the chart -- and optionally one enumerating axis, `seriesAxis`, drawn as one line per position. Whether it is drawn as a line, markers, both or steps is `mark`"""
    typename: Literal['TraceChartLayer'] = Field(alias='__typename', default='TraceChartLayer', exclude=True)

class ChartLayersQueryChartLayersBaseCatchAll(ChartLayerCatch, ChartLayersQueryChartLayersBase, BaseModel):
    """Catch all class for ChartLayersQueryChartLayersBase"""
    typename: str = Field(alias='__typename', exclude=True)

class ChartLayersQuery(BaseModel):
    """No documentation found for this operation."""
    chart_layers: tuple[Annotated[ChartLayersQueryChartLayersBaseAnnotationChartLayer | ChartLayersQueryChartLayersBaseDistributionChartLayer | ChartLayersQueryChartLayersBasePointsChartLayer | ChartLayersQueryChartLayersBaseSeriesChartLayer | ChartLayersQueryChartLayersBaseTraceChartLayer, Field(discriminator='typename')] | ChartLayersQueryChartLayersBaseCatchAll, ...] = Field(alias='chartLayers')
    'List layers drawn in charts (a heterogeneous list of layer kinds)'

    class Arguments(BaseModel):
        """Arguments for ChartLayers """
        filters: ChartLayerFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ChartLayers """
        document = 'fragment ChartLayer on ChartLayer {\n  id\n  kind\n  name\n  chart {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  color\n  alongAxis\n  placement\n  placementValidity\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    fields {\n      outputAxis\n      inner\n      base\n      component\n      scale\n      offset\n      inputAxis\n      innerScale\n      innerOffset\n      dataset {\n        id\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  ... on TraceChartLayer {\n    lens {\n      id\n      dataset {\n        id\n        name\n      }\n    }\n    seriesAxis\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on SeriesChartLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    valueColumn\n    coordinateColumn\n    valueUnit\n    mark\n    lineWidth\n    markerSize\n    markerShape\n  }\n  ... on PointsChartLayer {\n    pointsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    pointsTable: tableDataset {\n      id\n      name\n    }\n    xColumn\n    yColumn\n    zColumn\n    xUnit\n    yUnit\n    zUnit\n    pointsMark: mark\n    pointsLineWidth: lineWidth\n    pointsMarkerSize: markerSize\n    pointsMarkerShape: markerShape\n  }\n  ... on DistributionChartLayer {\n    distributionLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    distributionTable: tableDataset {\n      id\n      name\n    }\n    distributionValueColumn: valueColumn\n    distributionLineWidth: lineWidth\n    groupColumn\n    bins\n    distributionValueUnit: valueUnit\n    distributionMark: mark\n  }\n  ... on AnnotationChartLayer {\n    annotationLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    annotationCollection {\n      id\n      name\n    }\n  }\n  __typename\n}\n\nquery ChartLayers($filters: ChartLayerFilter, $pagination: OffsetPaginationInput) {\n  chartLayers(filters: $filters, pagination: $pagination) {\n    ...ChartLayer\n    __typename\n  }\n}'

class GetCollaborationQuery(BaseModel):
    """No documentation found for this operation."""
    collaboration: Collaboration
    "Get what mikro holds in a collaboration, by its key (lok's)"

    class Arguments(BaseModel):
        """Arguments for GetCollaboration """
        key: ID

    class Meta:
        """Meta class for GetCollaboration """
        document = 'fragment Collaboration on Collaboration {\n  id\n  key\n  name\n  description\n  createdAt\n  itemCount\n  __typename\n}\n\nquery GetCollaboration($key: ID!) {\n  collaboration(key: $key) {\n    ...Collaboration\n    __typename\n  }\n}'

class ListCollaborationsQuery(BaseModel):
    """No documentation found for this operation."""
    collaborations: tuple[Collaboration, ...]
    "List the organization's collaborations: what a guest granted one sees of it (a guest: the collaborations granted to them)"

    class Arguments(BaseModel):
        """Arguments for ListCollaborations """
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListCollaborations """
        document = 'fragment Collaboration on Collaboration {\n  id\n  key\n  name\n  description\n  createdAt\n  itemCount\n  __typename\n}\n\nquery ListCollaborations($pagination: OffsetPaginationInput) {\n  collaborations(pagination: $pagination) {\n    ...Collaboration\n    __typename\n  }\n}'

class LabelColorByOptionsQuery(BaseModel):
    """ Rooted on a lens -- what a label layer over that lens can be coloured by."""
    label_color_by_options: tuple[ColorByOption, ...] = Field(alias='labelColorByOptions')
    "Every column a mask's objects can be coloured or filtered by: `colorByOptions` rooted on the lens a label layer renders instead of on a mesh collection, and the same answer for the same reason -- a mask's pixel values dereference into a table by exactly the FIELD edge a collection's ids do, so the walk, the measure-vs-categorical rule and the `joinPath` to pass back are one. **The set this returns is exactly the set `createLabelLayer(render: {colorBys: ...})` and `filterBys` accept.** The columns' *values* are not here: a picker wanting a class list or a numeric range reads them from the parquet it already has an `accessGrant` for"

    class Arguments(BaseModel):
        """Arguments for LabelColorByOptions """
        lens: ID
        filters: ColumnOptionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)
        max_join_depth: Annotated[int | None, GraphQLDefault('1')] = Field(validation_alias=AliasChoices('max_join_depth', 'maxJoinDepth'), serialization_alias='maxJoinDepth', default=None)

    class Meta:
        """Meta class for LabelColorByOptions """
        document = 'fragment ColumnOptionJoinStep on ColumnOptionJoinStep {\n  table {\n    id\n    name\n    __typename\n  }\n  column {\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment ColorByOption on ColorByOption {\n  table {\n    id\n    name\n    __typename\n  }\n  sparseDataset {\n    id\n    name\n    __typename\n  }\n  axes\n  graphAttribute\n  target\n  column {\n    id\n    name\n    dtype\n    role\n    unit\n    longName\n    description\n    __typename\n  }\n  control\n  joinPath {\n    ...ColumnOptionJoinStep\n    __typename\n  }\n  __typename\n}\n\nquery LabelColorByOptions($lens: ID!, $filters: ColumnOptionFilter, $pagination: OffsetPaginationInput, $maxJoinDepth: Int! = 1) {\n  labelColorByOptions(\n    lens: $lens\n    filters: $filters\n    pagination: $pagination\n    maxJoinDepth: $maxJoinDepth\n  ) {\n    ...ColorByOption\n    __typename\n  }\n}'

class LabelFilterByOptionsQuery(BaseModel):
    """No documentation found for this operation."""
    label_filter_by_options: tuple[FilterByOption, ...] = Field(alias='labelFilterByOptions')
    "Every column a mask's objects can be filtered by -- **the same set `labelColorByOptions` returns**, under the name that reads right where a rule is being authored. One relation, one walk, two names, exactly as `filterByOptions` pairs with `colorByOptions` over a collection: what differs is what a control *means*, since MEASURE takes a `min`/`max` bound here and a colormap there. Everything returned is something `createLabelLayer(render: {filterBys: ...})` accepts"

    class Arguments(BaseModel):
        """Arguments for LabelFilterByOptions """
        lens: ID
        filters: ColumnOptionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)
        max_join_depth: Annotated[int | None, GraphQLDefault('1')] = Field(validation_alias=AliasChoices('max_join_depth', 'maxJoinDepth'), serialization_alias='maxJoinDepth', default=None)

    class Meta:
        """Meta class for LabelFilterByOptions """
        document = 'fragment ColumnOptionJoinStep on ColumnOptionJoinStep {\n  table {\n    id\n    name\n    __typename\n  }\n  column {\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment FilterByOption on FilterByOption {\n  table {\n    id\n    name\n    __typename\n  }\n  sparseDataset {\n    id\n    name\n    __typename\n  }\n  axes\n  graphAttribute\n  column {\n    id\n    name\n    dtype\n    role\n    unit\n    longName\n    description\n    __typename\n  }\n  control\n  joinPath {\n    ...ColumnOptionJoinStep\n    __typename\n  }\n  __typename\n}\n\nquery LabelFilterByOptions($lens: ID!, $filters: ColumnOptionFilter, $pagination: OffsetPaginationInput, $maxJoinDepth: Int! = 1) {\n  labelFilterByOptions(\n    lens: $lens\n    filters: $filters\n    pagination: $pagination\n    maxJoinDepth: $maxJoinDepth\n  ) {\n    ...FilterByOption\n    __typename\n  }\n}'

class ColorByOptionsQuery(BaseModel):
    """ Rooted on a mesh collection -- the same walk and the same answer for a mesh layer."""
    color_by_options: tuple[ColorByOption, ...] = Field(alias='colorByOptions')
    "Every column a mesh collection's objects can be coloured or filtered by: one entry per (joinPath, table, column), with the control its declared role admits. **The set this returns is exactly the set `createMeshLayer(colorBys:)` and `filterBys` accept** -- same reachability walk, same measure-vs-categorical rule -- which is what makes it an options query rather than a suggestion. Distinct from `attributePlans`, which answers a different question (how to execute a lookup per hover) over a different set: it walks the whole fact component and returns plans rooted at a source mask that mesh ids cannot execute, drops tables the write path accepts, and fails outright on a storeless array. Both pickers read these same options, because both branch on the same split. `joinPath` follows `references` from table to table -- pass an option's path back verbatim to select it. The columns' *values* are not here: a picker wanting a class list or a numeric range reads them from the parquet it already has an `accessGrant` for"

    class Arguments(BaseModel):
        """Arguments for ColorByOptions """
        mesh_collection: ID = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection')
        filters: ColumnOptionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)
        max_join_depth: Annotated[int | None, GraphQLDefault('1')] = Field(validation_alias=AliasChoices('max_join_depth', 'maxJoinDepth'), serialization_alias='maxJoinDepth', default=None)

    class Meta:
        """Meta class for ColorByOptions """
        document = 'fragment ColumnOptionJoinStep on ColumnOptionJoinStep {\n  table {\n    id\n    name\n    __typename\n  }\n  column {\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment ColorByOption on ColorByOption {\n  table {\n    id\n    name\n    __typename\n  }\n  sparseDataset {\n    id\n    name\n    __typename\n  }\n  axes\n  graphAttribute\n  target\n  column {\n    id\n    name\n    dtype\n    role\n    unit\n    longName\n    description\n    __typename\n  }\n  control\n  joinPath {\n    ...ColumnOptionJoinStep\n    __typename\n  }\n  __typename\n}\n\nquery ColorByOptions($meshCollection: ID!, $filters: ColumnOptionFilter, $pagination: OffsetPaginationInput, $maxJoinDepth: Int! = 1) {\n  colorByOptions(\n    meshCollection: $meshCollection\n    filters: $filters\n    pagination: $pagination\n    maxJoinDepth: $maxJoinDepth\n  ) {\n    ...ColorByOption\n    __typename\n  }\n}'

class FilterByOptionsQuery(BaseModel):
    """No documentation found for this operation."""
    filter_by_options: tuple[FilterByOption, ...] = Field(alias='filterByOptions')
    "Every column a mesh collection's objects can be filtered by -- **the same set `colorByOptions` returns**, under the name that reads right where a rule is being authored. One relation, one walk, two names: a colouring and a rule reach the same column through the same join and branch on the same measure-vs-categorical split, so two different sets would mean one of them was wrong. What differs is what a control *means*: MEASURE takes a `min`/`max` bound here and a colormap there. Same arguments, same `joinPath` to pass back, same invariant -- everything returned is something `createMeshLayer(filterBys:)` accepts"

    class Arguments(BaseModel):
        """Arguments for FilterByOptions """
        mesh_collection: ID = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection')
        filters: ColumnOptionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)
        max_join_depth: Annotated[int | None, GraphQLDefault('1')] = Field(validation_alias=AliasChoices('max_join_depth', 'maxJoinDepth'), serialization_alias='maxJoinDepth', default=None)

    class Meta:
        """Meta class for FilterByOptions """
        document = 'fragment ColumnOptionJoinStep on ColumnOptionJoinStep {\n  table {\n    id\n    name\n    __typename\n  }\n  column {\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment FilterByOption on FilterByOption {\n  table {\n    id\n    name\n    __typename\n  }\n  sparseDataset {\n    id\n    name\n    __typename\n  }\n  axes\n  graphAttribute\n  column {\n    id\n    name\n    dtype\n    role\n    unit\n    longName\n    description\n    __typename\n  }\n  control\n  joinPath {\n    ...ColumnOptionJoinStep\n    __typename\n  }\n  __typename\n}\n\nquery FilterByOptions($meshCollection: ID!, $filters: ColumnOptionFilter, $pagination: OffsetPaginationInput, $maxJoinDepth: Int! = 1) {\n  filterByOptions(\n    meshCollection: $meshCollection\n    filters: $filters\n    pagination: $pagination\n    maxJoinDepth: $maxJoinDepth\n  ) {\n    ...FilterByOption\n    __typename\n  }\n}'

class NetworkColorByOptionsQuery(BaseModel):
    """ Rooted on a network collection -- what a network layer over it can be coloured by. The one
 options list with a third arm: `graphAttribute` names a per-node value the collection itself
 carries (strahler, degree, depth, component, a writer's own column, `radius` when the
 encoding stores one), present exactly when `table`, `column` and `sparseDataset` are null.
 Pass it back as `colorBys[].attribute` with `kind: GRAPH`. The COLUMN half is rooted at
 depth zero server-side: only tables keyed by this collection's *object* ids are offered."""
    network_color_by_options: tuple[ColorByOption, ...] = Field(alias='networkColorByOptions')
    "Everything a network layer over one collection can be coloured or filtered by. **The set this returns is exactly the set `createNetworkLayer(colorBys:)` and `filterBys` accept.** Two halves in one list: the GRAPH options first -- the per-node values the collection itself carries (Strahler order, degree, depth, component, a stored radius, a writer's own column), named by `graphAttribute` and always MEASURE -- then the COLUMN and SPARSE options from the shared reachability walk, rooted at depth zero so only tables keyed by this collection's **object** ids (via `createTableDataset(keyedBy: {kind: NETWORK_COLLECTION})`) are offered; the wider fact walk would offer the source image's mask-keyed tables, joins an object id cannot execute. Same arguments, same `joinPath` to pass back, same no-values rule as every other options query"

    class Arguments(BaseModel):
        """Arguments for NetworkColorByOptions """
        network_collection: ID = Field(validation_alias=AliasChoices('network_collection', 'networkCollection'), serialization_alias='networkCollection')
        filters: ColumnOptionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)
        max_join_depth: Annotated[int | None, GraphQLDefault('1')] = Field(validation_alias=AliasChoices('max_join_depth', 'maxJoinDepth'), serialization_alias='maxJoinDepth', default=None)

    class Meta:
        """Meta class for NetworkColorByOptions """
        document = 'fragment ColumnOptionJoinStep on ColumnOptionJoinStep {\n  table {\n    id\n    name\n    __typename\n  }\n  column {\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment ColorByOption on ColorByOption {\n  table {\n    id\n    name\n    __typename\n  }\n  sparseDataset {\n    id\n    name\n    __typename\n  }\n  axes\n  graphAttribute\n  target\n  column {\n    id\n    name\n    dtype\n    role\n    unit\n    longName\n    description\n    __typename\n  }\n  control\n  joinPath {\n    ...ColumnOptionJoinStep\n    __typename\n  }\n  __typename\n}\n\nquery NetworkColorByOptions($networkCollection: ID!, $filters: ColumnOptionFilter, $pagination: OffsetPaginationInput, $maxJoinDepth: Int! = 1) {\n  networkColorByOptions(\n    networkCollection: $networkCollection\n    filters: $filters\n    pagination: $pagination\n    maxJoinDepth: $maxJoinDepth\n  ) {\n    ...ColorByOption\n    __typename\n  }\n}'

class NetworkFilterByOptionsQuery(BaseModel):
    """No documentation found for this operation."""
    network_filter_by_options: tuple[FilterByOption, ...] = Field(alias='networkFilterByOptions')
    'Everything a network layer over one collection can be filtered by -- **the same set `networkColorByOptions` returns**, under the name that reads right where a rule is being authored. A GRAPH option is the one whose rule is per node: `min`/`max` bounds over Strahler order, degree or a radius hide individual nodes and segments, where a COLUMN or SPARSE rule keeps or drops whole objects. Everything returned is something `createNetworkLayer(filterBys:)` accepts'

    class Arguments(BaseModel):
        """Arguments for NetworkFilterByOptions """
        network_collection: ID = Field(validation_alias=AliasChoices('network_collection', 'networkCollection'), serialization_alias='networkCollection')
        filters: ColumnOptionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)
        max_join_depth: Annotated[int | None, GraphQLDefault('1')] = Field(validation_alias=AliasChoices('max_join_depth', 'maxJoinDepth'), serialization_alias='maxJoinDepth', default=None)

    class Meta:
        """Meta class for NetworkFilterByOptions """
        document = 'fragment ColumnOptionJoinStep on ColumnOptionJoinStep {\n  table {\n    id\n    name\n    __typename\n  }\n  column {\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment FilterByOption on FilterByOption {\n  table {\n    id\n    name\n    __typename\n  }\n  sparseDataset {\n    id\n    name\n    __typename\n  }\n  axes\n  graphAttribute\n  column {\n    id\n    name\n    dtype\n    role\n    unit\n    longName\n    description\n    __typename\n  }\n  control\n  joinPath {\n    ...ColumnOptionJoinStep\n    __typename\n  }\n  __typename\n}\n\nquery NetworkFilterByOptions($networkCollection: ID!, $filters: ColumnOptionFilter, $pagination: OffsetPaginationInput, $maxJoinDepth: Int! = 1) {\n  networkFilterByOptions(\n    networkCollection: $networkCollection\n    filters: $filters\n    pagination: $pagination\n    maxJoinDepth: $maxJoinDepth\n  ) {\n    ...FilterByOption\n    __typename\n  }\n}'

class AnnotationColorByOptionsQueryAnnotationCollection(BaseModel):
    """A named set of human-drawn annotations, owning the coordinate system they are drawn in. The CRUD counterpart of a table dataset's machine-produced rows: shapes a person draws and edits, sharing one drawing space and one registration story"""
    __identifier__: ClassVar[Literal['@mikro/annotationcollection']] = '@mikro/annotationcollection'
    typename: Literal['AnnotationCollection'] = Field(alias='__typename', default='AnnotationCollection', exclude=True)
    color_by_options: tuple[ColorByOption, ...] = Field(alias='colorByOptions')
    'Every column an annotation layer over this collection can be coloured by -- the same set `createAnnotationLayer(colorBys:)` accepts: tables this collection keys, never tables keyed by what the shapes were drawn over'
    model_config = ConfigDict(frozen=True)

class AnnotationColorByOptionsQuery(BaseModel):
    """ What an annotation layer over this collection may be coloured by: the tables it keys."""
    annotation_collection: AnnotationColorByOptionsQueryAnnotationCollection = Field(alias='annotationCollection')
    'Get a single annotation collection by ID'

    class Arguments(BaseModel):
        """Arguments for AnnotationColorByOptions """
        collection: ID
        max_join_depth: Annotated[int | None, GraphQLDefault('1')] = Field(validation_alias=AliasChoices('max_join_depth', 'maxJoinDepth'), serialization_alias='maxJoinDepth', default=None)

    class Meta:
        """Meta class for AnnotationColorByOptions """
        document = 'fragment ColumnOptionJoinStep on ColumnOptionJoinStep {\n  table {\n    id\n    name\n    __typename\n  }\n  column {\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment ColorByOption on ColorByOption {\n  table {\n    id\n    name\n    __typename\n  }\n  sparseDataset {\n    id\n    name\n    __typename\n  }\n  axes\n  graphAttribute\n  target\n  column {\n    id\n    name\n    dtype\n    role\n    unit\n    longName\n    description\n    __typename\n  }\n  control\n  joinPath {\n    ...ColumnOptionJoinStep\n    __typename\n  }\n  __typename\n}\n\nquery AnnotationColorByOptions($collection: ID!, $maxJoinDepth: Int! = 1) {\n  annotationCollection(id: $collection) {\n    colorByOptions(maxJoinDepth: $maxJoinDepth) {\n      ...ColorByOption\n      __typename\n    }\n    __typename\n  }\n}'

class CommentsForQuery(BaseModel):
    """No documentation found for this operation."""
    comments_for: tuple[CommentThread, ...] = Field(alias='commentsFor')
    'The threads on an object (an entity, kind, event, protocol, project, dataset, annotation or collection), oldest first: comments answering none, each with its replies. `resolved` keeps open (false) or resolved (true) ones'

    class Arguments(BaseModel):
        """Arguments for CommentsFor """
        identifier: str
        object: ID
        resolved: bool | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for CommentsFor """
        document = 'fragment Comment on Comment {\n  id\n  identifier\n  object\n  descendants\n  text\n  author\n  mentions\n  parent\n  createdAt\n  editedAt\n  resolvedAt\n  resolvedBy\n  __typename\n}\n\nfragment CommentThread on Comment {\n  ...Comment\n  replies {\n    ...Comment\n    __typename\n  }\n  __typename\n}\n\nquery CommentsFor($identifier: String!, $object: ID!, $resolved: Boolean, $pagination: OffsetPaginationInput) {\n  commentsFor(\n    identifier: $identifier\n    object: $object\n    resolved: $resolved\n    pagination: $pagination\n  ) {\n    ...CommentThread\n    __typename\n  }\n}'

class MentioningMeQuery(BaseModel):
    """No documentation found for this operation."""
    mentioning_me: tuple[Comment, ...] = Field(alias='mentioningMe')
    'The comments mentioning the caller, newest first'

    class Arguments(BaseModel):
        """Arguments for MentioningMe """
        resolved: bool | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for MentioningMe """
        document = 'fragment Comment on Comment {\n  id\n  identifier\n  object\n  descendants\n  text\n  author\n  mentions\n  parent\n  createdAt\n  editedAt\n  resolvedAt\n  resolvedBy\n  __typename\n}\n\nquery MentioningMe($resolved: Boolean, $pagination: OffsetPaginationInput) {\n  mentioningMe(resolved: $resolved, pagination: $pagination) {\n    ...Comment\n    __typename\n  }\n}'

class GetCoordinateGraphQueryCoordinateGraphTransformationsBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    model_config = ConfigDict(frozen=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseAffineTransformation(TransformationAffineTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseByDimensionTransformation(TransformationByDimensionTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseIdentityTransformation(TransformationIdentityTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseMapAxisTransformation(TransformationMapAxisTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseRotationTransformation(TransformationRotationTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseScaleTransformation(TransformationScaleTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseSequenceTransformation(TransformationSequenceTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseTranslationTransformation(TransformationTranslationTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseUnmappableTransformation(TransformationUnmappableTransformation, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class GetCoordinateGraphQueryCoordinateGraphTransformationsBaseCatchAll(TransformationCatch, GetCoordinateGraphQueryCoordinateGraphTransformationsBase, BaseModel):
    """Catch all class for GetCoordinateGraphQueryCoordinateGraphTransformationsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetCoordinateGraphQueryCoordinateGraph(BaseModel):
    """The connected component of the coordinate graph around one system: every coordinate system it relates to, and every edge between them. Reachability is undirected -- an edge pointing *into* the system you started from (the edge into a physical space, say) relates to it just as much as one pointing out -- but every edge is returned in its true stored direction, so composing a path is still the client's job and still needs the inversions flagged"""
    typename: Literal['CoordinateGraph'] = Field(alias='__typename', default='CoordinateGraph', exclude=True)
    root: CoordinateSystem
    'The coordinate system the walk started from'
    systems: tuple[CoordinateSystem, ...]
    'Every coordinate system reachable from the root, the root included, ordered by ID'
    transformations: tuple[Annotated[GetCoordinateGraphQueryCoordinateGraphTransformationsBaseAffineTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseByDimensionTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseIdentityTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseMapAxisTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseRotationTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseScaleTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseSequenceTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseTranslationTransformation | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseUnmappableTransformation, Field(discriminator='typename')] | GetCoordinateGraphQueryCoordinateGraphTransformationsBaseCatchAll, ...]
    "Every edge with both endpoints in `systems`, ordered by ID. A SEQUENCE's steps are part of their edge, not edges of their own"
    model_config = ConfigDict(frozen=True)

class GetCoordinateGraphQuery(BaseModel):
    """No documentation found for this operation."""
    coordinate_graph: GetCoordinateGraphQueryCoordinateGraph = Field(alias='coordinateGraph')
    "Walk the coordinate graph out from one system: every coordinate system it reaches and every edge between them. Reachability is undirected (an edge pointing into the system relates to it as much as one pointing out), the edges keep their true direction, and nothing is composed -- what the list queries cannot answer is 'which edges relate to *this* one', because relatedness is transitive and a filter is not"

    class Arguments(BaseModel):
        """Arguments for GetCoordinateGraph """
        coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem')
        max_depth: int | None = Field(validation_alias=AliasChoices('max_depth', 'maxDepth'), serialization_alias='maxDepth', default=None)

    class Meta:
        """Meta class for GetCoordinateGraph """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nquery GetCoordinateGraph($coordinateSystem: ID!, $maxDepth: Int) {\n  coordinateGraph(coordinateSystem: $coordinateSystem, maxDepth: $maxDepth) {\n    root {\n      ...CoordinateSystem\n      __typename\n    }\n    systems {\n      ...CoordinateSystem\n      __typename\n    }\n    transformations {\n      ...Transformation\n      __typename\n    }\n    __typename\n  }\n}'

class GetCoordinateSystemQuery(BaseModel):
    """No documentation found for this operation."""
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    'Get a single coordinate system by ID'

    class Arguments(BaseModel):
        """Arguments for GetCoordinateSystem """
        id: ID

    class Meta:
        """Meta class for GetCoordinateSystem """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nquery GetCoordinateSystem($id: ID!) {\n  coordinateSystem(id: $id) {\n    ...CoordinateSystem\n    __typename\n  }\n}'

class GetCoordinateSystemsQuery(BaseModel):
    """No documentation found for this operation."""
    coordinate_systems: tuple[CoordinateSystem, ...] = Field(alias='coordinateSystems')
    'List coordinate systems (the nodes of the RFC-5 coordinate graph)'

    class Arguments(BaseModel):
        """Arguments for GetCoordinateSystems """
        filters: CoordinateSystemFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for GetCoordinateSystems """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nquery GetCoordinateSystems($filters: CoordinateSystemFilter, $pagination: OffsetPaginationInput) {\n  coordinateSystems(filters: $filters, pagination: $pagination) {\n    ...CoordinateSystem\n    __typename\n  }\n}'

class SearchCoordinateSystemsQueryOptions(CoordinateSystemTrait, BaseModel):
    """A named coordinate space: a node in the transformation graph. Its axes are ordered, and that order is the order of the array's dimensions"""
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchCoordinateSystemsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchCoordinateSystemsQueryOptions, ...]
    'List coordinate systems (the nodes of the RFC-5 coordinate graph)'

    class Arguments(BaseModel):
        """Arguments for SearchCoordinateSystems """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchCoordinateSystems """
        document = 'query SearchCoordinateSystems($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: coordinateSystems(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class KindShapeQuery(BaseModel):
    """No documentation found for this operation."""
    entity_kind: KindShape = Field(alias='entityKind')
    'Get a kind by ID'

    class Arguments(BaseModel):
        """Arguments for KindShape """
        id: ID

    class Meta:
        """Meta class for KindShape """
        document = 'fragment KindFeature on KindFeature {\n  key\n  label\n  description\n  cardinality\n  linkables {\n    identifier\n    requires {\n      key\n      operator\n      value\n      __typename\n    }\n    __typename\n  }\n  symbol {\n    source\n    __typename\n  }\n  when {\n    mode\n    conditions {\n      protocol {\n        id\n        name\n        __typename\n      }\n      appliedKinds {\n        id\n        key\n        label\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment KindShape on EntityKind {\n  id\n  key\n  label\n  category\n  symbol {\n    source\n    __typename\n  }\n  features {\n    ...KindFeature\n    __typename\n  }\n  measures {\n    key\n    feature\n    __typename\n  }\n  behaviours {\n    id\n    type\n    __typename\n  }\n  contains {\n    id\n    key\n    label\n    __typename\n  }\n  containsMode\n  __typename\n}\n\nquery KindShape($id: ID!) {\n  entityKind(id: $id) {\n    ...KindShape\n    __typename\n  }\n}'

class KindShapesQuery(BaseModel):
    """No documentation found for this operation."""
    entity_kinds: tuple[KindShape, ...] = Field(alias='entityKinds')
    'List the kinds of things (Animal, Cell, MAP2)'

    class Arguments(BaseModel):
        """Arguments for KindShapes """
        filters: EntityKindFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for KindShapes """
        document = 'fragment KindFeature on KindFeature {\n  key\n  label\n  description\n  cardinality\n  linkables {\n    identifier\n    requires {\n      key\n      operator\n      value\n      __typename\n    }\n    __typename\n  }\n  symbol {\n    source\n    __typename\n  }\n  when {\n    mode\n    conditions {\n      protocol {\n        id\n        name\n        __typename\n      }\n      appliedKinds {\n        id\n        key\n        label\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment KindShape on EntityKind {\n  id\n  key\n  label\n  category\n  symbol {\n    source\n    __typename\n  }\n  features {\n    ...KindFeature\n    __typename\n  }\n  measures {\n    key\n    feature\n    __typename\n  }\n  behaviours {\n    id\n    type\n    __typename\n  }\n  contains {\n    id\n    key\n    label\n    __typename\n  }\n  containsMode\n  __typename\n}\n\nquery KindShapes($filters: EntityKindFilter, $pagination: OffsetPaginationInput) {\n  entityKinds(filters: $filters, pagination: $pagination) {\n    ...KindShape\n    __typename\n  }\n}'

class CuratedEntitiesQuery(BaseModel):
    """No documentation found for this operation."""
    entities: tuple[CuratedEntity, ...]
    'List entities: the things data is about and protocols happen to'

    class Arguments(BaseModel):
        """Arguments for CuratedEntities """
        filters: EntityFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for CuratedEntities """
        document = 'fragment CuratedEntity on Entity {\n  id\n  name\n  kind {\n    id\n    key\n    __typename\n  }\n  partOf {\n    id\n    name\n    kind {\n      id\n      key\n      __typename\n    }\n    __typename\n  }\n  projects {\n    id\n    __typename\n  }\n  relations {\n    id\n    type {\n      id\n      label\n      __typename\n    }\n    source {\n      id\n      __typename\n    }\n    target {\n      id\n      __typename\n    }\n    sourceFeature\n    targetFeature\n    __typename\n  }\n  history(inherited: false) {\n    id\n    __typename\n  }\n  attributes\n  __typename\n}\n\nquery CuratedEntities($filters: EntityFilter, $pagination: OffsetPaginationInput) {\n  entities(filters: $filters, pagination: $pagination) {\n    ...CuratedEntity\n    __typename\n  }\n}'

class MentionLinksQuery(BaseModel):
    """No documentation found for this operation."""
    instance_mentions: tuple[MentionLink, ...] = Field(alias='instanceMentions')
    'List instance mentions: data about a thing (MEASURES) or showing where it is (MARKS)'

    class Arguments(BaseModel):
        """Arguments for MentionLinks """
        filters: InstanceMentionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for MentionLinks """
        document = 'fragment MentionLink on InstanceMention {\n  id\n  verb\n  feature\n  entity {\n    id\n    name\n    kind {\n      id\n      key\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nquery MentionLinks($filters: InstanceMentionFilter, $pagination: OffsetPaginationInput) {\n  instanceMentions(filters: $filters, pagination: $pagination) {\n    ...MentionLink\n    __typename\n  }\n}'

class ClassMentionLinksQuery(BaseModel):
    """No documentation found for this operation."""
    class_mentions: tuple[ClassMentionLink, ...] = Field(alias='classMentions')
    'List class mentions: data showing a kind (LABELS) or one of it (CLASSIFIES)'

    class Arguments(BaseModel):
        """Arguments for ClassMentionLinks """
        filters: ClassMentionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ClassMentionLinks """
        document = 'fragment ClassMentionLink on ClassMention {\n  id\n  verb\n  feature\n  kind {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nquery ClassMentionLinks($filters: ClassMentionFilter, $pagination: OffsetPaginationInput) {\n  classMentions(filters: $filters, pagination: $pagination) {\n    ...ClassMentionLink\n    __typename\n  }\n}'

class PreflightDeleteArrayDatasetQuery(BaseModel):
    """No documentation found for this operation."""
    preflight_delete_array_dataset: DeletePreflight = Field(alias='preflightDeleteArrayDataset')
    'What deleting this array dataset would cost, without deleting it: everything made from it (a plain delete is refused over it; `cascade: true` takes it along), what stops the delete, and what else goes with it'

    class Arguments(BaseModel):
        """Arguments for PreflightDeleteArrayDataset """
        id: ID

    class Meta:
        """Meta class for PreflightDeleteArrayDataset """
        document = 'fragment DeletePreflight on DeletePreflight {\n  target\n  casualties {\n    key\n    kind\n    id\n    name\n    depth\n    parent\n    __typename\n  }\n  blockers {\n    key\n    kind\n    id\n    reason\n    __typename\n  }\n  cascadeCounts {\n    label\n    count\n    __typename\n  }\n  truncated\n  needsCascade\n  deletable\n  __typename\n}\n\nquery PreflightDeleteArrayDataset($id: ID!) {\n  preflightDeleteArrayDataset(id: $id) {\n    ...DeletePreflight\n    __typename\n  }\n}'

class PreflightDeleteTableDatasetQuery(BaseModel):
    """No documentation found for this operation."""
    preflight_delete_table_dataset: DeletePreflight = Field(alias='preflightDeleteTableDataset')
    'What deleting this table dataset would cost, without deleting it: everything made from it (a plain delete is refused over it; `cascade: true` takes it along), what stops the delete, and what else goes with it'

    class Arguments(BaseModel):
        """Arguments for PreflightDeleteTableDataset """
        id: ID

    class Meta:
        """Meta class for PreflightDeleteTableDataset """
        document = 'fragment DeletePreflight on DeletePreflight {\n  target\n  casualties {\n    key\n    kind\n    id\n    name\n    depth\n    parent\n    __typename\n  }\n  blockers {\n    key\n    kind\n    id\n    reason\n    __typename\n  }\n  cascadeCounts {\n    label\n    count\n    __typename\n  }\n  truncated\n  needsCascade\n  deletable\n  __typename\n}\n\nquery PreflightDeleteTableDataset($id: ID!) {\n  preflightDeleteTableDataset(id: $id) {\n    ...DeletePreflight\n    __typename\n  }\n}'

class PreflightDeleteSparseDatasetQuery(BaseModel):
    """No documentation found for this operation."""
    preflight_delete_sparse_dataset: DeletePreflight = Field(alias='preflightDeleteSparseDataset')
    'What deleting this sparse dataset would cost, without deleting it: everything made from it (a plain delete is refused over it; `cascade: true` takes it along), what stops the delete, and what else goes with it'

    class Arguments(BaseModel):
        """Arguments for PreflightDeleteSparseDataset """
        id: ID

    class Meta:
        """Meta class for PreflightDeleteSparseDataset """
        document = 'fragment DeletePreflight on DeletePreflight {\n  target\n  casualties {\n    key\n    kind\n    id\n    name\n    depth\n    parent\n    __typename\n  }\n  blockers {\n    key\n    kind\n    id\n    reason\n    __typename\n  }\n  cascadeCounts {\n    label\n    count\n    __typename\n  }\n  truncated\n  needsCascade\n  deletable\n  __typename\n}\n\nquery PreflightDeleteSparseDataset($id: ID!) {\n  preflightDeleteSparseDataset(id: $id) {\n    ...DeletePreflight\n    __typename\n  }\n}'

class PreflightDeleteScalarDatasetQuery(BaseModel):
    """No documentation found for this operation."""
    preflight_delete_scalar_dataset: DeletePreflight = Field(alias='preflightDeleteScalarDataset')
    'What deleting this scalar would cost, without deleting it: what was made from it, what stops the delete, and what else goes with it'

    class Arguments(BaseModel):
        """Arguments for PreflightDeleteScalarDataset """
        id: ID

    class Meta:
        """Meta class for PreflightDeleteScalarDataset """
        document = 'fragment DeletePreflight on DeletePreflight {\n  target\n  casualties {\n    key\n    kind\n    id\n    name\n    depth\n    parent\n    __typename\n  }\n  blockers {\n    key\n    kind\n    id\n    reason\n    __typename\n  }\n  cascadeCounts {\n    label\n    count\n    __typename\n  }\n  truncated\n  needsCascade\n  deletable\n  __typename\n}\n\nquery PreflightDeleteScalarDataset($id: ID!) {\n  preflightDeleteScalarDataset(id: $id) {\n    ...DeletePreflight\n    __typename\n  }\n}'

class PreflightDeleteMeshCollectionQuery(BaseModel):
    """No documentation found for this operation."""
    preflight_delete_mesh_collection: DeletePreflight = Field(alias='preflightDeleteMeshCollection')
    'What deleting this mesh collection would cost, without deleting it: everything made from it (a plain delete is refused over it; `cascade: true` takes it along), what stops the delete, and what else goes with it'

    class Arguments(BaseModel):
        """Arguments for PreflightDeleteMeshCollection """
        id: ID

    class Meta:
        """Meta class for PreflightDeleteMeshCollection """
        document = 'fragment DeletePreflight on DeletePreflight {\n  target\n  casualties {\n    key\n    kind\n    id\n    name\n    depth\n    parent\n    __typename\n  }\n  blockers {\n    key\n    kind\n    id\n    reason\n    __typename\n  }\n  cascadeCounts {\n    label\n    count\n    __typename\n  }\n  truncated\n  needsCascade\n  deletable\n  __typename\n}\n\nquery PreflightDeleteMeshCollection($id: ID!) {\n  preflightDeleteMeshCollection(id: $id) {\n    ...DeletePreflight\n    __typename\n  }\n}'

class PreflightDeleteNetworkCollectionQuery(BaseModel):
    """No documentation found for this operation."""
    preflight_delete_network_collection: DeletePreflight = Field(alias='preflightDeleteNetworkCollection')
    'What deleting this network collection would cost, without deleting it: everything made from it (a plain delete is refused over it; `cascade: true` takes it along), what stops the delete, and what else goes with it'

    class Arguments(BaseModel):
        """Arguments for PreflightDeleteNetworkCollection """
        id: ID

    class Meta:
        """Meta class for PreflightDeleteNetworkCollection """
        document = 'fragment DeletePreflight on DeletePreflight {\n  target\n  casualties {\n    key\n    kind\n    id\n    name\n    depth\n    parent\n    __typename\n  }\n  blockers {\n    key\n    kind\n    id\n    reason\n    __typename\n  }\n  cascadeCounts {\n    label\n    count\n    __typename\n  }\n  truncated\n  needsCascade\n  deletable\n  __typename\n}\n\nquery PreflightDeleteNetworkCollection($id: ID!) {\n  preflightDeleteNetworkCollection(id: $id) {\n    ...DeletePreflight\n    __typename\n  }\n}'

class PreflightDeleteAnnotationCollectionQuery(BaseModel):
    """No documentation found for this operation."""
    preflight_delete_annotation_collection: DeletePreflight = Field(alias='preflightDeleteAnnotationCollection')
    'What deleting this annotation collection (its shapes, and whatever was made from them elsewhere, count) would cost, without deleting it: everything made from it (a plain delete is refused over it; `cascade: true` takes it along), what stops the delete, and what else goes with it'

    class Arguments(BaseModel):
        """Arguments for PreflightDeleteAnnotationCollection """
        id: ID

    class Meta:
        """Meta class for PreflightDeleteAnnotationCollection """
        document = 'fragment DeletePreflight on DeletePreflight {\n  target\n  casualties {\n    key\n    kind\n    id\n    name\n    depth\n    parent\n    __typename\n  }\n  blockers {\n    key\n    kind\n    id\n    reason\n    __typename\n  }\n  cascadeCounts {\n    label\n    count\n    __typename\n  }\n  truncated\n  needsCascade\n  deletable\n  __typename\n}\n\nquery PreflightDeleteAnnotationCollection($id: ID!) {\n  preflightDeleteAnnotationCollection(id: $id) {\n    ...DeletePreflight\n    __typename\n  }\n}'

class PreflightDeleteFixtureQuery(BaseModel):
    """No documentation found for this operation."""
    preflight_delete_fixture: DeletePreflight = Field(alias='preflightDeleteFixture')
    'What deleting this fixture would cost, without deleting it: everything made from it (a plain delete is refused over it; `cascade: true` takes it along), what stops the delete, and what else goes with it'

    class Arguments(BaseModel):
        """Arguments for PreflightDeleteFixture """
        id: ID

    class Meta:
        """Meta class for PreflightDeleteFixture """
        document = 'fragment DeletePreflight on DeletePreflight {\n  target\n  casualties {\n    key\n    kind\n    id\n    name\n    depth\n    parent\n    __typename\n  }\n  blockers {\n    key\n    kind\n    id\n    reason\n    __typename\n  }\n  cascadeCounts {\n    label\n    count\n    __typename\n  }\n  truncated\n  needsCascade\n  deletable\n  __typename\n}\n\nquery PreflightDeleteFixture($id: ID!) {\n  preflightDeleteFixture(id: $id) {\n    ...DeletePreflight\n    __typename\n  }\n}'

class PreflightDeleteFileQuery(BaseModel):
    """No documentation found for this operation."""
    preflight_delete_file: DeletePreflight = Field(alias='preflightDeleteFile')
    'What deleting this file (the series converted out of it count) would cost, without deleting it: everything made from it (a plain delete is refused over it; `cascade: true` takes it along), what stops the delete, and what else goes with it'

    class Arguments(BaseModel):
        """Arguments for PreflightDeleteFile """
        id: ID

    class Meta:
        """Meta class for PreflightDeleteFile """
        document = 'fragment DeletePreflight on DeletePreflight {\n  target\n  casualties {\n    key\n    kind\n    id\n    name\n    depth\n    parent\n    __typename\n  }\n  blockers {\n    key\n    kind\n    id\n    reason\n    __typename\n  }\n  cascadeCounts {\n    label\n    count\n    __typename\n  }\n  truncated\n  needsCascade\n  deletable\n  __typename\n}\n\nquery PreflightDeleteFile($id: ID!) {\n  preflightDeleteFile(id: $id) {\n    ...DeletePreflight\n    __typename\n  }\n}'

class PreflightDeleteAnnotationQuery(BaseModel):
    """No documentation found for this operation."""
    preflight_delete_annotation: DeletePreflight = Field(alias='preflightDeleteAnnotation')
    'What deleting this annotation (the shapes refined, converted, split or merged from it count) would cost, without deleting it: everything made from it (a plain delete is refused over it; `cascade: true` takes it along), what stops the delete, and what else goes with it'

    class Arguments(BaseModel):
        """Arguments for PreflightDeleteAnnotation """
        id: ID

    class Meta:
        """Meta class for PreflightDeleteAnnotation """
        document = 'fragment DeletePreflight on DeletePreflight {\n  target\n  casualties {\n    key\n    kind\n    id\n    name\n    depth\n    parent\n    __typename\n  }\n  blockers {\n    key\n    kind\n    id\n    reason\n    __typename\n  }\n  cascadeCounts {\n    label\n    count\n    __typename\n  }\n  truncated\n  needsCascade\n  deletable\n  __typename\n}\n\nquery PreflightDeleteAnnotation($id: ID!) {\n  preflightDeleteAnnotation(id: $id) {\n    ...DeletePreflight\n    __typename\n  }\n}'

class PreflightDeleteDerivedQuery(BaseModel):
    """No documentation found for this operation."""
    preflight_delete_derived: DeletePreflight = Field(alias='preflightDeleteDerived')
    'What `deleteDerived` would delete: everything made from this object, transitively, nearest first, with what would stop it and what else cascades. The object itself stays, so it is neither listed nor checked; `needsCascade` says whether anything was made from it at all'

    class Arguments(BaseModel):
        """Arguments for PreflightDeleteDerived """
        kind: LineageNodeKind
        id: ID
        own_only: Annotated[bool | None, GraphQLDefault('False')] = Field(validation_alias=AliasChoices('own_only', 'ownOnly'), serialization_alias='ownOnly', default=None)

    class Meta:
        """Meta class for PreflightDeleteDerived """
        document = 'fragment DeletePreflight on DeletePreflight {\n  target\n  casualties {\n    key\n    kind\n    id\n    name\n    depth\n    parent\n    __typename\n  }\n  blockers {\n    key\n    kind\n    id\n    reason\n    __typename\n  }\n  cascadeCounts {\n    label\n    count\n    __typename\n  }\n  truncated\n  needsCascade\n  deletable\n  __typename\n}\n\nquery PreflightDeleteDerived($kind: LineageNodeKind!, $id: ID!, $ownOnly: Boolean! = false) {\n  preflightDeleteDerived(kind: $kind, id: $id, ownOnly: $ownOnly) {\n    ...DeletePreflight\n    __typename\n  }\n}'

class GetEntityKindQuery(BaseModel):
    """No documentation found for this operation."""
    entity_kind: EntityKind = Field(alias='entityKind')
    'Get a kind by ID'

    class Arguments(BaseModel):
        """Arguments for GetEntityKind """
        id: ID

    class Meta:
        """Meta class for GetEntityKind """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment EntityKind on EntityKind {\n  descriptors\n  id\n  key\n  label\n  description\n  category\n  measurable\n  binds {\n    id\n    key\n    __typename\n  }\n  bears {\n    id\n    key\n    __typename\n  }\n  smiles\n  symbol {\n    hash\n    __typename\n  }\n  identifiers {\n    source\n    accession\n    url\n    __typename\n  }\n  fluoresces\n  stains\n  behaviours {\n    id\n    type\n    target {\n      id\n      key\n      __typename\n    }\n    excitation\n    emission\n    absorbance\n    stainVector\n    offer {\n      vendor\n      catalogNumber\n      packSize\n      url\n      __typename\n    }\n    __typename\n  }\n  attributes {\n    ...Parameter\n    __typename\n  }\n  __typename\n}\n\nquery GetEntityKind($id: ID!) {\n  entityKind(id: $id) {\n    ...EntityKind\n    __typename\n  }\n}'

class ListEntityKindsQuery(BaseModel):
    """No documentation found for this operation."""
    entity_kinds: tuple[EntityKind, ...] = Field(alias='entityKinds')
    'List the kinds of things (Animal, Cell, MAP2)'

    class Arguments(BaseModel):
        """Arguments for ListEntityKinds """
        filters: EntityKindFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListEntityKinds """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment EntityKind on EntityKind {\n  descriptors\n  id\n  key\n  label\n  description\n  category\n  measurable\n  binds {\n    id\n    key\n    __typename\n  }\n  bears {\n    id\n    key\n    __typename\n  }\n  smiles\n  symbol {\n    hash\n    __typename\n  }\n  identifiers {\n    source\n    accession\n    url\n    __typename\n  }\n  fluoresces\n  stains\n  behaviours {\n    id\n    type\n    target {\n      id\n      key\n      __typename\n    }\n    excitation\n    emission\n    absorbance\n    stainVector\n    offer {\n      vendor\n      catalogNumber\n      packSize\n      url\n      __typename\n    }\n    __typename\n  }\n  attributes {\n    ...Parameter\n    __typename\n  }\n  __typename\n}\n\nquery ListEntityKinds($filters: EntityKindFilter, $pagination: OffsetPaginationInput) {\n  entityKinds(filters: $filters, pagination: $pagination) {\n    ...EntityKind\n    __typename\n  }\n}'

class SearchEntityKindsQueryOptions(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchEntityKindsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchEntityKindsQueryOptions, ...]
    'List the kinds of things (Animal, Cell, MAP2)'

    class Arguments(BaseModel):
        """Arguments for SearchEntityKinds """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)

    class Meta:
        """Meta class for SearchEntityKinds """
        document = 'query SearchEntityKinds($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!]) {\n  options: entityKinds(\n    filters: { search: $search, ids: $values, requires: $requires }\n    pagination: { limit: 10 }\n  ) {\n    value: id\n    label: key\n    __typename\n  }\n}'

class GetEntityQuery(BaseModel):
    """No documentation found for this operation."""
    entity: Entity
    'Get an entity by ID'

    class Arguments(BaseModel):
        """Arguments for GetEntity """
        id: ID

    class Meta:
        """Meta class for GetEntity """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment EntityKind on EntityKind {\n  descriptors\n  id\n  key\n  label\n  description\n  category\n  measurable\n  binds {\n    id\n    key\n    __typename\n  }\n  bears {\n    id\n    key\n    __typename\n  }\n  smiles\n  symbol {\n    hash\n    __typename\n  }\n  identifiers {\n    source\n    accession\n    url\n    __typename\n  }\n  fluoresces\n  stains\n  behaviours {\n    id\n    type\n    target {\n      id\n      key\n      __typename\n    }\n    excitation\n    emission\n    absorbance\n    stainVector\n    offer {\n      vendor\n      catalogNumber\n      packSize\n      url\n      __typename\n    }\n    __typename\n  }\n  attributes {\n    ...Parameter\n    __typename\n  }\n  __typename\n}\n\nfragment Entity on Entity {\n  descriptors\n  id\n  name\n  reference\n  kind {\n    ...EntityKind\n    __typename\n  }\n  partOf {\n    id\n    name\n    __typename\n  }\n  sample {\n    id\n    name\n    __typename\n  }\n  subject {\n    id\n    name\n    __typename\n  }\n  attributes\n  withheldAttributes\n  createdAt\n  __typename\n}\n\nquery GetEntity($id: ID!) {\n  entity(id: $id) {\n    ...Entity\n    __typename\n  }\n}'

class ListEntitiesQuery(BaseModel):
    """No documentation found for this operation."""
    entities: tuple[Entity, ...]
    'List entities: the things data is about and protocols happen to'

    class Arguments(BaseModel):
        """Arguments for ListEntities """
        filters: EntityFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListEntities """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment EntityKind on EntityKind {\n  descriptors\n  id\n  key\n  label\n  description\n  category\n  measurable\n  binds {\n    id\n    key\n    __typename\n  }\n  bears {\n    id\n    key\n    __typename\n  }\n  smiles\n  symbol {\n    hash\n    __typename\n  }\n  identifiers {\n    source\n    accession\n    url\n    __typename\n  }\n  fluoresces\n  stains\n  behaviours {\n    id\n    type\n    target {\n      id\n      key\n      __typename\n    }\n    excitation\n    emission\n    absorbance\n    stainVector\n    offer {\n      vendor\n      catalogNumber\n      packSize\n      url\n      __typename\n    }\n    __typename\n  }\n  attributes {\n    ...Parameter\n    __typename\n  }\n  __typename\n}\n\nfragment Entity on Entity {\n  descriptors\n  id\n  name\n  reference\n  kind {\n    ...EntityKind\n    __typename\n  }\n  partOf {\n    id\n    name\n    __typename\n  }\n  sample {\n    id\n    name\n    __typename\n  }\n  subject {\n    id\n    name\n    __typename\n  }\n  attributes\n  withheldAttributes\n  createdAt\n  __typename\n}\n\nquery ListEntities($filters: EntityFilter, $pagination: OffsetPaginationInput) {\n  entities(filters: $filters, pagination: $pagination) {\n    ...Entity\n    __typename\n  }\n}'

class SearchEntitiesQueryOptions(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    value: ID
    label: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class SearchEntitiesQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchEntitiesQueryOptions, ...]
    'List entities: the things data is about and protocols happen to'

    class Arguments(BaseModel):
        """Arguments for SearchEntities """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)

    class Meta:
        """Meta class for SearchEntities """
        document = 'query SearchEntities($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!]) {\n  options: entities(\n    filters: { search: $search, ids: $values, requires: $requires }\n    pagination: { limit: 10 }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class EntityHistoryQueryEntityHistory(BaseModel):
    """An entity in a role of an event"""
    typename: Literal['Participant'] = Field(alias='__typename', default='Participant', exclude=True)
    role: str
    parameters: Any
    "Its own parameter values (a reagent's volume); empty for a user blind to what was used"
    event: Event
    model_config = ConfigDict(frozen=True)

class EntityHistoryQueryEntity(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    history: tuple[EntityHistoryQueryEntityHistory, ...]
    'Its participations in procedures and occurrences, in time order; `inherited` adds those of what it is part of'
    model_config = ConfigDict(frozen=True)

class EntityHistoryQuery(BaseModel):
    """ Its participations in procedures and occurrences; `inherited` adds those of what it is part of."""
    entity: EntityHistoryQueryEntity
    'Get an entity by ID'

    class Arguments(BaseModel):
        """Arguments for EntityHistory """
        id: ID
        inherited: Annotated[bool | None, GraphQLDefault('True')] = Field(default=None)

    class Meta:
        """Meta class for EntityHistory """
        document = 'fragment InstanceMention on InstanceMention {\n  id\n  verb\n  entity {\n    id\n    name\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  scalar {\n    id\n    __typename\n  }\n  measurement {\n    id\n    start\n    __typename\n  }\n  __typename\n}\n\nfragment Participant on Participant {\n  id\n  role\n  direction\n  parameters\n  amount\n  entity {\n    id\n    name\n    __typename\n  }\n  madeFrom {\n    id\n    role\n    entity {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Event on Event {\n  descriptors\n  id\n  category\n  name\n  protocol {\n    id\n    name\n    __typename\n  }\n  protocolVersion {\n    id\n    number\n    __typename\n  }\n  start\n  end\n  note\n  revision\n  parameters\n  setup {\n    id\n    name\n    category\n    __typename\n  }\n  participants {\n    ...Participant\n    __typename\n  }\n  measured {\n    ...InstanceMention\n    __typename\n  }\n  __typename\n}\n\nquery EntityHistory($id: ID!, $inherited: Boolean! = true) {\n  entity(id: $id) {\n    history(inherited: $inherited) {\n      role\n      parameters\n      event {\n        ...Event\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n}'

class EntityScalarsQueryEntity(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    scalars: tuple[ScalarDataset, ...]
    'Scalars about it: measuring it, or computed one hop from data that measures or marks it'
    model_config = ConfigDict(frozen=True)

class EntityScalarsQuery(BaseModel):
    """ Scalars about an entity: its own, and those one hop below data that measures or marks it."""
    entity: EntityScalarsQueryEntity
    'Get an entity by ID'

    class Arguments(BaseModel):
        """Arguments for EntityScalars """
        id: ID
        key: str | None = Field(default=None)

    class Meta:
        """Meta class for EntityScalars """
        document = 'fragment ScalarDataset on ScalarDataset {\n  descriptors\n  id\n  name\n  key\n  magnitude\n  unit\n  code\n  origin\n  supersedes {\n    id\n    __typename\n  }\n  createdAt\n  __typename\n}\n\nquery EntityScalars($id: ID!, $key: String) {\n  entity(id: $id) {\n    scalars(key: $key) {\n      ...ScalarDataset\n      __typename\n    }\n    __typename\n  }\n}'

class ListInstanceMentionsQuery(BaseModel):
    """No documentation found for this operation."""
    instance_mentions: tuple[InstanceMention, ...] = Field(alias='instanceMentions')
    'List instance mentions: data about a thing (MEASURES) or showing where it is (MARKS)'

    class Arguments(BaseModel):
        """Arguments for ListInstanceMentions """
        filters: InstanceMentionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListInstanceMentions """
        document = 'fragment InstanceMention on InstanceMention {\n  id\n  verb\n  entity {\n    id\n    name\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  scalar {\n    id\n    __typename\n  }\n  measurement {\n    id\n    start\n    __typename\n  }\n  __typename\n}\n\nquery ListInstanceMentions($filters: InstanceMentionFilter, $pagination: OffsetPaginationInput) {\n  instanceMentions(filters: $filters, pagination: $pagination) {\n    ...InstanceMention\n    __typename\n  }\n}'

class ListClassMentionsQuery(BaseModel):
    """No documentation found for this operation."""
    class_mentions: tuple[ClassMention, ...] = Field(alias='classMentions')
    'List class mentions: data showing a kind (LABELS) or one of it (CLASSIFIES)'

    class Arguments(BaseModel):
        """Arguments for ListClassMentions """
        filters: ClassMentionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListClassMentions """
        document = 'fragment ClassMention on ClassMention {\n  id\n  verb\n  kind {\n    id\n    key\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  __typename\n}\n\nquery ListClassMentions($filters: ClassMentionFilter, $pagination: OffsetPaginationInput) {\n  classMentions(filters: $filters, pagination: $pagination) {\n    ...ClassMention\n    __typename\n  }\n}'

class GetProtocolQuery(BaseModel):
    """No documentation found for this operation."""
    protocol: Protocol
    'Get a protocol by ID'

    class Arguments(BaseModel):
        """Arguments for GetProtocol """
        id: ID

    class Meta:
        """Meta class for GetProtocol """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment Protocol on Protocol {\n  descriptors\n  id\n  name\n  symbol {\n    hash\n    source\n    __typename\n  }\n  description\n  document\n  action\n  roles {\n    key\n    direction\n    madeFrom\n    kinds {\n      id\n      key\n      label\n      __typename\n    }\n    categories\n    min\n    max\n    parameters {\n      ...Parameter\n      __typename\n    }\n    __typename\n  }\n  parameters {\n    ...Parameter\n    __typename\n  }\n  version {\n    id\n    number\n    __typename\n  }\n  __typename\n}\n\nquery GetProtocol($id: ID!) {\n  protocol(id: $id) {\n    ...Protocol\n    __typename\n  }\n}'

class ListProtocolsQuery(BaseModel):
    """No documentation found for this operation."""
    protocols: tuple[Protocol, ...]
    'List protocols'

    class Arguments(BaseModel):
        """Arguments for ListProtocols """
        filters: ProtocolFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListProtocols """
        document = 'fragment Parameter on Parameter {\n  key\n  type\n  unit\n  choices {\n    value\n    label\n    description\n    __typename\n  }\n  __typename\n}\n\nfragment Protocol on Protocol {\n  descriptors\n  id\n  name\n  symbol {\n    hash\n    source\n    __typename\n  }\n  description\n  document\n  action\n  roles {\n    key\n    direction\n    madeFrom\n    kinds {\n      id\n      key\n      label\n      __typename\n    }\n    categories\n    min\n    max\n    parameters {\n      ...Parameter\n      __typename\n    }\n    __typename\n  }\n  parameters {\n    ...Parameter\n    __typename\n  }\n  version {\n    id\n    number\n    __typename\n  }\n  __typename\n}\n\nquery ListProtocols($filters: ProtocolFilter, $pagination: OffsetPaginationInput) {\n  protocols(filters: $filters, pagination: $pagination) {\n    ...Protocol\n    __typename\n  }\n}'

class SearchProtocolsQueryOptions(BaseModel):
    """A procedure: the roles its events fill, the parameters they carry, its written steps. Edited in place: every save is a version, and each event pins the version it followed"""
    __identifier__: ClassVar[Literal['@mikro/protocol']] = '@mikro/protocol'
    typename: Literal['Protocol'] = Field(alias='__typename', default='Protocol', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchProtocolsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchProtocolsQueryOptions, ...]
    'List protocols'

    class Arguments(BaseModel):
        """Arguments for SearchProtocols """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)

    class Meta:
        """Meta class for SearchProtocols """
        document = 'query SearchProtocols($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!]) {\n  options: protocols(\n    filters: { search: $search, ids: $values, requires: $requires }\n    pagination: { limit: 10 }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class GetEventQuery(BaseModel):
    """No documentation found for this operation."""
    event: Event
    'Get an event by ID'

    class Arguments(BaseModel):
        """Arguments for GetEvent """
        id: ID

    class Meta:
        """Meta class for GetEvent """
        document = 'fragment InstanceMention on InstanceMention {\n  id\n  verb\n  entity {\n    id\n    name\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  scalar {\n    id\n    __typename\n  }\n  measurement {\n    id\n    start\n    __typename\n  }\n  __typename\n}\n\nfragment Participant on Participant {\n  id\n  role\n  direction\n  parameters\n  amount\n  entity {\n    id\n    name\n    __typename\n  }\n  madeFrom {\n    id\n    role\n    entity {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Event on Event {\n  descriptors\n  id\n  category\n  name\n  protocol {\n    id\n    name\n    __typename\n  }\n  protocolVersion {\n    id\n    number\n    __typename\n  }\n  start\n  end\n  note\n  revision\n  parameters\n  setup {\n    id\n    name\n    category\n    __typename\n  }\n  participants {\n    ...Participant\n    __typename\n  }\n  measured {\n    ...InstanceMention\n    __typename\n  }\n  __typename\n}\n\nquery GetEvent($id: ID!) {\n  event(id: $id) {\n    ...Event\n    __typename\n  }\n}'

class ListEventsQuery(BaseModel):
    """No documentation found for this operation."""
    events: tuple[Event, ...]
    'List events: procedures done, measurements taken, and what happened on its own'

    class Arguments(BaseModel):
        """Arguments for ListEvents """
        filters: EventFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListEvents """
        document = 'fragment InstanceMention on InstanceMention {\n  id\n  verb\n  entity {\n    id\n    name\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  scalar {\n    id\n    __typename\n  }\n  measurement {\n    id\n    start\n    __typename\n  }\n  __typename\n}\n\nfragment Participant on Participant {\n  id\n  role\n  direction\n  parameters\n  amount\n  entity {\n    id\n    name\n    __typename\n  }\n  madeFrom {\n    id\n    role\n    entity {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Event on Event {\n  descriptors\n  id\n  category\n  name\n  protocol {\n    id\n    name\n    __typename\n  }\n  protocolVersion {\n    id\n    number\n    __typename\n  }\n  start\n  end\n  note\n  revision\n  parameters\n  setup {\n    id\n    name\n    category\n    __typename\n  }\n  participants {\n    ...Participant\n    __typename\n  }\n  measured {\n    ...InstanceMention\n    __typename\n  }\n  __typename\n}\n\nquery ListEvents($filters: EventFilter, $pagination: OffsetPaginationInput) {\n  events(filters: $filters, pagination: $pagination) {\n    ...Event\n    __typename\n  }\n}'

class GetProjectQuery(BaseModel):
    """No documentation found for this operation."""
    project: Project
    'Get a project by ID'

    class Arguments(BaseModel):
        """Arguments for GetProject """
        id: ID

    class Meta:
        """Meta class for GetProject """
        document = 'fragment Project on Project {\n  descriptors\n  id\n  name\n  description\n  __typename\n}\n\nquery GetProject($id: ID!) {\n  project(id: $id) {\n    ...Project\n    __typename\n  }\n}'

class ListProjectsQuery(BaseModel):
    """No documentation found for this operation."""
    projects: tuple[Project, ...]
    'List projects: pieces of work and the entities they cover. Archived ones only with the `archived` filter'

    class Arguments(BaseModel):
        """Arguments for ListProjects """
        filters: ProjectFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListProjects """
        document = 'fragment Project on Project {\n  descriptors\n  id\n  name\n  description\n  __typename\n}\n\nquery ListProjects($filters: ProjectFilter, $pagination: OffsetPaginationInput) {\n  projects(filters: $filters, pagination: $pagination) {\n    ...Project\n    __typename\n  }\n}'

class SearchProjectsQueryOptions(BaseModel):
    """One piece of work, such as a study: the entities added to it, and everything they are made of"""
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchProjectsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchProjectsQueryOptions, ...]
    'List projects: pieces of work and the entities they cover. Archived ones only with the `archived` filter'

    class Arguments(BaseModel):
        """Arguments for SearchProjects """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)

    class Meta:
        """Meta class for SearchProjects """
        document = 'query SearchProjects($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!]) {\n  options: projects(\n    filters: { search: $search, ids: $values, requires: $requires }\n    pagination: { limit: 10 }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class ProjectScalarsQueryProject(BaseModel):
    """One piece of work, such as a study: the entities added to it, and everything they are made of"""
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    scalars: tuple[ScalarDataset, ...]
    'Scalars about its entities and their parts: measuring them, or computed one hop from data that does'
    model_config = ConfigDict(frozen=True)

class ProjectScalarsQuery(BaseModel):
    """No documentation found for this operation."""
    project: ProjectScalarsQueryProject
    'Get a project by ID'

    class Arguments(BaseModel):
        """Arguments for ProjectScalars """
        id: ID
        key: str | None = Field(default=None)

    class Meta:
        """Meta class for ProjectScalars """
        document = 'fragment ScalarDataset on ScalarDataset {\n  descriptors\n  id\n  name\n  key\n  magnitude\n  unit\n  code\n  origin\n  supersedes {\n    id\n    __typename\n  }\n  createdAt\n  __typename\n}\n\nquery ProjectScalars($id: ID!, $key: String) {\n  project(id: $id) {\n    scalars(key: $key) {\n      ...ScalarDataset\n      __typename\n    }\n    __typename\n  }\n}'

class EntityMeasuredQueryEntity(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    measured: tuple[MeasuredNode, ...]
    'What was measured from the data pointing at it (MEASURED derivation edges), and from what was made from that data. Walked on every read, nothing stored; the first 100 pieces of data count'
    model_config = ConfigDict(frozen=True)

class EntityMeasuredQuery(BaseModel):
    """ What was measured from the data pointing at an entity (MEASURED edges), walked at query time."""
    entity: EntityMeasuredQueryEntity
    'Get an entity by ID'

    class Arguments(BaseModel):
        """Arguments for EntityMeasured """
        id: ID

    class Meta:
        """Meta class for EntityMeasured """
        document = 'fragment MeasuredNode on MeasuredNode {\n  key\n  kind\n  id\n  name\n  root\n  source {\n    key\n    kind\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nquery EntityMeasured($id: ID!) {\n  entity(id: $id) {\n    measured {\n      ...MeasuredNode\n      __typename\n    }\n    __typename\n  }\n}'

class ProjectMeasuredQueryProject(BaseModel):
    """One piece of work, such as a study: the entities added to it, and everything they are made of"""
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    measured: tuple[MeasuredNode, ...]
    'What was measured from the data pointing at its entities and their parts (MEASURED derivation edges), and from what was made from that data. Walked on every read, nothing stored; the first 100 pieces of data count'
    model_config = ConfigDict(frozen=True)

class ProjectMeasuredQuery(BaseModel):
    """No documentation found for this operation."""
    project: ProjectMeasuredQueryProject
    'Get a project by ID'

    class Arguments(BaseModel):
        """Arguments for ProjectMeasured """
        id: ID

    class Meta:
        """Meta class for ProjectMeasured """
        document = 'fragment MeasuredNode on MeasuredNode {\n  key\n  kind\n  id\n  name\n  root\n  source {\n    key\n    kind\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nquery ProjectMeasured($id: ID!) {\n  project(id: $id) {\n    measured {\n      ...MeasuredNode\n      __typename\n    }\n    __typename\n  }\n}'

class MeasuredFromQuery(BaseModel):
    """ What was measured from data, and (viaDerived) from what was made from it."""
    measured: tuple[MeasuredNode, ...]
    'What was measured from each start: the children of its derivation edges declared MEASURED (a table of per-object intensities, a length, a count, a trace). With `viaDerived` (the default) also what was measured from anything made from it within `down` hops -- a deconvolution, a crop, a mask -- with `source` naming where. Computed on every read; nothing is stored'

    class Arguments(BaseModel):
        """Arguments for MeasuredFrom """
        starts: list[LineageRootInput]
        via_derived: Annotated[bool | None, GraphQLDefault('True')] = Field(validation_alias=AliasChoices('via_derived', 'viaDerived'), serialization_alias='viaDerived', default=None)

    class Meta:
        """Meta class for MeasuredFrom """
        document = 'fragment MeasuredNode on MeasuredNode {\n  key\n  kind\n  id\n  name\n  root\n  source {\n    key\n    kind\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nquery MeasuredFrom($starts: [LineageRootInput!]!, $viaDerived: Boolean! = true) {\n  measured(starts: $starts, viaDerived: $viaDerived) {\n    ...MeasuredNode\n    __typename\n  }\n}'

class EntityMeasurementsQueryEntity(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    measurements: tuple[Event, ...]
    'Its measurements in time order, current records only; `inherited` adds those of what it is part of, `parts` those of what it is made of'
    model_config = ConfigDict(frozen=True)

class EntityMeasurementsQuery(BaseModel):
    """No documentation found for this operation."""
    entity: EntityMeasurementsQueryEntity
    'Get an entity by ID'

    class Arguments(BaseModel):
        """Arguments for EntityMeasurements """
        id: ID
        inherited: Annotated[bool | None, GraphQLDefault('True')] = Field(default=None)
        parts: Annotated[bool | None, GraphQLDefault('False')] = Field(default=None)

    class Meta:
        """Meta class for EntityMeasurements """
        document = 'fragment InstanceMention on InstanceMention {\n  id\n  verb\n  entity {\n    id\n    name\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  scalar {\n    id\n    __typename\n  }\n  measurement {\n    id\n    start\n    __typename\n  }\n  __typename\n}\n\nfragment Participant on Participant {\n  id\n  role\n  direction\n  parameters\n  amount\n  entity {\n    id\n    name\n    __typename\n  }\n  madeFrom {\n    id\n    role\n    entity {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Event on Event {\n  descriptors\n  id\n  category\n  name\n  protocol {\n    id\n    name\n    __typename\n  }\n  protocolVersion {\n    id\n    number\n    __typename\n  }\n  start\n  end\n  note\n  revision\n  parameters\n  setup {\n    id\n    name\n    category\n    __typename\n  }\n  participants {\n    ...Participant\n    __typename\n  }\n  measured {\n    ...InstanceMention\n    __typename\n  }\n  __typename\n}\n\nquery EntityMeasurements($id: ID!, $inherited: Boolean! = true, $parts: Boolean! = false) {\n  entity(id: $id) {\n    measurements(inherited: $inherited, parts: $parts) {\n      ...Event\n      __typename\n    }\n    __typename\n  }\n}'

class ChannelLabellingQueryChannelLabellingEntities(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsAnchor(BaseModel):
    """The axis-agnostic hub that pins metadata spokes (microscope, rig, MRI and CT scanner and electron microscope state, OME and acquisition metadata, value histograms, channel labels, light paths, phasor distributions and calibrations) to specific coordinates of an array, table or sparse dataset. Exactly one of `dataset`, `table` and `sparse` is set"""
    __identifier__: ClassVar[Literal['@mikro/coordinateanchor']] = '@mikro/coordinateanchor'
    typename: Literal['CoordinateAnchor'] = Field(alias='__typename', default='CoordinateAnchor', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsFluorophoresKind(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsFluorophores(BaseModel):
    """A fluorophore or stain a channel detects, and how that is known"""
    typename: Literal['DetectedFluorophore'] = Field(alias='__typename', default='DetectedFluorophore', exclude=True)
    kind: ChannelLabellingQueryChannelLabellingChannelsFluorophoresKind
    source: ChannelEvidence
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsCandidates(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsShowsKind(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsShowsVia(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsShowsPath(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    key: str
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannelsShows(BaseModel):
    """A kind a channel shows, and how that is known"""
    typename: Literal['ShownKind'] = Field(alias='__typename', default='ShownKind', exclude=True)
    kind: ChannelLabellingQueryChannelLabellingChannelsShowsKind
    source: ChannelEvidence
    via: ChannelLabellingQueryChannelLabellingChannelsShowsVia | None = Field(default=None)
    'The fluorophore or stain it shows through'
    path: tuple[ChannelLabellingQueryChannelLabellingChannelsShowsPath, ...]
    'From the fluorophore or stain to the kind: it, then each reagent in the chain'
    asserted: bool
    'A stored LABELS says so too (redundant when DERIVED)'
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabellingChannels(BaseModel):
    """One channel: what it detects and what it shows"""
    typename: Literal['ChannelReading'] = Field(alias='__typename', default='ChannelReading', exclude=True)
    index: int | None = Field(default=None)
    'Its index on the `c` axis; null for a dataset without one'
    name: str | None = Field(default=None)
    'Its recorded label'
    anchor: ChannelLabellingQueryChannelLabellingChannelsAnchor | None = Field(default=None)
    'Its anchor, once anything was said about it'
    fluorophores: tuple[ChannelLabellingQueryChannelLabellingChannelsFluorophores, ...]
    'What it detects: fluorophores; on a transmitted-light channel, stains'
    candidates: tuple[ChannelLabellingQueryChannelLabellingChannelsCandidates, ...]
    'Undecided: the fluorophores that could be it. Settle with a DETECTS mention'
    shows: tuple[ChannelLabellingQueryChannelLabellingChannelsShows, ...]
    conflict: str | None = Field(default=None)
    'A stored LABELS the records contradict'
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQueryChannelLabelling(BaseModel):
    """What each channel of a dataset shows, computed from the records"""
    typename: Literal['ChannelLabelling'] = Field(alias='__typename', default='ChannelLabelling', exclude=True)
    acquired_at: datetime | None = Field(default=None, alias='acquiredAt')
    'When it was acquired; null means unknown, so every event counted'
    entities: tuple[ChannelLabellingQueryChannelLabellingEntities, ...]
    'What the dataset measures'
    channels: tuple[ChannelLabellingQueryChannelLabellingChannels, ...]
    model_config = ConfigDict(frozen=True)

class ChannelLabellingQuery(BaseModel):
    """ What each channel shows, computed from stains: nothing stored."""
    channel_labelling: ChannelLabellingQueryChannelLabelling = Field(alias='channelLabelling')
    "What each channel of a dataset shows, computed from its stains: its fluorophore (asserted, named or matched by spectrum) and where the reagents' bonds lead from it. Nothing is stored; a contradicting LABELS is reported"

    class Arguments(BaseModel):
        """Arguments for ChannelLabelling """
        dataset: ID

    class Meta:
        """Meta class for ChannelLabelling """
        document = 'query ChannelLabelling($dataset: ID!) {\n  channelLabelling(dataset: $dataset) {\n    acquiredAt\n    entities {\n      id\n      name\n      __typename\n    }\n    channels {\n      index\n      name\n      anchor {\n        id\n        __typename\n      }\n      fluorophores {\n        kind {\n          id\n          key\n          __typename\n        }\n        source\n        __typename\n      }\n      candidates {\n        id\n        key\n        __typename\n      }\n      shows {\n        kind {\n          id\n          key\n          __typename\n        }\n        source\n        via {\n          id\n          key\n          __typename\n        }\n        path {\n          id\n          key\n          __typename\n        }\n        asserted\n        __typename\n      }\n      conflict\n      __typename\n    }\n    __typename\n  }\n}'

class GetProjectDesignQuery(BaseModel):
    """No documentation found for this operation."""
    project: ProjectDesign
    'Get a project by ID'

    class Arguments(BaseModel):
        """Arguments for GetProjectDesign """
        id: ID

    class Meta:
        """Meta class for GetProjectDesign """
        document = 'fragment EventRule on EventRule {\n  protocol\n  role\n  where {\n    parameter\n    equals\n    __typename\n  }\n  has {\n    attribute\n    equals\n    __typename\n  }\n  withKind {\n    id\n    key\n    label\n    __typename\n  }\n  withEntity\n  after\n  before\n  __typename\n}\n\nfragment ProjectDesign on Project {\n  id\n  name\n  blinded\n  owned\n  codeNames\n  layout {\n    key\n    label\n    kinds {\n      id\n      key\n      label\n      __typename\n    }\n    categories\n    min\n    max\n    include {\n      ...EventRule\n      __typename\n    }\n    members {\n      id\n      name\n      __typename\n    }\n    included\n    __typename\n  }\n  groups {\n    key\n    label\n    slot\n    rule {\n      ...EventRule\n      __typename\n    }\n    members {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n  allocation {\n    entity {\n      id\n      name\n      __typename\n    }\n    groups\n    status\n    __typename\n  }\n  blindTo {\n    protocol {\n      id\n      name\n      __typename\n    }\n    hide\n    roles\n    __typename\n  }\n  blindAttributes {\n    kind {\n      id\n      key\n      __typename\n    }\n    attributes\n    __typename\n  }\n  __typename\n}\n\nquery GetProjectDesign($id: ID!) {\n  project(id: $id) {\n    ...ProjectDesign\n    __typename\n  }\n}'

class PreviewProjectDesignQueryPreviewProjectDesignSlots(BaseModel):
    """A slot as the design would fill it"""
    typename: Literal['SlotPreview'] = Field(alias='__typename', default='SlotPreview', exclude=True)
    key: str
    count: int
    included: int
    'How many its rule brings in'
    model_config = ConfigDict(frozen=True)

class PreviewProjectDesignQueryPreviewProjectDesignGroups(BaseModel):
    """A group as the recorded events would fill it"""
    typename: Literal['GroupPreview'] = Field(alias='__typename', default='GroupPreview', exclude=True)
    key: str
    count: int
    model_config = ConfigDict(frozen=True)

class PreviewProjectDesignQueryPreviewProjectDesign(BaseModel):
    """What a design would do, worked out and thrown away: nothing is saved"""
    typename: Literal['ProjectDesignPreview'] = Field(alias='__typename', default='ProjectDesignPreview', exclude=True)
    slots: tuple[PreviewProjectDesignQueryPreviewProjectDesignSlots, ...]
    groups: tuple[PreviewProjectDesignQueryPreviewProjectDesignGroups, ...]
    unassigned: int
    conflicts: int
    error: str | None = Field(default=None)
    'Why it would be refused, if it would'
    model_config = ConfigDict(frozen=True)

class PreviewProjectDesignQuery(BaseModel):
    """No documentation found for this operation."""
    preview_project_design: PreviewProjectDesignQueryPreviewProjectDesign = Field(alias='previewProjectDesign')
    'What a project design would do: how full each slot, how big each group, how many subjects unassigned or in conflict, or why it would be refused. Worked out and rolled back; nothing is saved'

    class Arguments(BaseModel):
        """Arguments for PreviewProjectDesign """
        input: DesignProjectInput

    class Meta:
        """Meta class for PreviewProjectDesign """
        document = 'query PreviewProjectDesign($input: DesignProjectInput!) {\n  previewProjectDesign(input: $input) {\n    slots {\n      key\n      count\n      included\n      __typename\n    }\n    groups {\n      key\n      count\n      __typename\n    }\n    unassigned\n    conflicts\n    error\n    __typename\n  }\n}'

class LookupKindsQueryLookupKinds(BaseModel):
    """An entry found in a public database: what a kind could be named by, and the facts it brings"""
    typename: Literal['KindCandidate'] = Field(alias='__typename', default='KindCandidate', exclude=True)
    source: KindSource
    accession: str
    label: str
    description: str | None = Field(default=None)
    url: str
    smiles: str | None = Field(default=None)
    'PubChem: its structure'
    formula: str | None = Field(default=None)
    'PubChem: its molecular formula'
    molecular_weight: float | None = Field(default=None, alias='molecularWeight')
    'PubChem: its molecular weight (g/mol)'
    excitation_peak: Length | None = Field(default=None, alias='excitationPeak')
    'FPbase: its excitation peak'
    emission_peak: Length | None = Field(default=None, alias='emissionPeak')
    'FPbase: its emission peak'
    organism: str | None = Field(default=None)
    'UniProt: the organism'
    host: str | None = Field(default=None)
    'Antibody Registry: the species it was raised in'
    target: str | None = Field(default=None)
    'Antibody Registry: its target'
    conjugate: str | None = Field(default=None)
    'Antibody Registry: what it is conjugated to'
    model_config = ConfigDict(frozen=True)

class LookupKindsQuery(BaseModel):
    """ Search a public database for entries to name a kind by; nothing is stored."""
    lookup_kinds: tuple[LookupKindsQueryLookupKinds, ...] = Field(alias='lookupKinds')
    'Search a public database (PubChem, UniProt, FPbase, Antibody Registry) for entries to name a kind by, with the facts they bring: structure, peaks, host and target. Nothing is stored'

    class Arguments(BaseModel):
        """Arguments for LookupKinds """
        database: KindSource
        search: str
        limit: Annotated[int | None, GraphQLDefault('8')] = Field(default=None)

    class Meta:
        """Meta class for LookupKinds """
        document = 'query LookupKinds($database: KindSource!, $search: String!, $limit: Int = 8) {\n  lookupKinds(database: $database, search: $search, limit: $limit) {\n    source\n    accession\n    label\n    description\n    url\n    smiles\n    formula\n    molecularWeight\n    excitationPeak\n    emissionPeak\n    organism\n    host\n    target\n    conjugate\n    __typename\n  }\n}'

class MarkingOptionsQuery(BaseModel):
    """ Before a shape is drawn: the structures' features in the sample it may mark."""
    marking_options: tuple[MarkingOption, ...] = Field(alias='markingOptions')
    "Before a shape is drawn: the features of the STRUCTUREs inside a sample whose kind declares them for a shape of `annotationKind` (a feature taking anything is not offered for it), as `soma of Neuron 7`, matching every word typed. The sample is `within`, or the one the data under `start` measures (the nearest, most specific; several are refused, naming them; none lists nothing). A feature whose linkables require descriptors is judged on what the shape will be: its kind, and the axes of its collection when `start` is a collection or a shape in one. Marked here (the collection's shapes), then marked lately, then newest; a feature that is ONE and marked is `taken` and last"

    class Arguments(BaseModel):
        """Arguments for MarkingOptions """
        start: LineageRootInput
        within: ID | None = Field(default=None)
        annotation_kind: AnnotationKind | None = Field(validation_alias=AliasChoices('annotation_kind', 'annotationKind'), serialization_alias='annotationKind', default=None)
        search: str | None = Field(default=None)
        limit: Annotated[int | None, GraphQLDefault('30')] = Field(default=None)

    class Meta:
        """Meta class for MarkingOptions """
        document = 'fragment MarkingOption on MarkingOption {\n  value\n  label\n  description\n  group\n  entity\n  feature\n  taken\n  marks\n  __typename\n}\n\nquery MarkingOptions($start: LineageRootInput!, $within: ID, $annotationKind: AnnotationKind, $search: String, $limit: Int! = 30) {\n  markingOptions(\n    start: $start\n    within: $within\n    annotationKind: $annotationKind\n    search: $search\n    limit: $limit\n  ) {\n    ...MarkingOption\n    __typename\n  }\n}'

class SubjectsQuery(BaseModel):
    """ What data is about, through what it was made from: nearest first."""
    subjects: tuple[Subject, ...]
    "What some data is about, through what it was made from: the MEASURES mentions of `start` and of every container `up` hops up its lineage, nearest first, each with `depth` and the container it was said of (`via`). A mask, a table or a crop says nothing of its own and answers with its image's; a shape (or a collection, by its newest shapes) answers with what the images it OVERLAPS measure, one hop up, wherever both are registered. Computed on every read; nothing is stored"

    class Arguments(BaseModel):
        """Arguments for Subjects """
        start: LineageRootInput
        up: Annotated[int | None, GraphQLDefault('4')] = Field(default=None)

    class Meta:
        """Meta class for Subjects """
        document = 'fragment InstanceMention on InstanceMention {\n  id\n  verb\n  entity {\n    id\n    name\n    __typename\n  }\n  anchor {\n    id\n    __typename\n  }\n  annotation {\n    id\n    __typename\n  }\n  segmentation {\n    id\n    __typename\n  }\n  label\n  scalar {\n    id\n    __typename\n  }\n  measurement {\n    id\n    start\n    __typename\n  }\n  __typename\n}\n\nfragment Subject on Subject {\n  mention {\n    ...InstanceMention\n    __typename\n  }\n  depth\n  via {\n    key\n    kind\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nquery Subjects($start: LineageRootInput!, $up: Int! = 4) {\n  subjects(start: $start, up: $up) {\n    ...Subject\n    __typename\n  }\n}'

class EntityFramesQueryEntityFrame(CoordinateSystemTrait, BaseModel):
    """A named coordinate space: a node in the transformation graph. Its axes are ordered, and that order is the order of the array's dimensions"""
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class EntityFramesQueryEntity(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    frame: EntityFramesQueryEntityFrame | None = Field(default=None)
    "A specimen's main frame: what its other frames align to"
    frames: tuple[SpecimenFrame, ...]
    "A specimen's frames, one per time it was measured; a structure's or reagent's: none"
    model_config = ConfigDict(frozen=True)

class EntityFramesQuery(BaseModel):
    """ A specimen's frames, one per time it was measured; its main one first in `frame`."""
    entity: EntityFramesQueryEntity
    'Get an entity by ID'

    class Arguments(BaseModel):
        """Arguments for EntityFrames """
        id: ID

    class Meta:
        """Meta class for EntityFrames """
        document = 'fragment SpecimenFrame on SpecimenFrame {\n  id\n  frame {\n    id\n    name\n    __typename\n  }\n  event {\n    id\n    __typename\n  }\n  main\n  aligned\n  createdAt\n  __typename\n}\n\nquery EntityFrames($id: ID!) {\n  entity(id: $id) {\n    id\n    frame {\n      id\n      __typename\n    }\n    frames {\n      ...SpecimenFrame\n      __typename\n    }\n    __typename\n  }\n}'

class IdentitySupportQueryIdentitySupport(BaseModel):
    """Whether this server stores identities, and whether you may see them"""
    typename: Literal['IdentitySupport'] = Field(alias='__typename', default='IdentitySupport', exclude=True)
    enabled: bool
    'Identities may be stored here; off, the server is pseudonymised'
    may_reveal: bool = Field(alias='mayReveal')
    'You are a custodian, through an app granted `mikro_identities`'
    model_config = ConfigDict(frozen=True)

class IdentitySupportQuery(BaseModel):
    """ Whether this server stores identities, and whether this caller may see them."""
    identity_support: IdentitySupportQueryIdentitySupport = Field(alias='identitySupport')
    'Whether this server stores identities (off: pseudonymised), and whether you may see them'

    class Arguments(BaseModel):
        """Arguments for IdentitySupport """
        pass

    class Meta:
        """Meta class for IdentitySupport """
        document = 'query IdentitySupport {\n  identitySupport {\n    enabled\n    mayReveal\n    __typename\n  }\n}'

class GetEntityGraphQuery(BaseModel):
    """ The entities, events and data around an entity, an event or a project's members, `depth` hops.
 `lineage` DOWN follows its lifetime on; `partners` / `events` narrow whom and through which events."""
    entity_graph: EntityGraph = Field(alias='entityGraph')
    "The entities, events and data around an entity, an event or a project's members, `depth` hops: what each is part of and its parts, its relations, the events it took part in, what it was made from and into, the data mentioning it. `lineage` walks only down (its lifetime on) or up; `partners` and `events` narrow whom and through which events; CONTINUES (in `include`) chains each entity's events in time. Data ends the walk: its key is `lineage`'s, which walks on. Blinding holds: coded names, hidden events and withheld roles left out"

    class Arguments(BaseModel):
        """Arguments for GetEntityGraph """
        start: EntityGraphRootInput
        depth: Annotated[int | None, GraphQLDefault('2')] = Field(default=None)
        limit: Annotated[int | None, GraphQLDefault('300')] = Field(default=None)
        fanout: Annotated[int | None, GraphQLDefault('50')] = Field(default=None)
        include: list[EntityGraphEdgeKind] | None = Field(default=None)
        lineage: Annotated[EntityGraphLineage | None, GraphQLDefault('BOTH')] = Field(default=None)
        partners: EntityGraphPartnerFilter | None = Field(default=None)
        events: EntityGraphEventFilter | None = Field(default=None)

    class Meta:
        """Meta class for GetEntityGraph """
        document = 'fragment EntityGraphEdge on EntityGraphEdge {\n  key\n  kind\n  source\n  target\n  label\n  inverseLabel\n  relationType\n  sourceFeature\n  targetFeature\n  role\n  sourceRole\n  entity\n  direction\n  verb\n  event\n  __typename\n}\n\nfragment EntityGraphNode on EntityGraphNode {\n  key\n  kind\n  id\n  name\n  depth\n  hasMore\n  more {\n    kind\n    count\n    __typename\n  }\n  lineageKind\n  entityKind {\n    id\n    key\n    label\n    category\n    symbol {\n      hash\n      source\n      __typename\n    }\n    __typename\n  }\n  coded\n  category\n  start\n  end\n  setup\n  setupName\n  protocol {\n    id\n    name\n    symbol {\n      hash\n      source\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment EntityGraph on EntityGraph {\n  roots\n  truncated\n  nodes {\n    ...EntityGraphNode\n    __typename\n  }\n  edges {\n    ...EntityGraphEdge\n    __typename\n  }\n  __typename\n}\n\nquery GetEntityGraph($start: EntityGraphRootInput!, $depth: Int! = 2, $limit: Int! = 300, $fanout: Int! = 50, $include: [EntityGraphEdgeKind!], $lineage: EntityGraphLineage! = BOTH, $partners: EntityGraphPartnerFilter, $events: EntityGraphEventFilter) {\n  entityGraph(\n    start: $start\n    depth: $depth\n    limit: $limit\n    fanout: $fanout\n    include: $include\n    lineage: $lineage\n    partners: $partners\n    events: $events\n  ) {\n    ...EntityGraph\n    __typename\n  }\n}'

class UnfoldEntityGraphQuery(BaseModel):
    """ Walk on from nodes a client shows; `exclude` what it already draws."""
    entity_graph_unfold: EntityGraph = Field(alias='entityGraphUnfold')
    'Walk on from nodes of an entity graph a client shows (`keys`), with their own filters: the nodes in `exclude` (what it already draws) are not sent again nor take a place in `fanout`, but edges to them are'

    class Arguments(BaseModel):
        """Arguments for UnfoldEntityGraph """
        keys: list[ID]
        exclude: list[ID] | None = Field(default=None)
        depth: Annotated[int | None, GraphQLDefault('1')] = Field(default=None)
        limit: Annotated[int | None, GraphQLDefault('300')] = Field(default=None)
        fanout: Annotated[int | None, GraphQLDefault('50')] = Field(default=None)
        include: list[EntityGraphEdgeKind] | None = Field(default=None)
        lineage: Annotated[EntityGraphLineage | None, GraphQLDefault('BOTH')] = Field(default=None)
        partners: EntityGraphPartnerFilter | None = Field(default=None)
        events: EntityGraphEventFilter | None = Field(default=None)

    class Meta:
        """Meta class for UnfoldEntityGraph """
        document = 'fragment EntityGraphEdge on EntityGraphEdge {\n  key\n  kind\n  source\n  target\n  label\n  inverseLabel\n  relationType\n  sourceFeature\n  targetFeature\n  role\n  sourceRole\n  entity\n  direction\n  verb\n  event\n  __typename\n}\n\nfragment EntityGraphNode on EntityGraphNode {\n  key\n  kind\n  id\n  name\n  depth\n  hasMore\n  more {\n    kind\n    count\n    __typename\n  }\n  lineageKind\n  entityKind {\n    id\n    key\n    label\n    category\n    symbol {\n      hash\n      source\n      __typename\n    }\n    __typename\n  }\n  coded\n  category\n  start\n  end\n  setup\n  setupName\n  protocol {\n    id\n    name\n    symbol {\n      hash\n      source\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment EntityGraph on EntityGraph {\n  roots\n  truncated\n  nodes {\n    ...EntityGraphNode\n    __typename\n  }\n  edges {\n    ...EntityGraphEdge\n    __typename\n  }\n  __typename\n}\n\nquery UnfoldEntityGraph($keys: [ID!]!, $exclude: [ID!], $depth: Int! = 1, $limit: Int! = 300, $fanout: Int! = 50, $include: [EntityGraphEdgeKind!], $lineage: EntityGraphLineage! = BOTH, $partners: EntityGraphPartnerFilter, $events: EntityGraphEventFilter) {\n  entityGraphUnfold(\n    keys: $keys\n    exclude: $exclude\n    depth: $depth\n    limit: $limit\n    fanout: $fanout\n    include: $include\n    lineage: $lineage\n    partners: $partners\n    events: $events\n  ) {\n    ...EntityGraph\n    __typename\n  }\n}'

class GetFileQuery(BaseModel):
    """No documentation found for this operation."""
    file: File
    'Get a single file by ID'

    class Arguments(BaseModel):
        """Arguments for GetFile """
        id: ID

    class Meta:
        """Meta class for GetFile """
        document = 'fragment BigFileStore on BigFileStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment File on File {\n  descriptors\n  id\n  name\n  store {\n    ...BigFileStore\n    __typename\n  }\n  __typename\n}\n\nquery GetFile($id: ID!) {\n  file(id: $id) {\n    ...File\n    __typename\n  }\n}'

class SearchFilesQueryOptions(FileTrait, BaseModel):
    """A file in its original format (e.g. a microscopy vendor file), stored in a BigFileStore. Files are the raw bytes that array datasets, table datasets and mesh collections are converted from."""
    __identifier__: ClassVar[Literal['@mikro/file']] = '@mikro/file'
    typename: Literal['File'] = Field(alias='__typename', default='File', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchFilesQuery(BaseModel):
    """ What a port's picker asks: `$requires` is the port's own constraints, handed on
 unchanged (an importer's `@mikro/extension IN [...]`)."""
    options: tuple[SearchFilesQueryOptions, ...]
    'List files (raw microscopy files such as .czi or .ome.tiff)'

    class Arguments(BaseModel):
        """Arguments for SearchFiles """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchFiles """
        document = 'query SearchFiles($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: files(\n    filters: { search: $search, ids: $values, requires: $requires }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class GetFixtureQuery(BaseModel):
    """No documentation found for this operation."""
    fixture: Fixture
    'Get a single fixture by ID'

    class Arguments(BaseModel):
        """Arguments for GetFixture """
        id: ID

    class Meta:
        """Meta class for GetFixture """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment FixtureLens on FixtureLens {\n  descriptors\n  id\n  name\n  kind\n  fixture {\n    id\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}\n\nfragment KulisseStore on KulisseStore {\n  id\n  key\n  bucket\n  path\n  sizeBytes\n  ref\n  bounds\n  nodes\n  joints\n  warnings\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment Fixture on Fixture {\n  key\n  descriptors\n  id\n  name\n  label\n  bounds\n  createdAt\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...KulisseStore\n    __typename\n  }\n  fullLens {\n    ...FixtureLens\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}\n\nquery GetFixture($id: ID!) {\n  fixture(id: $id) {\n    ...Fixture\n    __typename\n  }\n}'

class GetFixturesQuery(BaseModel):
    """No documentation found for this operation."""
    fixtures: tuple[Fixture, ...]
    'List fixtures (binary glTF scenes of hardware around the sample, each in a unit-carrying coordinate system of its own)'

    class Arguments(BaseModel):
        """Arguments for GetFixtures """
        filters: FixtureFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for GetFixtures """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment FixtureLens on FixtureLens {\n  descriptors\n  id\n  name\n  kind\n  fixture {\n    id\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}\n\nfragment KulisseStore on KulisseStore {\n  id\n  key\n  bucket\n  path\n  sizeBytes\n  ref\n  bounds\n  nodes\n  joints\n  warnings\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment Fixture on Fixture {\n  key\n  descriptors\n  id\n  name\n  label\n  bounds\n  createdAt\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...KulisseStore\n    __typename\n  }\n  fullLens {\n    ...FixtureLens\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}\n\nquery GetFixtures($filters: FixtureFilter, $pagination: OffsetPaginationInput) {\n  fixtures(filters: $filters, pagination: $pagination) {\n    ...Fixture\n    __typename\n  }\n}'

class SearchFixturesQueryOptions(BaseModel):
    """A piece of hardware around the sample -- a coverslip, a dish, a holder -- stored as one binary glTF. Ask its `store` for an `accessGrant` and load the file whole; its space's axes carry the units its vertices are in"""
    __identifier__: ClassVar[Literal['@mikro/fixture']] = '@mikro/fixture'
    typename: Literal['Fixture'] = Field(alias='__typename', default='Fixture', exclude=True)
    value: ID
    label: str
    "What to call this model: its name, or its file's original name when it has none"
    model_config = ConfigDict(frozen=True)

class SearchFixturesQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchFixturesQueryOptions, ...]
    'List fixtures (binary glTF scenes of hardware around the sample, each in a unit-carrying coordinate system of its own)'

    class Arguments(BaseModel):
        """Arguments for SearchFixtures """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchFixtures """
        document = 'query SearchFixtures($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: fixtures(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label\n    __typename\n  }\n}'

class GetFolderQuery(BaseModel):
    """No documentation found for this operation."""
    folder: Folder
    'Get a single folder by ID'

    class Arguments(BaseModel):
        """Arguments for GetFolder """
        id: ID

    class Meta:
        """Meta class for GetFolder """
        document = 'fragment Folder on Folder {\n  descriptors\n  id\n  name\n  description\n  parent {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nquery GetFolder($id: ID!) {\n  folder(id: $id) {\n    ...Folder\n    __typename\n  }\n}'

class SearchFoldersQueryOptions(BaseModel):
    """A folder is a collection of the things mikro stores. It mimics a folder in a file system and is the top-level container for organising data."""
    __identifier__: ClassVar[Literal['@mikro/folder']] = '@mikro/folder'
    typename: Literal['Folder'] = Field(alias='__typename', default='Folder', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchFoldersQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchFoldersQueryOptions, ...]
    'List folders (collections of images, files and tables)'

    class Arguments(BaseModel):
        """Arguments for SearchFolders """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchFolders """
        document = 'query SearchFolders($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: folders(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class GetGridQuery(BaseModel):
    """No documentation found for this operation."""
    grid: Grid
    'Get a single grid by ID'

    class Arguments(BaseModel):
        """Arguments for GetGrid """
        id: ID

    class Meta:
        """Meta class for GetGrid """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment GridLayer on GridLayer {\n  id\n  kind\n  name\n  grid {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  colormap\n  min\n  max\n  placement\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    __typename\n  }\n  ... on HeatmapGridLayer {\n    heatmapLens: lens {\n      id\n      name\n    }\n  }\n  ... on CellsGridLayer {\n    cellsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    cellsTable: tableDataset {\n      id\n      name\n    }\n    valueColumn\n    valueUnit\n  }\n  __typename\n}\n\nfragment Grid on Grid {\n  descriptors\n  id\n  name\n  description\n  rowAxis {\n    ...Axis\n    __typename\n  }\n  columnAxis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  gridLayers: layers {\n    ...GridLayer\n    __typename\n  }\n  __typename\n}\n\nquery GetGrid($id: ID!) {\n  grid(id: $id) {\n    ...Grid\n    __typename\n  }\n}'

class SearchGridsQueryOptions(GridTrait, BaseModel):
    """A composition that shows **which**: its rows and columns are the members of its world's one or two enumerating axes (INDEX, CHANNEL, CATEGORY), in order and with no distance between them, and a value is drawn as a cell's colour. Beside a scene, which shows *where* (screen axes a place), and a chart, which shows *how much* (values as position): row 3 of a grid comes after row 2, it is not one unit from it. Examples: a sparse matrix of genes against cells as a heatmap; a long-form table's mean per cell and channel; a plate's wells. It adopts its world -- the space whose members it lays out -- names data through lenses and owns none of it"""
    __identifier__: ClassVar[Literal['@mikro/grid']] = '@mikro/grid'
    typename: Literal['Grid'] = Field(alias='__typename', default='Grid', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchGridsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchGridsQueryOptions, ...]
    "List grids (compositions laying out the members of one or two enumerating axes: a heatmap of genes against cells, a table's cells against channels)"

    class Arguments(BaseModel):
        """Arguments for SearchGrids """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchGrids """
        document = 'query SearchGrids($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: grids(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class ListGridsQuery(BaseModel):
    """No documentation found for this operation."""
    grids: tuple[Grid, ...]
    "List grids (compositions laying out the members of one or two enumerating axes: a heatmap of genes against cells, a table's cells against channels)"

    class Arguments(BaseModel):
        """Arguments for ListGrids """
        filters: GridFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListGrids """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment GridLayer on GridLayer {\n  id\n  kind\n  name\n  grid {\n    id\n    name\n    __typename\n  }\n  visible\n  order\n  opacity\n  colormap\n  min\n  max\n  placement\n  asAffine {\n    matrix\n    inputAxes\n    outputAxes\n    total\n    __typename\n  }\n  ... on HeatmapGridLayer {\n    heatmapLens: lens {\n      id\n      name\n    }\n  }\n  ... on CellsGridLayer {\n    cellsLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    cellsTable: tableDataset {\n      id\n      name\n    }\n    valueColumn\n    valueUnit\n  }\n  __typename\n}\n\nfragment Grid on Grid {\n  descriptors\n  id\n  name\n  description\n  rowAxis {\n    ...Axis\n    __typename\n  }\n  columnAxis {\n    ...Axis\n    __typename\n  }\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  gridLayers: layers {\n    ...GridLayer\n    __typename\n  }\n  __typename\n}\n\nquery ListGrids($filters: GridFilter, $pagination: OffsetPaginationInput) {\n  grids(filters: $filters, pagination: $pagination) {\n    ...Grid\n    __typename\n  }\n}'

class GetInstrumentQuery(BaseModel):
    """No documentation found for this operation."""
    instrument: Instrument
    'Get a single instrument by ID'

    class Arguments(BaseModel):
        """Arguments for GetInstrument """
        id: ID

    class Meta:
        """Meta class for GetInstrument """
        document = 'fragment EmHardware on EmHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on EmSource {\n      emitter\n      material\n      energySpread\n    }\n    ... on EmLens {\n      role\n      sphericalAberration\n      chromaticAberration\n      focalLength\n    }\n    ... on EmAperture {\n      role\n      diameter\n    }\n    ... on EmCorrector {\n      role\n      corrects\n    }\n    ... on EmMonochromator {\n      energySpread\n    }\n    ... on EmEnergyFilter {\n      inColumn\n    }\n    ... on EmDetector {\n      detectorType\n      pixelSize\n    }\n    ... on EmStage {\n      maxTilt\n      cryo\n    }\n    ... on EmIonColumn {\n      species\n    }\n    ... on EmCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}\n\nfragment MrHardware on MrHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on MrMagnet {\n      fieldStrength\n      bore\n    }\n    ... on MrGradient {\n      maxAmplitude\n      maxSlewRate\n    }\n    ... on MrCoil {\n      coilType\n      transmits\n      receives\n      channels\n      nuclei\n    }\n    ... on MrCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}\n\nfragment Instrument on Instrument {\n  id\n  ref\n  name\n  modality\n  createdAt\n  mrHardware {\n    ...MrHardware\n    __typename\n  }\n  emHardware {\n    ...EmHardware\n    __typename\n  }\n  graph {\n    elements {\n      id\n      label\n      kind\n      manufacturer\n      model\n      serialNumber\n      partKey\n      asset\n      __typename\n    }\n    edges {\n      id\n      sourceElementId\n      sourcePortId\n      targetElementId\n      targetPortId\n      __typename\n    }\n    groups {\n      name\n      elements\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nquery GetInstrument($id: ID!) {\n  instrument(id: $id) {\n    ...Instrument\n    __typename\n  }\n}'

class SearchInstrumentsQuery(BaseModel):
    """No documentation found for this operation."""
    instruments: tuple[Instrument, ...]
    'List instruments (microscope optics, MR and CT scanners, ephys rigs; each stored once by its content)'

    class Arguments(BaseModel):
        """Arguments for SearchInstruments """
        search: str | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for SearchInstruments """
        document = 'fragment EmHardware on EmHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on EmSource {\n      emitter\n      material\n      energySpread\n    }\n    ... on EmLens {\n      role\n      sphericalAberration\n      chromaticAberration\n      focalLength\n    }\n    ... on EmAperture {\n      role\n      diameter\n    }\n    ... on EmCorrector {\n      role\n      corrects\n    }\n    ... on EmMonochromator {\n      energySpread\n    }\n    ... on EmEnergyFilter {\n      inColumn\n    }\n    ... on EmDetector {\n      detectorType\n      pixelSize\n    }\n    ... on EmStage {\n      maxTilt\n      cryo\n    }\n    ... on EmIonColumn {\n      species\n    }\n    ... on EmCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}\n\nfragment MrHardware on MrHardware {\n  components {\n    __typename\n    id\n    kind\n    label\n    manufacturer\n    model\n    serialNumber\n    ... on MrMagnet {\n      fieldStrength\n      bore\n    }\n    ... on MrGradient {\n      maxAmplitude\n      maxSlewRate\n    }\n    ... on MrCoil {\n      coilType\n      transmits\n      receives\n      channels\n      nuclei\n    }\n    ... on MrCustomComponent {\n      customKind\n      description\n      settings {\n        name\n        quantity\n        number\n        text\n        flag\n      }\n    }\n  }\n  groups {\n    name\n    components\n    __typename\n  }\n  __typename\n}\n\nfragment Instrument on Instrument {\n  id\n  ref\n  name\n  modality\n  createdAt\n  mrHardware {\n    ...MrHardware\n    __typename\n  }\n  emHardware {\n    ...EmHardware\n    __typename\n  }\n  graph {\n    elements {\n      id\n      label\n      kind\n      manufacturer\n      model\n      serialNumber\n      partKey\n      asset\n      __typename\n    }\n    edges {\n      id\n      sourceElementId\n      sourcePortId\n      targetElementId\n      targetPortId\n      __typename\n    }\n    groups {\n      name\n      elements\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nquery SearchInstruments($search: String, $pagination: OffsetPaginationInput) {\n  instruments(filters: { search: $search }, pagination: $pagination) {\n    ...Instrument\n    __typename\n  }\n}'

class GetPartQuery(BaseModel):
    """No documentation found for this operation."""
    part: Part
    'Get a single part by ID'

    class Arguments(BaseModel):
        """Arguments for GetPart """
        id: ID

    class Meta:
        """Meta class for GetPart """
        document = 'fragment Part on Part {\n  id\n  key\n  kind\n  label\n  manufacturer\n  model\n  serialNumber\n  createdAt\n  standsFor {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nquery GetPart($id: ID!) {\n  part(id: $id) {\n    ...Part\n    __typename\n  }\n}'

class ListPartsQuery(BaseModel):
    """No documentation found for this operation."""
    parts: tuple[Part, ...]
    'List parts (pieces of hardware by the key their converter gave them: lens types, detectors, lasers, stands)'

    class Arguments(BaseModel):
        """Arguments for ListParts """
        filters: PartFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListParts """
        document = 'fragment Part on Part {\n  id\n  key\n  kind\n  label\n  manufacturer\n  model\n  serialNumber\n  createdAt\n  standsFor {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nquery ListParts($filters: PartFilter, $pagination: OffsetPaginationInput) {\n  parts(filters: $filters, pagination: $pagination) {\n    ...Part\n    __typename\n  }\n}'

class GetLayerQueryLayerBase(BaseModel):
    """A layer placed in a scene and alpha-blended over the layers below it. It carries view state only: a spatial fact is a coordinate system or a transformation edge, never a field here, and every spatial question a layer answers -- `pathToWorld`, `placement`, `placementValidity`, `placementInvariance` -- is derived from the graph on read and stored nowhere, so refining one edge updates every layer that looks through it. Which columns hold a point layer's coordinates is likewise the table dataset's declaration, not a per-layer copy. The concrete kind carries its own data source and render settings: IntensityLayer, RgbLayer, PhasorLayer and LabelLayer each state a recipe of fixed shape as fields, ImageLayer carries a composable render graph for the layers that genuinely composite, and AnnotationLayer, PointLayer, TrackLayer, MeshLayer and NetworkLayer draw through a lens over a collection or a table -- every layer, of every kind, draws through a lens of its source's kind."""
    model_config = ConfigDict(frozen=True)

class GetLayerQueryLayerBaseAnnotationLayer(LayerAnnotationLayer, GetLayerQueryLayerBase, BaseModel):
    """A layer that renders an annotation collection's drawn shapes (polygons, boxes, ellipses, lines, paths) in a scene. One layer per collection: per-shape styling lives on the annotations themselves."""
    typename: Literal['AnnotationLayer'] = Field(alias='__typename', default='AnnotationLayer', exclude=True)

class GetLayerQueryLayerBaseFixtureLayer(LayerFixtureLayer, GetLayerQueryLayerBase, BaseModel):
    """A layer that renders a fixture -- a coverslip, a dish, a holder -- placed in a scene. The model's own materials are drawn unless `materialColor` overrides them."""
    typename: Literal['FixtureLayer'] = Field(alias='__typename', default='FixtureLayer', exclude=True)

class GetLayerQueryLayerBaseImageLayer(LayerImageLayer, GetLayerQueryLayerBase, BaseModel):
    """The general image layer: array (lens) data rendered through a composable render graph. The kind for a layer that actually **composites** -- several channels blended together, a hand-authored transfer curve, a solid tint, per-channel opacity. When the recipe's shape is fixed instead, one of IntensityLayer, RgbLayer or PhasorLayer says so directly and carries its settings as fields, which is why those are not this type with a flag. Its rendering is described entirely by the render graph; its placement, entirely by the coordinate graph."""
    typename: Literal['ImageLayer'] = Field(alias='__typename', default='ImageLayer', exclude=True)

class GetLayerQueryLayerBaseIntensityLayer(LayerIntensityLayer, GetLayerQueryLayerBase, BaseModel):
    """A single-channel lens through one colormap -- or one solid tint -- with contrast limits and gamma, optionally projected over z. Which channel is drawn is the lens' selection, not a field here. The fluorescence workhorse, and the layer a renderer can take straight to a single-channel texture and a LUT without walking a tree. Its settings are fields rather than a render graph because there is nothing here to composite: the graph form of this was a blend node with a single child, and additively blending one thing is that thing. Anything that *would* need the tree -- a second channel, an authored transfer curve, per-channel opacity -- is an ImageLayer. A tint is not among them: it names the hue one ramp ends at, which is what `colormap` does, so it is a field here rather than a reason to author a graph."""
    typename: Literal['IntensityLayer'] = Field(alias='__typename', default='IntensityLayer', exclude=True)

class GetLayerQueryLayerBaseLabelLayer(LayerLabelLayer, GetLayerQueryLayerBase, BaseModel):
    """A layer that renders array (lens) data whose values are discrete object ids -- a segmentation or an instance map. It shares the image layer's source and the same coordinate-graph placement, and none of its render settings: contrast limits, gamma, colormaps and intensity projections are all meaningless over ids."""
    typename: Literal['LabelLayer'] = Field(alias='__typename', default='LabelLayer', exclude=True)

class GetLayerQueryLayerBaseMeshLayer(LayerMeshLayer, GetLayerQueryLayerBase, BaseModel):
    """A layer that renders a 3D mesh (surface reconstruction / isosurface) placed and styled in a scene."""
    typename: Literal['MeshLayer'] = Field(alias='__typename', default='MeshLayer', exclude=True)

class GetLayerQueryLayerBaseNetworkLayer(LayerNetworkLayer, GetLayerQueryLayerBase, BaseModel):
    """A layer that renders a node/edge network -- a traced arbor, a vessel tree, a connectome -- placed and styled in a scene. Its segments are drawn as camera-facing quads rather than GL lines, which is what makes a width in scene units meaningful."""
    typename: Literal['NetworkLayer'] = Field(alias='__typename', default='NetworkLayer', exclude=True)

class GetLayerQueryLayerBasePhasorLayer(LayerPhasorLayer, GetLayerQueryLayerBase, BaseModel):
    """One axis of a lens -- MICROTIME or SPECTRUM -- reduced per pixel to a phasor and coloured by it: over microtime the phase reads as a fluorescence lifetime, over a spectrum as a spectral centre of mass. Its recipe lives in `phasorRender` rather than in fields, as a label layer's lives in `labelRender`, because a phasor's transfer maps the *reduction's* output -- a (g, s) pair plus a photon count -- and carries a list of cursors. A phasor composited *with* an ordinary intensity channel is still expressible: that is an ImageLayer whose graph carries a `PhasorNode`."""
    typename: Literal['PhasorLayer'] = Field(alias='__typename', default='PhasorLayer', exclude=True)

class GetLayerQueryLayerBasePointLayer(LayerPointLayer, GetLayerQueryLayerBase, BaseModel):
    """A layer that renders a point cloud (e.g. SMLM localisations, centroids) from a table dataset."""
    typename: Literal['PointLayer'] = Field(alias='__typename', default='PointLayer', exclude=True)

class GetLayerQueryLayerBaseRgbLayer(LayerRgbLayer, GetLayerQueryLayerBase, BaseModel):
    """Three single-channel lenses, each a crop of `lens`, as the red, green and blue components of one picture -- a photograph, a brightfield slide -- sharing one pair of contrast limits. A renderer can upload this as a single RGB texture in one pass. Its own kind rather than a three-child blend because the two are **indistinguishable as graphs**, and a three-marker fluorescence acquisition coloured red/green/blue is by far the commoner reading of that shape -- so as a graph the authored fact was destroyed at write time. Never inferred, for the same reason. There is no per-channel colormap here and no per-channel visibility: the channel *is* the colour, and the three are components of one picture rather than three signals to hide and reorder separately. Wanting to do that means wanting three layers, or an ImageLayer."""
    typename: Literal['RgbLayer'] = Field(alias='__typename', default='RgbLayer', exclude=True)

class GetLayerQueryLayerBaseTrackLayer(LayerTrackLayer, GetLayerQueryLayerBase, BaseModel):
    """A layer that renders trajectories (e.g. particle/cell tracks) from a table dataset, grouped by its TRACK_ID column."""
    typename: Literal['TrackLayer'] = Field(alias='__typename', default='TrackLayer', exclude=True)

class GetLayerQueryLayerBaseVectorLayer(LayerVectorLayer, GetLayerQueryLayerBase, BaseModel):
    """A vector-valued lens -- an optical flow, a deformation field, an orientation map -- drawn as glyphs sampled from the grid. The sixth lens-backed kind, and the value domain is what earns it one, for LabelLayer's reason: the lens carries a DISPLACEMENT axis whose positions are the components of a per-point offset, so the axis is read as geometry, and none of the intensity vocabulary (a channel, a gamma, a projection) survives that. Which axis holds the components is derived (`vectorAxis`), never stored -- a per-layer copy could disagree with the axes themselves. What the layer carries is honestly view state: a glyph style, a sampling stride, a magnitude scale and a magnitude colormap window, and two layers over one field may disagree about all of it -- a coarse overview beside a dense inset."""
    typename: Literal['VectorLayer'] = Field(alias='__typename', default='VectorLayer', exclude=True)

class GetLayerQueryLayerBaseCatchAll(LayerCatch, GetLayerQueryLayerBase, BaseModel):
    """Catch all class for GetLayerQueryLayerBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetLayerQuery(BaseModel):
    """ Read a layer back. The server has had `layer` and `layers` all along; no document ever
 asked for them, so the only way to see a layer's current picker from Python was to fire
 `updateLabelLayer` with an empty payload and read the mutation's return value -- a write
 used as a read, which `sparse_live.py` did precisely because this file was missing."""
    layer: Annotated[GetLayerQueryLayerBaseAnnotationLayer | GetLayerQueryLayerBaseFixtureLayer | GetLayerQueryLayerBaseImageLayer | GetLayerQueryLayerBaseIntensityLayer | GetLayerQueryLayerBaseLabelLayer | GetLayerQueryLayerBaseMeshLayer | GetLayerQueryLayerBaseNetworkLayer | GetLayerQueryLayerBasePhasorLayer | GetLayerQueryLayerBasePointLayer | GetLayerQueryLayerBaseRgbLayer | GetLayerQueryLayerBaseTrackLayer | GetLayerQueryLayerBaseVectorLayer, Field(discriminator='typename')] | GetLayerQueryLayerBaseCatchAll
    'Get a single layer by ID'

    class Arguments(BaseModel):
        """Arguments for GetLayer """
        id: ID

    class Meta:
        """Meta class for GetLayer """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nquery GetLayer($id: ID!) {\n  layer(id: $id) {\n    ...Layer\n    __typename\n  }\n}'

class LayersQueryLayersBase(BaseModel):
    """A layer placed in a scene and alpha-blended over the layers below it. It carries view state only: a spatial fact is a coordinate system or a transformation edge, never a field here, and every spatial question a layer answers -- `pathToWorld`, `placement`, `placementValidity`, `placementInvariance` -- is derived from the graph on read and stored nowhere, so refining one edge updates every layer that looks through it. Which columns hold a point layer's coordinates is likewise the table dataset's declaration, not a per-layer copy. The concrete kind carries its own data source and render settings: IntensityLayer, RgbLayer, PhasorLayer and LabelLayer each state a recipe of fixed shape as fields, ImageLayer carries a composable render graph for the layers that genuinely composite, and AnnotationLayer, PointLayer, TrackLayer, MeshLayer and NetworkLayer draw through a lens over a collection or a table -- every layer, of every kind, draws through a lens of its source's kind."""
    model_config = ConfigDict(frozen=True)

class LayersQueryLayersBaseAnnotationLayer(LayerAnnotationLayer, LayersQueryLayersBase, BaseModel):
    """A layer that renders an annotation collection's drawn shapes (polygons, boxes, ellipses, lines, paths) in a scene. One layer per collection: per-shape styling lives on the annotations themselves."""
    typename: Literal['AnnotationLayer'] = Field(alias='__typename', default='AnnotationLayer', exclude=True)

class LayersQueryLayersBaseFixtureLayer(LayerFixtureLayer, LayersQueryLayersBase, BaseModel):
    """A layer that renders a fixture -- a coverslip, a dish, a holder -- placed in a scene. The model's own materials are drawn unless `materialColor` overrides them."""
    typename: Literal['FixtureLayer'] = Field(alias='__typename', default='FixtureLayer', exclude=True)

class LayersQueryLayersBaseImageLayer(LayerImageLayer, LayersQueryLayersBase, BaseModel):
    """The general image layer: array (lens) data rendered through a composable render graph. The kind for a layer that actually **composites** -- several channels blended together, a hand-authored transfer curve, a solid tint, per-channel opacity. When the recipe's shape is fixed instead, one of IntensityLayer, RgbLayer or PhasorLayer says so directly and carries its settings as fields, which is why those are not this type with a flag. Its rendering is described entirely by the render graph; its placement, entirely by the coordinate graph."""
    typename: Literal['ImageLayer'] = Field(alias='__typename', default='ImageLayer', exclude=True)

class LayersQueryLayersBaseIntensityLayer(LayerIntensityLayer, LayersQueryLayersBase, BaseModel):
    """A single-channel lens through one colormap -- or one solid tint -- with contrast limits and gamma, optionally projected over z. Which channel is drawn is the lens' selection, not a field here. The fluorescence workhorse, and the layer a renderer can take straight to a single-channel texture and a LUT without walking a tree. Its settings are fields rather than a render graph because there is nothing here to composite: the graph form of this was a blend node with a single child, and additively blending one thing is that thing. Anything that *would* need the tree -- a second channel, an authored transfer curve, per-channel opacity -- is an ImageLayer. A tint is not among them: it names the hue one ramp ends at, which is what `colormap` does, so it is a field here rather than a reason to author a graph."""
    typename: Literal['IntensityLayer'] = Field(alias='__typename', default='IntensityLayer', exclude=True)

class LayersQueryLayersBaseLabelLayer(LayerLabelLayer, LayersQueryLayersBase, BaseModel):
    """A layer that renders array (lens) data whose values are discrete object ids -- a segmentation or an instance map. It shares the image layer's source and the same coordinate-graph placement, and none of its render settings: contrast limits, gamma, colormaps and intensity projections are all meaningless over ids."""
    typename: Literal['LabelLayer'] = Field(alias='__typename', default='LabelLayer', exclude=True)

class LayersQueryLayersBaseMeshLayer(LayerMeshLayer, LayersQueryLayersBase, BaseModel):
    """A layer that renders a 3D mesh (surface reconstruction / isosurface) placed and styled in a scene."""
    typename: Literal['MeshLayer'] = Field(alias='__typename', default='MeshLayer', exclude=True)

class LayersQueryLayersBaseNetworkLayer(LayerNetworkLayer, LayersQueryLayersBase, BaseModel):
    """A layer that renders a node/edge network -- a traced arbor, a vessel tree, a connectome -- placed and styled in a scene. Its segments are drawn as camera-facing quads rather than GL lines, which is what makes a width in scene units meaningful."""
    typename: Literal['NetworkLayer'] = Field(alias='__typename', default='NetworkLayer', exclude=True)

class LayersQueryLayersBasePhasorLayer(LayerPhasorLayer, LayersQueryLayersBase, BaseModel):
    """One axis of a lens -- MICROTIME or SPECTRUM -- reduced per pixel to a phasor and coloured by it: over microtime the phase reads as a fluorescence lifetime, over a spectrum as a spectral centre of mass. Its recipe lives in `phasorRender` rather than in fields, as a label layer's lives in `labelRender`, because a phasor's transfer maps the *reduction's* output -- a (g, s) pair plus a photon count -- and carries a list of cursors. A phasor composited *with* an ordinary intensity channel is still expressible: that is an ImageLayer whose graph carries a `PhasorNode`."""
    typename: Literal['PhasorLayer'] = Field(alias='__typename', default='PhasorLayer', exclude=True)

class LayersQueryLayersBasePointLayer(LayerPointLayer, LayersQueryLayersBase, BaseModel):
    """A layer that renders a point cloud (e.g. SMLM localisations, centroids) from a table dataset."""
    typename: Literal['PointLayer'] = Field(alias='__typename', default='PointLayer', exclude=True)

class LayersQueryLayersBaseRgbLayer(LayerRgbLayer, LayersQueryLayersBase, BaseModel):
    """Three single-channel lenses, each a crop of `lens`, as the red, green and blue components of one picture -- a photograph, a brightfield slide -- sharing one pair of contrast limits. A renderer can upload this as a single RGB texture in one pass. Its own kind rather than a three-child blend because the two are **indistinguishable as graphs**, and a three-marker fluorescence acquisition coloured red/green/blue is by far the commoner reading of that shape -- so as a graph the authored fact was destroyed at write time. Never inferred, for the same reason. There is no per-channel colormap here and no per-channel visibility: the channel *is* the colour, and the three are components of one picture rather than three signals to hide and reorder separately. Wanting to do that means wanting three layers, or an ImageLayer."""
    typename: Literal['RgbLayer'] = Field(alias='__typename', default='RgbLayer', exclude=True)

class LayersQueryLayersBaseTrackLayer(LayerTrackLayer, LayersQueryLayersBase, BaseModel):
    """A layer that renders trajectories (e.g. particle/cell tracks) from a table dataset, grouped by its TRACK_ID column."""
    typename: Literal['TrackLayer'] = Field(alias='__typename', default='TrackLayer', exclude=True)

class LayersQueryLayersBaseVectorLayer(LayerVectorLayer, LayersQueryLayersBase, BaseModel):
    """A vector-valued lens -- an optical flow, a deformation field, an orientation map -- drawn as glyphs sampled from the grid. The sixth lens-backed kind, and the value domain is what earns it one, for LabelLayer's reason: the lens carries a DISPLACEMENT axis whose positions are the components of a per-point offset, so the axis is read as geometry, and none of the intensity vocabulary (a channel, a gamma, a projection) survives that. Which axis holds the components is derived (`vectorAxis`), never stored -- a per-layer copy could disagree with the axes themselves. What the layer carries is honestly view state: a glyph style, a sampling stride, a magnitude scale and a magnitude colormap window, and two layers over one field may disagree about all of it -- a coarse overview beside a dense inset."""
    typename: Literal['VectorLayer'] = Field(alias='__typename', default='VectorLayer', exclude=True)

class LayersQueryLayersBaseCatchAll(LayerCatch, LayersQueryLayersBase, BaseModel):
    """Catch all class for LayersQueryLayersBase"""
    typename: str = Field(alias='__typename', exclude=True)

class LayersQuery(BaseModel):
    """ No `ordering` variable, matching every other list query here: turms cannot parse a list
 literal as a variable default, and the server's `ordering` already defaults to `[]`."""
    layers: tuple[Annotated[LayersQueryLayersBaseAnnotationLayer | LayersQueryLayersBaseFixtureLayer | LayersQueryLayersBaseImageLayer | LayersQueryLayersBaseIntensityLayer | LayersQueryLayersBaseLabelLayer | LayersQueryLayersBaseMeshLayer | LayersQueryLayersBaseNetworkLayer | LayersQueryLayersBasePhasorLayer | LayersQueryLayersBasePointLayer | LayersQueryLayersBaseRgbLayer | LayersQueryLayersBaseTrackLayer | LayersQueryLayersBaseVectorLayer, Field(discriminator='typename')] | LayersQueryLayersBaseCatchAll, ...]
    'List layers placed in scenes (a heterogeneous list of layer kinds)'

    class Arguments(BaseModel):
        """Arguments for Layers """
        filters: LayerFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for Layers """
        document = 'fragment Layer on Layer {\n  id\n  kind\n  name\n  scene {\n    id\n    name\n    __typename\n  }\n  ... on ImageLayer {\n    lens {\n      id\n    }\n  }\n  ... on IntensityLayer {\n    lens {\n      id\n    }\n    intensityColormap: colormap\n    color\n    climMin\n    climMax\n    gamma\n    projectionMode\n  }\n  ... on RgbLayer {\n    lens {\n      id\n    }\n    redLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    greenLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    blueLens {\n      id\n      slices {\n        axis\n        start\n        stop\n        step\n      }\n    }\n    climMin\n    climMax\n  }\n  ... on PhasorLayer {\n    lens {\n      id\n    }\n    phasorRender {\n      phasorAxis\n      harmonic\n      transfer {\n        mode\n        min\n        max\n        colormap\n        weightByIntensity\n        intensity {\n          climMin\n          climMax\n          colormap\n          color\n          gamma\n          opacity\n          invert\n        }\n        cursors {\n          kind\n          g\n          s\n          radius\n          points\n          color\n          label\n          visible\n        }\n      }\n    }\n  }\n  ... on LabelLayer {\n    lens {\n      id\n    }\n    labelRender {\n      seed\n      background\n      opacity\n      contour\n      contourWidth\n      selected\n      selectionColor\n      showUnselected\n      colorBys {\n        kind\n        table\n        column\n        lens\n        joinPath {\n          table\n          column\n        }\n        colormap\n        min\n        max\n        label\n      }\n      activeColorBy\n      filterBys {\n        table\n        column\n        joinPath {\n          table\n          column\n        }\n        min\n        max\n        values\n        exclude\n        label\n      }\n      activeFilterBys\n    }\n    placement\n    placementValidity\n  }\n  ... on MeshLayer {\n    meshLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    collection {\n      id\n      name\n      label\n    }\n    materialColor\n    wireframe\n    shading\n    maxLevel\n    colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeColorBy\n    filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    activeFilterBys\n    placement\n    placementValidity\n  }\n  ... on TrackLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    colorByColumn\n    lineWidth\n    colormap\n    trackIdColumn\n  }\n  ... on NetworkLayer {\n    networkLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    networkCollection: collection {\n      id\n    }\n    materialColor\n    networkLineWidth: lineWidth\n    nodeSizeColumn\n    edgeWidthColumn\n    directed\n    showNodes\n    networkMaxLevel: maxLevel\n    networkColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    networkActiveColorBy: activeColorBy\n    networkFilterBys: filterBys {\n      kind\n      table\n      column\n      lens\n      attribute\n      target\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n    networkActiveFilterBys: activeFilterBys\n    placement\n    placementValidity\n    placementInvariance\n    placementRelation\n  }\n  ... on AnnotationLayer {\n    activeColorBy\n    annotationColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n  }\n  ... on PointLayer {\n    tableLens: lens {\n      id\n      name\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    tableDataset {\n      id\n      name\n    }\n    pointSize\n    colormap\n    activeColorBy\n    pointColorBys: colorBys {\n      kind\n      table\n      column\n      lens\n      joinPath {\n        table\n        column\n      }\n      colormap\n      min\n      max\n      label\n    }\n    activeFilterBys\n    pointFilterBys: filterBys {\n      table\n      column\n      joinPath {\n        table\n        column\n      }\n      min\n      max\n      values\n      exclude\n      label\n    }\n  }\n  ... on VectorLayer {\n    lens {\n      id\n    }\n  }\n  ... on FixtureLayer {\n    fixtureLens: lens {\n      id\n      windows {\n        axis\n        min\n        max\n      }\n    }\n    fixture {\n      id\n      label\n    }\n    materialColor\n    wireframe\n  }\n  __typename\n}\n\nquery Layers($filters: LayerFilter, $pagination: OffsetPaginationInput) {\n  layers(filters: $filters, pagination: $pagination) {\n    ...Layer\n    __typename\n  }\n}'

class GetLensQueryLensBase(BaseModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    model_config = ConfigDict(frozen=True)

class GetLensQueryLensBaseAnnotationLens(AnnotationLens, GetLensQueryLensBase, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class GetLensQueryLensBaseArrayLens(ArrayLens, GetLensQueryLensBase, Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class GetLensQueryLensBaseFixtureLens(GetLensQueryLensBase, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class GetLensQueryLensBaseMeshLens(MeshLens, GetLensQueryLensBase, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class GetLensQueryLensBaseNetworkLens(NetworkLens, GetLensQueryLensBase, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class GetLensQueryLensBaseSparseLens(SparseLens, GetLensQueryLensBase, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class GetLensQueryLensBaseTableLens(TableLens, GetLensQueryLensBase, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class GetLensQueryLensBaseCatchAll(GetLensQueryLensBase, BaseModel):
    """Catch all class for GetLensQueryLensBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetLensQuery(BaseModel):
    """ `lens(id)` answers with whichever kind the id is. The array arm is the full fragment;
 the windowed kinds are theirs."""
    lens: Annotated[GetLensQueryLensBaseAnnotationLens | GetLensQueryLensBaseArrayLens | GetLensQueryLensBaseFixtureLens | GetLensQueryLensBaseMeshLens | GetLensQueryLensBaseNetworkLens | GetLensQueryLensBaseSparseLens | GetLensQueryLensBaseTableLens, Field(discriminator='typename')] | GetLensQueryLensBaseCatchAll
    'Get a single lens of any kind by ID'

    class Arguments(BaseModel):
        """Arguments for GetLens """
        id: ID

    class Meta:
        """Meta class for GetLens """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Slice on Slice {\n  axis\n  start\n  stop\n  step\n  __typename\n}\n\nfragment Window on Window {\n  axis\n  min\n  max\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment AnnotationLens on AnnotationLens {\n  descriptors\n  id\n  name\n  kind\n  annotationCollection {\n    id\n    name\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}\n\nfragment ArrayLens on ArrayLens {\n  descriptors\n  id\n  name\n  label\n  kind\n  dataset {\n    id\n    axisNames\n    dataArrays {\n      id\n      level\n      store {\n        ...ZarrStore\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  shape\n  axisNames\n  voxelSize {\n    axis\n    size\n    unit\n    type\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  slices {\n    ...Slice\n    __typename\n  }\n  __typename\n}\n\nfragment MeshLens on MeshLens {\n  descriptors\n  id\n  name\n  kind\n  meshCollection {\n    id\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}\n\nfragment NetworkLens on NetworkLens {\n  descriptors\n  id\n  name\n  kind\n  networkCollection {\n    id\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}\n\nfragment SparseLens on SparseLens {\n  descriptors\n  id\n  name\n  kind\n  sparseDataset {\n    id\n    name\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  spec\n  __typename\n}\n\nfragment TableLens on TableLens {\n  descriptors\n  id\n  name\n  kind\n  tableDataset {\n    id\n    name\n    __typename\n  }\n  windows {\n    ...Window\n    __typename\n  }\n  __typename\n}\n\nquery GetLens($id: ID!) {\n  lens(id: $id) {\n    ... on ArrayLens {\n      ...ArrayLens\n    }\n    ... on TableLens {\n      ...TableLens\n    }\n    ... on SparseLens {\n      ...SparseLens\n    }\n    ... on MeshLens {\n      ...MeshLens\n    }\n    ... on NetworkLens {\n      ...NetworkLens\n    }\n    ... on AnnotationLens {\n      ...AnnotationLens\n    }\n    __typename\n  }\n}'

class GetFullLensQueryArrayDataset(DatasetTrait, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    full_lens: ArrayLens | None = Field(default=None, alias='fullLens')
    'The lens that selects this whole dataset: what a viewer opens for it, and the handle to pass wherever a `Lens` is asked for and the whole array is meant. Every dataset is created with one, and there is one; null only for a dataset with no pixel grid to select from -- reading never mints one'
    model_config = ConfigDict(frozen=True)

class GetFullLensQuery(BaseModel):
    """ The lens that selects a whole dataset, read rather than made: every dataset is created
 with one. Null only for a dataset with no pixel grid to select over."""
    array_dataset: GetFullLensQueryArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(BaseModel):
        """Arguments for GetFullLens """
        dataset: ID

    class Meta:
        """Meta class for GetFullLens """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Slice on Slice {\n  axis\n  start\n  stop\n  step\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayLens on ArrayLens {\n  descriptors\n  id\n  name\n  label\n  kind\n  dataset {\n    id\n    axisNames\n    dataArrays {\n      id\n      level\n      store {\n        ...ZarrStore\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  shape\n  axisNames\n  voxelSize {\n    axis\n    size\n    unit\n    type\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  slices {\n    ...Slice\n    __typename\n  }\n  __typename\n}\n\nquery GetFullLens($dataset: ID!) {\n  arrayDataset(id: $dataset) {\n    id\n    fullLens {\n      ...ArrayLens\n      __typename\n    }\n    __typename\n  }\n}'

class GetDatasetLensesQueryArrayDataset(DatasetTrait, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    lenses: tuple[ArrayLens, ...]
    'The array lenses over this dataset, oldest first. `sliced: true` keeps the ones that cut something out -- the crops and sub-volumes people work on; `sliced: false` the one that selects everything, which is `fullLens`. A list for people wants `sliced: true` and `fullLens` beside it'
    model_config = ConfigDict(frozen=True)

class GetDatasetLensesQuery(BaseModel):
    """ The array lenses over one dataset, oldest first. `sliced: true` keeps the crops and
 sub-volumes, `false` the whole lens."""
    array_dataset: GetDatasetLensesQueryArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(BaseModel):
        """Arguments for GetDatasetLenses """
        dataset: ID
        sliced: bool | None = Field(default=None)

    class Meta:
        """Meta class for GetDatasetLenses """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Slice on Slice {\n  axis\n  start\n  stop\n  step\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayLens on ArrayLens {\n  descriptors\n  id\n  name\n  label\n  kind\n  dataset {\n    id\n    axisNames\n    dataArrays {\n      id\n      level\n      store {\n        ...ZarrStore\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  shape\n  axisNames\n  voxelSize {\n    axis\n    size\n    unit\n    type\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  slices {\n    ...Slice\n    __typename\n  }\n  __typename\n}\n\nquery GetDatasetLenses($dataset: ID!, $sliced: Boolean) {\n  arrayDataset(id: $dataset) {\n    id\n    lenses(sliced: $sliced) {\n      ...ArrayLens\n      __typename\n    }\n    __typename\n  }\n}'

class GetLensesQueryLensesBase(BaseModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    model_config = ConfigDict(frozen=True)

class GetLensesQueryLensesBaseAnnotationLens(GetLensesQueryLensesBase, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class GetLensesQueryLensesBaseArrayLens(GetLensesQueryLensesBase, Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class GetLensesQueryLensesBaseFixtureLens(GetLensesQueryLensesBase, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class GetLensesQueryLensesBaseMeshLens(GetLensesQueryLensesBase, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class GetLensesQueryLensesBaseNetworkLens(GetLensesQueryLensesBase, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class GetLensesQueryLensesBaseSparseLens(GetLensesQueryLensesBase, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class GetLensesQueryLensesBaseTableLens(GetLensesQueryLensesBase, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class GetLensesQueryLensesBaseCatchAll(GetLensesQueryLensesBase, BaseModel):
    """Catch all class for GetLensesQueryLensesBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetLensesQuery(BaseModel):
    """ Lenses of every kind. Most have no name and are known by their container's, which
 is what `filters.search` matches too; `filters.sliced: true` keeps the ones that cut
 something out, which is what a list meant for people wants."""
    lenses: tuple[Annotated[GetLensesQueryLensesBaseAnnotationLens | GetLensesQueryLensesBaseArrayLens | GetLensesQueryLensesBaseFixtureLens | GetLensesQueryLensesBaseMeshLens | GetLensesQueryLensesBaseNetworkLens | GetLensesQueryLensesBaseSparseLens | GetLensesQueryLensesBaseTableLens, Field(discriminator='typename')] | GetLensesQueryLensesBaseCatchAll, ...]
    'List lenses: selections over array datasets (by slices) and over tables, sparse datasets, meshes, networks and annotation collections (by windows), a heterogeneous list of lens kinds'

    class Arguments(BaseModel):
        """Arguments for GetLenses """
        filters: LensFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for GetLenses """
        document = 'query GetLenses($filters: LensFilter, $pagination: OffsetPaginationInput) {\n  lenses(filters: $filters, pagination: $pagination) {\n    id\n    name\n    kind\n    __typename\n  }\n}'

class SearchArrayLensesQueryOptionsBase(BaseModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    value: ID
    label: str
    "What a layer drawing this lens is called, never empty: its `name` when something names it, else its container's name. The short half of `label`: what a picker's row says under a heading that already names the container (`origin`)"
    description: str
    "What this lens selects that its name does not already say, or empty: `y[0:32]` for a crop of the channel named 'GFP', nothing for that channel itself. An axis held to one position at an anchor whose label is in `name` is left out; an unnamed lens keeps its whole selection (`c[1:2], y[0:32]`), a whole lens has none"
    group: str
    "The name of the container this lens selects over, never empty: what `title` falls back to, and what a picker groups a container's lenses under"
    model_config = ConfigDict(frozen=True)

class SearchArrayLensesQueryOptionsBaseAnnotationLens(SearchArrayLensesQueryOptionsBase, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class SearchArrayLensesQueryOptionsBaseArrayLens(SearchArrayLensesQueryOptionsBase, Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    colors: tuple[RGBAColor | None, ...]
    "The default colour of each channel the lens keeps, RGBA, in channel order: a tint, or where a single-hue colormap ends; null for a channel without one (a gradient map, or no default display). The default display is the authority (its dataset's, else what it was derived from). With `scene`, a channel that scene draws takes the colour its layer gives it instead -- a view of the lens, never stored"

class SearchArrayLensesQueryOptionsBaseFixtureLens(SearchArrayLensesQueryOptionsBase, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class SearchArrayLensesQueryOptionsBaseMeshLens(SearchArrayLensesQueryOptionsBase, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class SearchArrayLensesQueryOptionsBaseNetworkLens(SearchArrayLensesQueryOptionsBase, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class SearchArrayLensesQueryOptionsBaseSparseLens(SearchArrayLensesQueryOptionsBase, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class SearchArrayLensesQueryOptionsBaseTableLens(SearchArrayLensesQueryOptionsBase, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class SearchArrayLensesQueryOptionsBaseCatchAll(SearchArrayLensesQueryOptionsBase, BaseModel):
    """Catch all class for SearchArrayLensesQueryOptionsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class SearchArrayLensesQuery(BaseModel):
    """ What a port's picker asks, one query per lens kind because a port is typed on one kind.
 `$requires` is the port's own constraints, handed on unchanged by the frontend: the
 server keeps only the lenses satisfying them, so a `Volume` port is offered volumes. `$fits` is
 what the agents that could take the form can handle, handed on the same way.
 A row is the lens' `title` (what a layer over it is called, never empty), under its `origin` (its
 container, which a picker says once as a heading: `group`), beside its `detail` (what it selects
 that the name does not say), and `colors`: each kept channel's default colour, for a dot beside it."""
    options: tuple[Annotated[SearchArrayLensesQueryOptionsBaseAnnotationLens | SearchArrayLensesQueryOptionsBaseArrayLens | SearchArrayLensesQueryOptionsBaseFixtureLens | SearchArrayLensesQueryOptionsBaseMeshLens | SearchArrayLensesQueryOptionsBaseNetworkLens | SearchArrayLensesQueryOptionsBaseSparseLens | SearchArrayLensesQueryOptionsBaseTableLens, Field(discriminator='typename')] | SearchArrayLensesQueryOptionsBaseCatchAll, ...]
    'List lenses: selections over array datasets (by slices) and over tables, sparse datasets, meshes, networks and annotation collections (by windows), a heterogeneous list of lens kinds'

    class Arguments(BaseModel):
        """Arguments for SearchArrayLenses """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)
        fits: list[FitsConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchArrayLenses """
        document = 'query SearchArrayLenses($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!], $fits: [FitsConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: lenses(\n    filters: { kind: ARRAY, search: $search, ids: $values, requires: $requires, fits: $fits }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: title\n    description: detail\n    group: origin\n    ... on ArrayLens {\n      colors: displayColors\n    }\n    __typename\n  }\n}'

class SearchTableLensesQueryOptionsBase(BaseModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    value: ID
    label: str
    "What a layer drawing this lens is called, never empty: its `name` when something names it, else its container's name. The short half of `label`: what a picker's row says under a heading that already names the container (`origin`)"
    description: str
    "What this lens selects that its name does not already say, or empty: `y[0:32]` for a crop of the channel named 'GFP', nothing for that channel itself. An axis held to one position at an anchor whose label is in `name` is left out; an unnamed lens keeps its whole selection (`c[1:2], y[0:32]`), a whole lens has none"
    group: str
    "The name of the container this lens selects over, never empty: what `title` falls back to, and what a picker groups a container's lenses under"
    model_config = ConfigDict(frozen=True)

class SearchTableLensesQueryOptionsBaseAnnotationLens(SearchTableLensesQueryOptionsBase, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class SearchTableLensesQueryOptionsBaseArrayLens(SearchTableLensesQueryOptionsBase, Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class SearchTableLensesQueryOptionsBaseFixtureLens(SearchTableLensesQueryOptionsBase, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class SearchTableLensesQueryOptionsBaseMeshLens(SearchTableLensesQueryOptionsBase, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class SearchTableLensesQueryOptionsBaseNetworkLens(SearchTableLensesQueryOptionsBase, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class SearchTableLensesQueryOptionsBaseSparseLens(SearchTableLensesQueryOptionsBase, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class SearchTableLensesQueryOptionsBaseTableLens(SearchTableLensesQueryOptionsBase, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class SearchTableLensesQueryOptionsBaseCatchAll(SearchTableLensesQueryOptionsBase, BaseModel):
    """Catch all class for SearchTableLensesQueryOptionsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class SearchTableLensesQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[Annotated[SearchTableLensesQueryOptionsBaseAnnotationLens | SearchTableLensesQueryOptionsBaseArrayLens | SearchTableLensesQueryOptionsBaseFixtureLens | SearchTableLensesQueryOptionsBaseMeshLens | SearchTableLensesQueryOptionsBaseNetworkLens | SearchTableLensesQueryOptionsBaseSparseLens | SearchTableLensesQueryOptionsBaseTableLens, Field(discriminator='typename')] | SearchTableLensesQueryOptionsBaseCatchAll, ...]
    'List lenses: selections over array datasets (by slices) and over tables, sparse datasets, meshes, networks and annotation collections (by windows), a heterogeneous list of lens kinds'

    class Arguments(BaseModel):
        """Arguments for SearchTableLenses """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchTableLenses """
        document = 'query SearchTableLenses($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: lenses(\n    filters: { kind: TABLE, search: $search, ids: $values, requires: $requires }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: title\n    description: detail\n    group: origin\n    __typename\n  }\n}'

class SearchSparseLensesQueryOptionsBase(BaseModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    value: ID
    label: str
    "What a layer drawing this lens is called, never empty: its `name` when something names it, else its container's name. The short half of `label`: what a picker's row says under a heading that already names the container (`origin`)"
    description: str
    "What this lens selects that its name does not already say, or empty: `y[0:32]` for a crop of the channel named 'GFP', nothing for that channel itself. An axis held to one position at an anchor whose label is in `name` is left out; an unnamed lens keeps its whole selection (`c[1:2], y[0:32]`), a whole lens has none"
    group: str
    "The name of the container this lens selects over, never empty: what `title` falls back to, and what a picker groups a container's lenses under"
    model_config = ConfigDict(frozen=True)

class SearchSparseLensesQueryOptionsBaseAnnotationLens(SearchSparseLensesQueryOptionsBase, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class SearchSparseLensesQueryOptionsBaseArrayLens(SearchSparseLensesQueryOptionsBase, Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class SearchSparseLensesQueryOptionsBaseFixtureLens(SearchSparseLensesQueryOptionsBase, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class SearchSparseLensesQueryOptionsBaseMeshLens(SearchSparseLensesQueryOptionsBase, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class SearchSparseLensesQueryOptionsBaseNetworkLens(SearchSparseLensesQueryOptionsBase, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class SearchSparseLensesQueryOptionsBaseSparseLens(SearchSparseLensesQueryOptionsBase, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class SearchSparseLensesQueryOptionsBaseTableLens(SearchSparseLensesQueryOptionsBase, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class SearchSparseLensesQueryOptionsBaseCatchAll(SearchSparseLensesQueryOptionsBase, BaseModel):
    """Catch all class for SearchSparseLensesQueryOptionsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class SearchSparseLensesQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[Annotated[SearchSparseLensesQueryOptionsBaseAnnotationLens | SearchSparseLensesQueryOptionsBaseArrayLens | SearchSparseLensesQueryOptionsBaseFixtureLens | SearchSparseLensesQueryOptionsBaseMeshLens | SearchSparseLensesQueryOptionsBaseNetworkLens | SearchSparseLensesQueryOptionsBaseSparseLens | SearchSparseLensesQueryOptionsBaseTableLens, Field(discriminator='typename')] | SearchSparseLensesQueryOptionsBaseCatchAll, ...]
    'List lenses: selections over array datasets (by slices) and over tables, sparse datasets, meshes, networks and annotation collections (by windows), a heterogeneous list of lens kinds'

    class Arguments(BaseModel):
        """Arguments for SearchSparseLenses """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchSparseLenses """
        document = 'query SearchSparseLenses($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: lenses(\n    filters: { kind: SPARSE, search: $search, ids: $values, requires: $requires }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: title\n    description: detail\n    group: origin\n    __typename\n  }\n}'

class SearchMeshLensesQueryOptionsBase(BaseModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    value: ID
    label: str
    "What a layer drawing this lens is called, never empty: its `name` when something names it, else its container's name. The short half of `label`: what a picker's row says under a heading that already names the container (`origin`)"
    description: str
    "What this lens selects that its name does not already say, or empty: `y[0:32]` for a crop of the channel named 'GFP', nothing for that channel itself. An axis held to one position at an anchor whose label is in `name` is left out; an unnamed lens keeps its whole selection (`c[1:2], y[0:32]`), a whole lens has none"
    group: str
    "The name of the container this lens selects over, never empty: what `title` falls back to, and what a picker groups a container's lenses under"
    model_config = ConfigDict(frozen=True)

class SearchMeshLensesQueryOptionsBaseAnnotationLens(SearchMeshLensesQueryOptionsBase, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class SearchMeshLensesQueryOptionsBaseArrayLens(SearchMeshLensesQueryOptionsBase, Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class SearchMeshLensesQueryOptionsBaseFixtureLens(SearchMeshLensesQueryOptionsBase, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class SearchMeshLensesQueryOptionsBaseMeshLens(SearchMeshLensesQueryOptionsBase, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class SearchMeshLensesQueryOptionsBaseNetworkLens(SearchMeshLensesQueryOptionsBase, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class SearchMeshLensesQueryOptionsBaseSparseLens(SearchMeshLensesQueryOptionsBase, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class SearchMeshLensesQueryOptionsBaseTableLens(SearchMeshLensesQueryOptionsBase, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class SearchMeshLensesQueryOptionsBaseCatchAll(SearchMeshLensesQueryOptionsBase, BaseModel):
    """Catch all class for SearchMeshLensesQueryOptionsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class SearchMeshLensesQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[Annotated[SearchMeshLensesQueryOptionsBaseAnnotationLens | SearchMeshLensesQueryOptionsBaseArrayLens | SearchMeshLensesQueryOptionsBaseFixtureLens | SearchMeshLensesQueryOptionsBaseMeshLens | SearchMeshLensesQueryOptionsBaseNetworkLens | SearchMeshLensesQueryOptionsBaseSparseLens | SearchMeshLensesQueryOptionsBaseTableLens, Field(discriminator='typename')] | SearchMeshLensesQueryOptionsBaseCatchAll, ...]
    'List lenses: selections over array datasets (by slices) and over tables, sparse datasets, meshes, networks and annotation collections (by windows), a heterogeneous list of lens kinds'

    class Arguments(BaseModel):
        """Arguments for SearchMeshLenses """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchMeshLenses """
        document = 'query SearchMeshLenses($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: lenses(\n    filters: { kind: MESH, search: $search, ids: $values, requires: $requires }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: title\n    description: detail\n    group: origin\n    __typename\n  }\n}'

class SearchNetworkLensesQueryOptionsBase(BaseModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    value: ID
    label: str
    "What a layer drawing this lens is called, never empty: its `name` when something names it, else its container's name. The short half of `label`: what a picker's row says under a heading that already names the container (`origin`)"
    description: str
    "What this lens selects that its name does not already say, or empty: `y[0:32]` for a crop of the channel named 'GFP', nothing for that channel itself. An axis held to one position at an anchor whose label is in `name` is left out; an unnamed lens keeps its whole selection (`c[1:2], y[0:32]`), a whole lens has none"
    group: str
    "The name of the container this lens selects over, never empty: what `title` falls back to, and what a picker groups a container's lenses under"
    model_config = ConfigDict(frozen=True)

class SearchNetworkLensesQueryOptionsBaseAnnotationLens(SearchNetworkLensesQueryOptionsBase, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class SearchNetworkLensesQueryOptionsBaseArrayLens(SearchNetworkLensesQueryOptionsBase, Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class SearchNetworkLensesQueryOptionsBaseFixtureLens(SearchNetworkLensesQueryOptionsBase, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class SearchNetworkLensesQueryOptionsBaseMeshLens(SearchNetworkLensesQueryOptionsBase, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class SearchNetworkLensesQueryOptionsBaseNetworkLens(SearchNetworkLensesQueryOptionsBase, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class SearchNetworkLensesQueryOptionsBaseSparseLens(SearchNetworkLensesQueryOptionsBase, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class SearchNetworkLensesQueryOptionsBaseTableLens(SearchNetworkLensesQueryOptionsBase, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class SearchNetworkLensesQueryOptionsBaseCatchAll(SearchNetworkLensesQueryOptionsBase, BaseModel):
    """Catch all class for SearchNetworkLensesQueryOptionsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class SearchNetworkLensesQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[Annotated[SearchNetworkLensesQueryOptionsBaseAnnotationLens | SearchNetworkLensesQueryOptionsBaseArrayLens | SearchNetworkLensesQueryOptionsBaseFixtureLens | SearchNetworkLensesQueryOptionsBaseMeshLens | SearchNetworkLensesQueryOptionsBaseNetworkLens | SearchNetworkLensesQueryOptionsBaseSparseLens | SearchNetworkLensesQueryOptionsBaseTableLens, Field(discriminator='typename')] | SearchNetworkLensesQueryOptionsBaseCatchAll, ...]
    'List lenses: selections over array datasets (by slices) and over tables, sparse datasets, meshes, networks and annotation collections (by windows), a heterogeneous list of lens kinds'

    class Arguments(BaseModel):
        """Arguments for SearchNetworkLenses """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchNetworkLenses """
        document = 'query SearchNetworkLenses($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: lenses(\n    filters: { kind: NETWORK, search: $search, ids: $values, requires: $requires }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: title\n    description: detail\n    group: origin\n    __typename\n  }\n}'

class SearchAnnotationLensesQueryOptionsBase(BaseModel):
    """A selection over a container that lives in a coordinate system: one row per (container, selection), so the same selection asked for twice is the same id. An ArrayLens selects over an array dataset by index slices and, when sliced, owns the crop's space and the edge back into the dataset's grid; every other kind selects over its container by value windows in the container's own axes and lives in the container's space. Every container has its whole lens from creation."""
    value: ID
    label: str
    "What a layer drawing this lens is called, never empty: its `name` when something names it, else its container's name. The short half of `label`: what a picker's row says under a heading that already names the container (`origin`)"
    description: str
    "What this lens selects that its name does not already say, or empty: `y[0:32]` for a crop of the channel named 'GFP', nothing for that channel itself. An axis held to one position at an anchor whose label is in `name` is left out; an unnamed lens keeps its whole selection (`c[1:2], y[0:32]`), a whole lens has none"
    group: str
    "The name of the container this lens selects over, never empty: what `title` falls back to, and what a picker groups a container's lenses under"
    model_config = ConfigDict(frozen=True)

class SearchAnnotationLensesQueryOptionsBaseAnnotationLens(SearchAnnotationLensesQueryOptionsBase, BaseModel):
    """A selection over an annotation collection by windows in its drawing space"""
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class SearchAnnotationLensesQueryOptionsBaseArrayLens(SearchAnnotationLensesQueryOptionsBase, Lensable, BaseModel):
    """A selection over an array dataset by index slices: what an action that works on pixels is handed. Its shape and axes are derived from the dataset and the slices"""
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class SearchAnnotationLensesQueryOptionsBaseFixtureLens(SearchAnnotationLensesQueryOptionsBase, BaseModel):
    """A selection over a fixture by windows in its own space: a clip box, or the whole model"""
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class SearchAnnotationLensesQueryOptionsBaseMeshLens(SearchAnnotationLensesQueryOptionsBase, BaseModel):
    """A selection over a mesh collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class SearchAnnotationLensesQueryOptionsBaseNetworkLens(SearchAnnotationLensesQueryOptionsBase, BaseModel):
    """A selection over a network collection by windows in its own space"""
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class SearchAnnotationLensesQueryOptionsBaseSparseLens(SearchAnnotationLensesQueryOptionsBase, BaseModel):
    """A selection over a sparse dataset by windows on its axes: the positions kept, never re-indexed. Lives in the dataset's own space"""
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class SearchAnnotationLensesQueryOptionsBaseTableLens(SearchAnnotationLensesQueryOptionsBase, BaseModel):
    """A selection over a table dataset by value windows on its columns: the rows kept. A window on a coordinate column bounds a region of space; one on a numeric measurement column is a gate (`area >= 50`), which bounds nothing in space. Lives in the table's own space"""
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class SearchAnnotationLensesQueryOptionsBaseCatchAll(SearchAnnotationLensesQueryOptionsBase, BaseModel):
    """Catch all class for SearchAnnotationLensesQueryOptionsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class SearchAnnotationLensesQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[Annotated[SearchAnnotationLensesQueryOptionsBaseAnnotationLens | SearchAnnotationLensesQueryOptionsBaseArrayLens | SearchAnnotationLensesQueryOptionsBaseFixtureLens | SearchAnnotationLensesQueryOptionsBaseMeshLens | SearchAnnotationLensesQueryOptionsBaseNetworkLens | SearchAnnotationLensesQueryOptionsBaseSparseLens | SearchAnnotationLensesQueryOptionsBaseTableLens, Field(discriminator='typename')] | SearchAnnotationLensesQueryOptionsBaseCatchAll, ...]
    'List lenses: selections over array datasets (by slices) and over tables, sparse datasets, meshes, networks and annotation collections (by windows), a heterogeneous list of lens kinds'

    class Arguments(BaseModel):
        """Arguments for SearchAnnotationLenses """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchAnnotationLenses """
        document = 'query SearchAnnotationLenses($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: lenses(\n    filters: { kind: ANNOTATION, search: $search, ids: $values, requires: $requires }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: title\n    description: detail\n    group: origin\n    __typename\n  }\n}'

class GetLineageQuery(BaseModel):
    """ What a container or file was made from, `up` hops, and what was made from it, `down` hops."""
    lineage: Lineage
    "The directed lineage around one container or file: `up` hops of what it was made from and `down` hops of what was made from it, with the tasks that made each step and the files it was ingested from or exported to. One recursive walk per direction, so the cost follows the lineage and not the organization. A node whose hops were cut off -- by depth, by `fanout` per node or by `limit` overall -- says so in `hasMoreUp`/`hasMoreDown`; walk again rooted there to continue. Unlike `lineageGraph` it never turns sideways: a node's siblings appear once its parent is walked from. `judgedShapes` adds what a person drew on the data: one JUDGED_ON edge per collection holding shapes judged on one of its lenses"

    class Arguments(BaseModel):
        """Arguments for GetLineage """
        start: LineageRootInput
        up: Annotated[int | None, GraphQLDefault('1')] = Field(default=None)
        down: Annotated[int | None, GraphQLDefault('3')] = Field(default=None)

    class Meta:
        """Meta class for GetLineage """
        document = 'fragment Lineage on Lineage {\n  root\n  truncated\n  nodes {\n    key\n    kind\n    id\n    name\n    depth\n    createdAt\n    taskId\n    hasMoreUp\n    hasMoreDown\n    app {\n      identifier\n      version\n      __typename\n    }\n    creator\n    steps\n    __typename\n  }\n  edges {\n    key\n    kind\n    source\n    target\n    taskId\n    primary\n    action {\n      hash\n      name\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nquery GetLineage($start: LineageRootInput!, $up: Int! = 1, $down: Int! = 3) {\n  lineage(start: $start, up: $up, down: $down) {\n    ...Lineage\n    __typename\n  }\n}'

class DerivedLineageQuery(BaseModel):
    """ What was made from a root along a path of steps, in order; no steps: everything."""
    derived_lineage: Lineage = Field(alias='derivedLineage')
    "What was made from one container or file along a path: the graph `lineage` draws (`up: 0`), of only the nodes on a way down from it that meets `steps` in order -- each step's matches (`LineageNode.steps`) and every node between them -- with every edge among them. A step matches a node any number of hops below the previous step's (unless `direct`), so a file's conversion or a pyramid level in between needs no step of its own. No steps: everything made from it. `depth` bounds the whole way, `limit` the nodes drawn (nearest first; `truncated` says so). `judgedShapes` as on `lineage`; a step asking for JUDGED implies it"

    class Arguments(BaseModel):
        """Arguments for DerivedLineage """
        start: LineageRootInput
        steps: list[LineageStepInput] | None = Field(default=None)
        depth: Annotated[int | None, GraphQLDefault('8')] = Field(default=None)

    class Meta:
        """Meta class for DerivedLineage """
        document = 'fragment Lineage on Lineage {\n  root\n  truncated\n  nodes {\n    key\n    kind\n    id\n    name\n    depth\n    createdAt\n    taskId\n    hasMoreUp\n    hasMoreDown\n    app {\n      identifier\n      version\n      __typename\n    }\n    creator\n    steps\n    __typename\n  }\n  edges {\n    key\n    kind\n    source\n    target\n    taskId\n    primary\n    action {\n      hash\n      name\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nquery DerivedLineage($start: LineageRootInput!, $steps: [LineageStepInput!], $depth: Int! = 8) {\n  derivedLineage(start: $start, steps: $steps, depth: $depth) {\n    ...Lineage\n    __typename\n  }\n}'

class ListRootsQuery(BaseModel):
    """ Where lineages start, e.g. the roots something was made from along `filters.derived`."""
    roots: tuple[RootNode, ...]
    "The newest parentless data, whatever its kind, newest first: what a home page lists. A root has no up-hop in `lineage` -- no derivation edge into another container and no file it was converted from; a file is one unless it was exported from a container. A file's converted series and a dataset's mask are not roots: they are reached from their parent, with `descendants`. Annotation collections are drawn rather than brought in and are never listed. `kinds` narrows it; the default is every other kind. `filters` narrows it further, by creator, collaboration, creation time and acquisition time; its `search` ranks by match instead of newest first"

    class Arguments(BaseModel):
        """Arguments for ListRoots """
        kinds: list[LineageNodeKind] | None = Field(default=None)
        filters: RootFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListRoots """
        document = 'fragment RootNode on RootNode {\n  key\n  kind\n  id\n  name\n  createdAt\n  __typename\n}\n\nquery ListRoots($kinds: [LineageNodeKind!], $filters: RootFilter, $pagination: OffsetPaginationInput) {\n  roots(kinds: $kinds, filters: $filters, pagination: $pagination) {\n    ...RootNode\n    __typename\n  }\n}'

class ListMeasuredRootsQuery(BaseModel):
    """ `roots`, narrowed also by what the data is about (`about`) and what a channel shows (`channel`)."""
    measured_roots: tuple[RootNode, ...] = Field(alias='measuredRoots')
    '`roots`, narrowed also by what the data is about: `filters.about` takes an entity filter (what the sample underwent, what was applied to it, where it is stored), `filters.channel` what a channel shows or detects. Only array data answers either -- a file by the series converted out of it -- so other kinds drop out while one is set'

    class Arguments(BaseModel):
        """Arguments for ListMeasuredRoots """
        kinds: list[LineageNodeKind] | None = Field(default=None)
        filters: MeasuredRootFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListMeasuredRoots """
        document = 'fragment RootNode on RootNode {\n  key\n  kind\n  id\n  name\n  createdAt\n  __typename\n}\n\nquery ListMeasuredRoots($kinds: [LineageNodeKind!], $filters: MeasuredRootFilter, $pagination: OffsetPaginationInput) {\n  measuredRoots(kinds: $kinds, filters: $filters, pagination: $pagination) {\n    ...RootNode\n    __typename\n  }\n}'

class LineageStepOptionsQueryLineageStepOptionsApps(BaseModel):
    """An app the organization's data was made with, and how much of it"""
    typename: Literal['CreatingApp'] = Field(alias='__typename', default='CreatingApp', exclude=True)
    identifier: str
    "The app's identifier, as `RootFilter.app` takes it"
    count: int
    'How many it made: of what `roots` lists, or of the asked kind'
    model_config = ConfigDict(frozen=True)

class LineageStepOptionsQueryLineageStepOptionsActions(BaseModel):
    """An action the organization's tasks ran, and how often"""
    typename: Literal['CreatingAction'] = Field(alias='__typename', default='CreatingAction', exclude=True)
    hash: str
    "The action's hash, as `LineageStepInput.action` takes it"
    name: str | None = Field(default=None)
    'Its name when a task last ran it, if the token said'
    count: int
    'How many tasks ran it here'
    model_config = ConfigDict(frozen=True)

class LineageStepOptionsQueryLineageStepOptions(BaseModel):
    """What a step of a lineage path can ask anywhere in the organization"""
    typename: Literal['LineageStepOptions'] = Field(alias='__typename', default='LineageStepOptions', exclude=True)
    apps: tuple[LineageStepOptionsQueryLineageStepOptionsApps, ...]
    'The apps any of its data was made with, most first'
    actions: tuple[LineageStepOptionsQueryLineageStepOptionsActions, ...]
    'The actions its tasks ran, most first'
    model_config = ConfigDict(frozen=True)

class LineageStepOptionsQuery(BaseModel):
    """ What a path step can ask anywhere: the apps data was made with, the actions its tasks ran."""
    lineage_step_options: LineageStepOptionsQueryLineageStepOptions = Field(alias='lineageStepOptions')
    'What a step of a lineage path (`derivedLineage`, `RootFilter.derived`) can ask anywhere in the organization: the apps any of its data was made with and the actions its tasks ran, most first. Where a root is at hand, its own lineage says it more narrowly'

    class Arguments(BaseModel):
        """Arguments for LineageStepOptions """
        pass

    class Meta:
        """Meta class for LineageStepOptions """
        document = 'query LineageStepOptions {\n  lineageStepOptions {\n    apps {\n      identifier\n      count\n      __typename\n    }\n    actions {\n      hash\n      name\n      count\n      __typename\n    }\n    __typename\n  }\n}'

class IsLineageRootQueryArrayDataset(DatasetTrait, BaseModel):
    """A multi-dimensional array dataset. Its dimensions and their types live on the axes of its INTRINSIC (pixel grid) coordinate system; physical units live on the physical spaces it has edges into; its pyramid levels are DataArrays, each mapping into its grid"""
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    is_lineage_root: bool = Field(alias='isLineageRoot')
    'Whether its lineage starts here: no derivation edge from another container above it. A file it was converted out of does not count -- the file is the bytes the lineage came in as, and its series are the roots. Where `derivedLineage` asks from'
    model_config = ConfigDict(frozen=True)

class IsLineageRootQuery(BaseModel):
    """ Whether an array dataset is where a lineage starts."""
    array_dataset: IsLineageRootQueryArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(BaseModel):
        """Arguments for IsLineageRoot """
        id: ID

    class Meta:
        """Meta class for IsLineageRoot """
        document = 'query IsLineageRoot($id: ID!) {\n  arrayDataset(id: $id) {\n    id\n    isLineageRoot\n    __typename\n  }\n}'

class DerivationKeysQueryDerivationKeys(BaseModel):
    """A key an app release has created derived data with: one word of its vocabulary"""
    typename: Literal['DerivationKeyUse'] = Field(alias='__typename', default='DerivationKeyUse', exclude=True)
    app: str | None = Field(default=None)
    "The app's identifier; null for data made through no known client"
    release: str | None = Field(default=None)
    "The app's release"
    key: DerivationKey
    'The key'
    kinds: tuple[str, ...]
    'What it made under this key, by type name (`ArrayDataset`)'
    actions: tuple[str, ...]
    'The actions whose tasks made it, by name; empty when made without a task'
    count: int
    'How many it made'
    model_config = ConfigDict(frozen=True)

class DerivationKeysQuery(BaseModel):
    """No documentation found for this operation."""
    derivation_keys: tuple[DerivationKeysQueryDerivationKeys, ...] = Field(alias='derivationKeys')
    "The keys apps created derived data with, per app release, with the kinds and actions behind each: the vocabulary a filter's or a lineage step's `key` names. Computed from the data on every read"

    class Arguments(BaseModel):
        """Arguments for DerivationKeys """
        app: str | None = Field(default=None)
        release: str | None = Field(default=None)

    class Meta:
        """Meta class for DerivationKeys """
        document = 'query DerivationKeys($app: String, $release: String) {\n  derivationKeys(app: $app, release: $release) {\n    app\n    release\n    key\n    kinds\n    actions\n    count\n    __typename\n  }\n}'

class GetMeshCollectionQuery(BaseModel):
    """No documentation found for this operation."""
    mesh_collection: MeshCollection = Field(alias='meshCollection')
    'Get a single mesh collection by ID'

    class Arguments(BaseModel):
        """Arguments for GetMeshCollection """
        id: ID

    class Meta:
        """Meta class for GetMeshCollection """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment FabriksStore on FabriksStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment MeshCollection on MeshCollection {\n  key\n  descriptors\n  id\n  name\n  label\n  specVersion\n  grid\n  encoding\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...FabriksStore\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}\n\nquery GetMeshCollection($id: ID!) {\n  meshCollection(id: $id) {\n    ...MeshCollection\n    __typename\n  }\n}'

class GetMeshCollectionsQuery(BaseModel):
    """No documentation found for this operation."""
    mesh_collections: tuple[MeshCollection, ...] = Field(alias='meshCollections')
    'List mesh collections (immutable Parquet-backed mesh sets, each in a coordinate system of its own)'

    class Arguments(BaseModel):
        """Arguments for GetMeshCollections """
        filters: MeshCollectionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for GetMeshCollections """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment FabriksStore on FabriksStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment MeshCollection on MeshCollection {\n  key\n  descriptors\n  id\n  name\n  label\n  specVersion\n  grid\n  encoding\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...FabriksStore\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}\n\nquery GetMeshCollections($filters: MeshCollectionFilter, $pagination: OffsetPaginationInput) {\n  meshCollections(filters: $filters, pagination: $pagination) {\n    ...MeshCollection\n    __typename\n  }\n}'

class SearchMeshCollectionsQueryOptions(MeshCollectionTrait, BaseModel):
    """An immutable collection of meshes, stored as one fabriks prefix. Ask its `store` for an access grant and query the Parquet directly (e.g. with DuckDB) rather than paginating meshes through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/meshcollection']] = '@mikro/meshcollection'
    typename: Literal['MeshCollection'] = Field(alias='__typename', default='MeshCollection', exclude=True)
    value: ID
    label: str
    "What to call this collection: its name, or its store's key when it has none"
    model_config = ConfigDict(frozen=True)

class SearchMeshCollectionsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchMeshCollectionsQueryOptions, ...]
    'List mesh collections (immutable Parquet-backed mesh sets, each in a coordinate system of its own)'

    class Arguments(BaseModel):
        """Arguments for SearchMeshCollections """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchMeshCollections """
        document = 'query SearchMeshCollections($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: meshCollections(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label\n    __typename\n  }\n}'

class GetNetworkCollectionQuery(BaseModel):
    """No documentation found for this operation."""
    network_collection: NetworkCollection = Field(alias='networkCollection')
    'Get a single network collection by ID'

    class Arguments(BaseModel):
        """Arguments for GetNetworkCollection """
        id: ID

    class Meta:
        """Meta class for GetNetworkCollection """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment KonnektionStore on KonnektionStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  attributes\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment NetworkCollection on NetworkCollection {\n  key\n  descriptors\n  id\n  name\n  label\n  specVersion\n  grid\n  encoding\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...KonnektionStore\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}\n\nquery GetNetworkCollection($id: ID!) {\n  networkCollection(id: $id) {\n    ...NetworkCollection\n    __typename\n  }\n}'

class GetNetworkCollectionsQuery(BaseModel):
    """No documentation found for this operation."""
    network_collections: tuple[NetworkCollection, ...] = Field(alias='networkCollections')
    'List network collections (immutable Parquet-backed node/edge networks, each in a coordinate system of its own)'

    class Arguments(BaseModel):
        """Arguments for GetNetworkCollections """
        filters: NetworkCollectionFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for GetNetworkCollections """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment KonnektionStore on KonnektionStore {\n  id\n  key\n  bucket\n  path\n  specVersion\n  grid\n  encoding\n  axes\n  counts\n  files\n  attributes\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment NetworkCollection on NetworkCollection {\n  key\n  descriptors\n  id\n  name\n  label\n  specVersion\n  grid\n  encoding\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  store {\n    ...KonnektionStore\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  __typename\n}\n\nquery GetNetworkCollections($filters: NetworkCollectionFilter, $pagination: OffsetPaginationInput) {\n  networkCollections(filters: $filters, pagination: $pagination) {\n    ...NetworkCollection\n    __typename\n  }\n}'

class SearchNetworkCollectionsQueryOptions(NetworkCollectionTrait, BaseModel):
    """An immutable collection of networks, stored as one konnektion prefix. Ask its `store` for an access grant and query the Parquet directly (e.g. with DuckDB) rather than paginating nodes through GraphQL"""
    __identifier__: ClassVar[Literal['@mikro/networkcollection']] = '@mikro/networkcollection'
    typename: Literal['NetworkCollection'] = Field(alias='__typename', default='NetworkCollection', exclude=True)
    value: ID
    label: str
    "What to call this collection: its name, or its store's key when it has none"
    model_config = ConfigDict(frozen=True)

class SearchNetworkCollectionsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchNetworkCollectionsQueryOptions, ...]
    'List network collections (immutable Parquet-backed node/edge networks, each in a coordinate system of its own)'

    class Arguments(BaseModel):
        """Arguments for SearchNetworkCollections """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchNetworkCollections """
        document = 'query SearchNetworkCollections($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: networkCollections(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label\n    __typename\n  }\n}'

class GetStockQueryEntity(BaseModel):
    """One thing in the world: an animal, a slice, a cell, a reagent lot. Data mentions it; protocol events happen to it"""
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    stock: Stock | None = Field(default=None)
    '(a QUANTIFIED kind) how much is probably left: its last stock check, else its starting amount, less the uses recorded since; null, it is not counted'
    stock_checks: tuple[StockCheck, ...] = Field(alias='stockChecks')
    'Its stock checks, newest first'
    model_config = ConfigDict(frozen=True)

class GetStockQuery(BaseModel):
    """No documentation found for this operation."""
    entity: GetStockQueryEntity
    'Get an entity by ID'

    class Arguments(BaseModel):
        """Arguments for GetStock """
        id: ID

    class Meta:
        """Meta class for GetStock """
        document = 'fragment Stock on Stock {\n  unit\n  amount\n  since\n  sinceCheck\n  used\n  uses\n  uncountedUses\n  leftover\n  probablyEmpty\n  __typename\n}\n\nfragment StockCheck on StockCheck {\n  id\n  amount\n  at\n  note\n  entity {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nquery GetStock($id: ID!) {\n  entity(id: $id) {\n    id\n    stock {\n      ...Stock\n      __typename\n    }\n    stockChecks {\n      ...StockCheck\n      __typename\n    }\n    __typename\n  }\n}'

class ListSetupsQuery(BaseModel):
    """No documentation found for this operation."""
    setups: tuple[Setup, ...]
    'List setups (instruments grouped as revisions of one physical setup)'

    class Arguments(BaseModel):
        """Arguments for ListSetups """
        filters: SetupFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListSetups """
        document = 'fragment Setup on Setup {\n  id\n  name\n  category\n  description\n  frames {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nquery ListSetups($filters: SetupFilter, $pagination: OffsetPaginationInput) {\n  setups(filters: $filters, pagination: $pagination) {\n    ...Setup\n    __typename\n  }\n}'

class GetPlannedEventQuery(BaseModel):
    """No documentation found for this operation."""
    planned_event: PlannedEvent = Field(alias='plannedEvent')
    'Get a plan by ID'

    class Arguments(BaseModel):
        """Arguments for GetPlannedEvent """
        id: ID

    class Meta:
        """Meta class for GetPlannedEvent """
        document = 'fragment PlannedParticipant on PlannedParticipant {\n  id\n  role\n  count\n  entity {\n    id\n    name\n    __typename\n  }\n  kind {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nfragment PlannedEvent on PlannedEvent {\n  id\n  category\n  status\n  name\n  start\n  end\n  parameters\n  note\n  reason\n  series\n  offsetDays\n  overdue\n  protocol {\n    id\n    name\n    __typename\n  }\n  setup {\n    id\n    name\n    __typename\n  }\n  assignee {\n    id\n    sub\n    __typename\n  }\n  event {\n    id\n    __typename\n  }\n  afterPlan {\n    id\n    __typename\n  }\n  afterEvent {\n    id\n    __typename\n  }\n  participants {\n    ...PlannedParticipant\n    __typename\n  }\n  __typename\n}\n\nquery GetPlannedEvent($id: ID!) {\n  plannedEvent(id: $id) {\n    ...PlannedEvent\n    __typename\n  }\n}'

class ListPlannedEventsQuery(BaseModel):
    """ The lab calendar, soonest first."""
    planned_events: tuple[PlannedEvent, ...] = Field(alias='plannedEvents')
    'The lab calendar: plans, soonest first unless ordered otherwise'

    class Arguments(BaseModel):
        """Arguments for ListPlannedEvents """
        filters: PlannedEventFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListPlannedEvents """
        document = 'fragment PlannedParticipant on PlannedParticipant {\n  id\n  role\n  count\n  entity {\n    id\n    name\n    __typename\n  }\n  kind {\n    id\n    key\n    __typename\n  }\n  __typename\n}\n\nfragment PlannedEvent on PlannedEvent {\n  id\n  category\n  status\n  name\n  start\n  end\n  parameters\n  note\n  reason\n  series\n  offsetDays\n  overdue\n  protocol {\n    id\n    name\n    __typename\n  }\n  setup {\n    id\n    name\n    __typename\n  }\n  assignee {\n    id\n    sub\n    __typename\n  }\n  event {\n    id\n    __typename\n  }\n  afterPlan {\n    id\n    __typename\n  }\n  afterEvent {\n    id\n    __typename\n  }\n  participants {\n    ...PlannedParticipant\n    __typename\n  }\n  __typename\n}\n\nquery ListPlannedEvents($filters: PlannedEventFilter, $pagination: OffsetPaginationInput) {\n  plannedEvents(filters: $filters, pagination: $pagination) {\n    ...PlannedEvent\n    __typename\n  }\n}'

class ListScheduleTemplatesQuery(BaseModel):
    """No documentation found for this operation."""
    schedule_templates: tuple[ScheduleTemplate, ...] = Field(alias='scheduleTemplates')
    'Reusable experiment timelines'

    class Arguments(BaseModel):
        """Arguments for ListScheduleTemplates """
        pass

    class Meta:
        """Meta class for ListScheduleTemplates """
        document = 'fragment ScheduleTemplate on ScheduleTemplate {\n  id\n  name\n  description\n  steps {\n    key\n    category\n    protocol\n    name\n    after\n    offsetDays\n    setup\n    parameters\n    participants {\n      role\n      subject\n      kind\n      count\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nquery ListScheduleTemplates {\n  scheduleTemplates {\n    ...ScheduleTemplate\n    __typename\n  }\n}'

class ReadoutTableQuery(BaseModel):
    """ A project's readout read now, a page at a time: `after` the last entity of the page before, at one `version`."""
    readout_table: ReadoutPage = Field(alias='readoutTable')
    "A project's readout read now: one row per member (a slot's), one value per measure, with warnings where a value is missing or doubtful; TABLE columns come as each member's plan, whose rows are the table's rows. Values are worked out on every read; a blinded user reads it coded. Paged by member"

    class Arguments(BaseModel):
        """Arguments for ReadoutTable """
        project: ID
        version: int | None = Field(default=None)
        after: ID | None = Field(default=None)
        limit: int | None = Field(default=None)
        draft: ReadoutDraftInput | None = Field(default=None)

    class Meta:
        """Meta class for ReadoutTable """
        document = 'fragment ReadoutCandidate on ReadoutCandidate {\n  id\n  name\n  app\n  version\n  createdAt\n  event {\n    id\n    __typename\n  }\n  trail {\n    kind\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment ReadoutCellPlan on ReadoutCellPlan {\n  found {\n    ...ReadoutCandidate\n    __typename\n  }\n  store\n  sql\n  column\n  factor\n  unit\n  aggregate\n  __typename\n}\n\nfragment ReadoutMeasure on ReadoutMeasure {\n  key\n  label\n  feature\n  source\n  sourceKey\n  protocol\n  unit\n  aggregate\n  path {\n    ...ReadoutPath\n    __typename\n  }\n  __typename\n}\n\nfragment ReadoutPath on ReadoutPath {\n  feature\n  protocol\n  steps {\n    app\n    action\n    kinds\n    direct\n    __typename\n  }\n  pick\n  __typename\n}\n\nfragment ReadoutRowPlan on ReadoutRowPlan {\n  found {\n    ...ReadoutCandidate\n    __typename\n  }\n  store\n  sql\n  columns {\n    measure\n    column\n    factor\n    unit\n    __typename\n  }\n  __typename\n}\n\nfragment ReadoutPage on ReadoutTable {\n  total\n  coded\n  measures {\n    ...ReadoutMeasure\n    __typename\n  }\n  path {\n    ...ReadoutPath\n    __typename\n  }\n  readout {\n    id\n    version\n    slot\n    measures {\n      ...ReadoutMeasure\n      __typename\n    }\n    path {\n      ...ReadoutPath\n      __typename\n    }\n    __typename\n  }\n  rows {\n    entity {\n      id\n      name\n      kind {\n        id\n        key\n        __typename\n      }\n      __typename\n    }\n    groups\n    cells {\n      measure\n      value\n      unit\n      code\n      count\n      warnings\n      plan {\n        ...ReadoutCellPlan\n        __typename\n      }\n      __typename\n    }\n    plan {\n      ...ReadoutRowPlan\n      __typename\n    }\n    candidates {\n      ...ReadoutCandidate\n      __typename\n    }\n    warnings\n    __typename\n  }\n  __typename\n}\n\nquery ReadoutTable($project: ID!, $version: Int, $after: ID, $limit: Int, $draft: ReadoutDraftInput) {\n  readoutTable(\n    project: $project\n    version: $version\n    after: $after\n    limit: $limit\n    draft: $draft\n  ) {\n    ...ReadoutPage\n    __typename\n  }\n}'

class GetScalarDatasetQuery(BaseModel):
    """No documentation found for this operation."""
    scalar_dataset: ScalarDataset = Field(alias='scalarDataset')
    'Get a single scalar dataset by ID'

    class Arguments(BaseModel):
        """Arguments for GetScalarDataset """
        id: ID

    class Meta:
        """Meta class for GetScalarDataset """
        document = 'fragment ScalarDataset on ScalarDataset {\n  descriptors\n  id\n  name\n  key\n  magnitude\n  unit\n  code\n  origin\n  supersedes {\n    id\n    __typename\n  }\n  createdAt\n  __typename\n}\n\nquery GetScalarDataset($id: ID!) {\n  scalarDataset(id: $id) {\n    ...ScalarDataset\n    __typename\n  }\n}'

class ListScalarDatasetsQuery(BaseModel):
    """No documentation found for this operation."""
    scalar_datasets: tuple[ScalarDataset, ...] = Field(alias='scalarDatasets')
    'List scalar datasets: single values (a quantity or a code), each derived from what it was computed from'

    class Arguments(BaseModel):
        """Arguments for ListScalarDatasets """
        filters: ScalarDatasetFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListScalarDatasets """
        document = 'fragment ScalarDataset on ScalarDataset {\n  descriptors\n  id\n  name\n  key\n  magnitude\n  unit\n  code\n  origin\n  supersedes {\n    id\n    __typename\n  }\n  createdAt\n  __typename\n}\n\nquery ListScalarDatasets($filters: ScalarDatasetFilter, $pagination: OffsetPaginationInput) {\n  scalarDatasets(filters: $filters, pagination: $pagination) {\n    ...ScalarDataset\n    __typename\n  }\n}'

class SearchScalarDatasetsQueryOptions(BaseModel):
    """One value about one thing: a quantity (magnitude + unit) or a code, in a space of its own with no axes. `derivedFrom` names what it was computed from. Immutable: a correction supersedes it"""
    __identifier__: ClassVar[Literal['@mikro/scalardataset']] = '@mikro/scalardataset'
    typename: Literal['ScalarDataset'] = Field(alias='__typename', default='ScalarDataset', exclude=True)
    value: ID
    label: str
    'What was measured, namespaced by who measured it: `ais_suite/ais_length`, or `org/cluster_count` for what people enter'
    model_config = ConfigDict(frozen=True)

class SearchScalarDatasetsQuery(BaseModel):
    """ Searched by key, narrowed by what the port requires."""
    options: tuple[SearchScalarDatasetsQueryOptions, ...]
    'List scalar datasets: single values (a quantity or a code), each derived from what it was computed from'

    class Arguments(BaseModel):
        """Arguments for SearchScalarDatasets """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        requires: list[DescriptorConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchScalarDatasets """
        document = 'query SearchScalarDatasets($search: String, $values: [ID!], $requires: [DescriptorConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: scalarDatasets(\n    filters: { key: { iContains: $search }, ids: $values, requires: $requires }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: key\n    __typename\n  }\n}'

class ScalarKeysQueryScalarKeys(BaseModel):
    """One scalar key in use: a key with its unit (quantities) or as a code, how often, by whom, and how near the asking shape"""
    typename: Literal['ScalarKeyOption'] = Field(alias='__typename', default='ScalarKeyOption', exclude=True)
    key: str
    unit: str | None = Field(default=None)
    '(quantity) Its unit, as pint reads it'
    code: bool
    'Whether its values are codes, not quantities'
    count: int
    'How many scalars in the organization use it'
    judged: int
    'How many of them a person judged'
    apps: tuple[str, ...]
    'The apps that recorded it'
    codes: tuple[str, ...]
    '(code) The codes recorded, at most 50'
    tier: ScalarKeyTier
    model_config = ConfigDict(frozen=True)

class ScalarKeysQuery(BaseModel):
    """ The keys in use: one option per key, unit and quantity-or-code, near `annotation` first."""
    scalar_keys: tuple[ScalarKeysQueryScalarKeys, ...] = Field(alias='scalarKeys')
    "The scalar keys in use in the organization, one option per key, unit and quantity-or-code, with how often, how often judged, which apps and which codes. Near `annotation` first (on it, on shapes that are the same kind's feature, in its collection), then most used. What a person picks a key from"

    class Arguments(BaseModel):
        """Arguments for ScalarKeys """
        annotation: ID | None = Field(default=None)
        search: str | None = Field(default=None)
        limit: int | None = Field(default=None)

    class Meta:
        """Meta class for ScalarKeys """
        document = 'query ScalarKeys($annotation: ID, $search: String, $limit: Int) {\n  scalarKeys(annotation: $annotation, search: $search, limit: $limit) {\n    key\n    unit\n    code\n    count\n    judged\n    apps\n    codes\n    tier\n    __typename\n  }\n}'

class ListScalesQuery(BaseModel):
    """No documentation found for this operation."""
    data_arrays: tuple[Scale, ...] = Field(alias='dataArrays')
    'List data arrays (the multiscale zarr arrays backing array datasets)'

    class Arguments(BaseModel):
        """Arguments for ListScales """
        filters: DataArrayFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for ListScales """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Scale on DataArray {\n  id\n  level\n  shape\n  chunkShape\n  scaleMethod\n  store {\n    ...ZarrStore\n    __typename\n  }\n  relativeScale {\n    axis\n    factor\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nquery ListScales($filters: DataArrayFilter, $pagination: OffsetPaginationInput) {\n  dataArrays(\n    filters: $filters\n    ordering: [{ level: ASC }]\n    pagination: $pagination\n  ) {\n    ...Scale\n    __typename\n  }\n}'

class GetScaleRoutesQueryCoordinateSystem(CoordinateSystemTrait, BaseModel):
    """A named coordinate space: a node in the transformation graph. Its axes are ordered, and that order is the order of the array's dimensions"""
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    voxel_sizes: tuple[ScaleRoute, ...] = Field(alias='voxelSizes')
    'Every physical space this space reaches with the edges, each by its best route and with the size one step along each axis measures there, canonical first -- ranked as `ArrayLens.voxelSizes` ranks them (the weakest validity on the route, then fewest hops), so a calibration several steps away is found. Empty for a space that is itself physical, or that reaches none'
    model_config = ConfigDict(frozen=True)

class GetScaleRoutesQuery(BaseModel):
    """ Every physical space a grid reaches, the server's choice marked `canonical`."""
    coordinate_system: GetScaleRoutesQueryCoordinateSystem = Field(alias='coordinateSystem')
    'Get a single coordinate system by ID'

    class Arguments(BaseModel):
        """Arguments for GetScaleRoutes """
        system: ID

    class Meta:
        """Meta class for GetScaleRoutes """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment ScaleRoute on VoxelSize {\n  canonical\n  problem\n  system {\n    ...CoordinateSystem\n    __typename\n  }\n  route {\n    ...Transformation\n    __typename\n  }\n  __typename\n}\n\nquery GetScaleRoutes($system: ID!) {\n  coordinateSystem(id: $system) {\n    id\n    voxelSizes {\n      ...ScaleRoute\n      __typename\n    }\n    __typename\n  }\n}'

class GetFieldArrayQueryCoordinateSystemArrayDatasetInlineFragment(ArrayDataset, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQueryCoordinateSystem(CoordinateSystemTrait, BaseModel):
    """A named coordinate space: a node in the transformation graph. Its axes are ordered, and that order is the order of the array's dimensions"""
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    residents: tuple[GetFieldArrayQueryCoordinateSystemArrayDatasetInlineFragment, ...]
    "The data living in this space. Empty for a pure reference frame -- a world, an atlas -- which is what a space with no residents *is*; there is no separate kind to consult. Several residents may share one space: a dataset's own pyramid levels live in its grid, and a hundred tiles acquired on one stage can be registered into one stage frame. A container appears once: its whole lens is the container's handle, not a second resident, so only the lenses that select something are listed beside it"
    model_config = ConfigDict(frozen=True)

class GetFieldArrayQuery(BaseModel):
    """ The array a FIELD part reads: the dataset living in the part's system."""
    coordinate_system: GetFieldArrayQueryCoordinateSystem = Field(alias='coordinateSystem')
    'Get a single coordinate system by ID'

    class Arguments(BaseModel):
        """Arguments for GetFieldArray """
        system: ID

    class Meta:
        """Meta class for GetFieldArray """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ZarrStore on ZarrStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment ArrayDataset on ArrayDataset {\n  key\n  descriptors\n  id\n  name\n  axisNames\n  shape\n  multiscale\n  acquisitionStart\n  acquisitionEnd\n  intrinsicSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  dataArrays {\n    id\n    level\n    shape\n    chunkShape\n    store {\n      ...ZarrStore\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nquery GetFieldArray($system: ID!) {\n  coordinateSystem(id: $system) {\n    id\n    residents {\n      ... on ArrayDataset {\n        ...ArrayDataset\n      }\n      __typename\n    }\n    __typename\n  }\n}'

class GetChannelDyesQueryChannelLabellingChannelsFluorophoresKind(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    label: str
    model_config = ConfigDict(frozen=True)

class GetChannelDyesQueryChannelLabellingChannelsFluorophores(BaseModel):
    """A fluorophore or stain a channel detects, and how that is known"""
    typename: Literal['DetectedFluorophore'] = Field(alias='__typename', default='DetectedFluorophore', exclude=True)
    kind: GetChannelDyesQueryChannelLabellingChannelsFluorophoresKind
    source: ChannelEvidence
    model_config = ConfigDict(frozen=True)

class GetChannelDyesQueryChannelLabellingChannelsShowsKind(BaseModel):
    """A kind of thing (Animal, Cell, Nucleus, MAP2). Flat: kinds have no parents"""
    __identifier__: ClassVar[Literal['@mikro/entitykind']] = '@mikro/entitykind'
    typename: Literal['EntityKind'] = Field(alias='__typename', default='EntityKind', exclude=True)
    id: ID
    label: str
    model_config = ConfigDict(frozen=True)

class GetChannelDyesQueryChannelLabellingChannelsShows(BaseModel):
    """A kind a channel shows, and how that is known"""
    typename: Literal['ShownKind'] = Field(alias='__typename', default='ShownKind', exclude=True)
    kind: GetChannelDyesQueryChannelLabellingChannelsShowsKind
    model_config = ConfigDict(frozen=True)

class GetChannelDyesQueryChannelLabellingChannels(BaseModel):
    """One channel: what it detects and what it shows"""
    typename: Literal['ChannelReading'] = Field(alias='__typename', default='ChannelReading', exclude=True)
    index: int | None = Field(default=None)
    'Its index on the `c` axis; null for a dataset without one'
    fluorophores: tuple[GetChannelDyesQueryChannelLabellingChannelsFluorophores, ...]
    'What it detects: fluorophores; on a transmitted-light channel, stains'
    shows: tuple[GetChannelDyesQueryChannelLabellingChannelsShows, ...]
    model_config = ConfigDict(frozen=True)

class GetChannelDyesQueryChannelLabelling(BaseModel):
    """What each channel of a dataset shows, computed from the records"""
    typename: Literal['ChannelLabelling'] = Field(alias='__typename', default='ChannelLabelling', exclude=True)
    channels: tuple[GetChannelDyesQueryChannelLabellingChannels, ...]
    model_config = ConfigDict(frozen=True)

class GetChannelDyesQuery(BaseModel):
    """ Each channel's dye and what it shows, as the server computes them (nothing stored)."""
    channel_labelling: GetChannelDyesQueryChannelLabelling = Field(alias='channelLabelling')
    "What each channel of a dataset shows, computed from its stains: its fluorophore (asserted, named or matched by spectrum) and where the reagents' bonds lead from it. Nothing is stored; a contradicting LABELS is reported"

    class Arguments(BaseModel):
        """Arguments for GetChannelDyes """
        dataset: ID

    class Meta:
        """Meta class for GetChannelDyes """
        document = 'query GetChannelDyes($dataset: ID!) {\n  channelLabelling(dataset: $dataset) {\n    channels {\n      index\n      fluorophores {\n        kind {\n          id\n          label\n          __typename\n        }\n        source\n        __typename\n      }\n      shows {\n        kind {\n          id\n          label\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n}'

class GetSceneQuery(BaseModel):
    """No documentation found for this operation."""
    scene: Scene
    'Get a single scene by ID'

    class Arguments(BaseModel):
        """Arguments for GetScene """
        id: ID

    class Meta:
        """Meta class for GetScene """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nquery GetScene($id: ID!) {\n  scene(id: $id) {\n    ...Scene\n    __typename\n  }\n}'

class SearchScenesQueryOptions(SceneTrait, BaseModel):
    """A composition that shows **where**: every screen axis is an axis of its world -- a place, with a time or space axis -- and each layer is placed there by the graph's edges, so refining a registration moves what is drawn. Values are drawn as appearance: an image's intensity as colour, a table's `area` as the colour or size of its points. The counterpart of a chart, which shows *how much*: there values are drawn as position. The same table lens may be drawn both ways -- nuclei at their `(y, x)` on the image here, at `(area, volume)` in a VALUES chart. If rotating the view makes sense, it is a scene. The scene carries no units of its own -- they are per-axis, on the axes of its world system"""
    __identifier__: ClassVar[Literal['@mikro/scene']] = '@mikro/scene'
    typename: Literal['Scene'] = Field(alias='__typename', default='Scene', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchScenesQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchScenesQueryOptions, ...]
    'List scenes (compositions of layers over array datasets)'

    class Arguments(BaseModel):
        """Arguments for SearchScenes """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchScenes """
        document = 'query SearchScenes($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: scenes(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class GetSceneSnapshotQuery(BaseModel):
    """No documentation found for this operation."""
    scene_snapshot: SceneSnapshot = Field(alias='sceneSnapshot')
    'Get a single scene snapshot by ID'

    class Arguments(BaseModel):
        """Arguments for GetSceneSnapshot """
        id: ID

    class Meta:
        """Meta class for GetSceneSnapshot """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment MediaStore on MediaStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nfragment SceneSnapshot on SceneSnapshot {\n  descriptors\n  id\n  name\n  scene {\n    ...Scene\n    __typename\n  }\n  store {\n    ...MediaStore\n    __typename\n  }\n  __typename\n}\n\nquery GetSceneSnapshot($id: ID!) {\n  sceneSnapshot(id: $id) {\n    ...SceneSnapshot\n    __typename\n  }\n}'

class GetSceneSnapshotsQuery(BaseModel):
    """No documentation found for this operation."""
    scene_snapshots: tuple[SceneSnapshot, ...] = Field(alias='sceneSnapshots')
    'List scene snapshots (pre-rendered pictures of a composition, for previewing it without compositing the layers)'

    class Arguments(BaseModel):
        """Arguments for GetSceneSnapshots """
        filters: SceneSnapshotFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for GetSceneSnapshots """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment MediaStore on MediaStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Scene on Scene {\n  descriptors\n  name\n  id\n  preferredView\n  backgroundColor\n  worldCoordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nfragment SceneSnapshot on SceneSnapshot {\n  descriptors\n  id\n  name\n  scene {\n    ...Scene\n    __typename\n  }\n  store {\n    ...MediaStore\n    __typename\n  }\n  __typename\n}\n\nquery GetSceneSnapshots($filters: SceneSnapshotFilter, $pagination: OffsetPaginationInput) {\n  sceneSnapshots(filters: $filters, pagination: $pagination) {\n    ...SceneSnapshot\n    __typename\n  }\n}'

class SearchSceneSnapshotsQueryOptions(BaseModel):
    """A pre-rendered picture of a composition: every layer of the scene, blended. Clients use snapshots to preview without compositing the layers themselves. A picture of the scene, not of any one lens in it -- `Lens.latestSnapshot` and `ArrayDataset.latestSnapshot` offer the newest picture of the scene the lens nominates, which may stage other data too"""
    __identifier__: ClassVar[Literal['@mikro/scenesnapshot']] = '@mikro/scenesnapshot'
    typename: Literal['SceneSnapshot'] = Field(alias='__typename', default='SceneSnapshot', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchSceneSnapshotsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchSceneSnapshotsQueryOptions, ...]
    'List scene snapshots (pre-rendered pictures of a composition, for previewing it without compositing the layers)'

    class Arguments(BaseModel):
        """Arguments for SearchSceneSnapshots """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        """Meta class for SearchSceneSnapshots """
        document = 'query SearchSceneSnapshots($search: String, $values: [ID!], $limit: Int, $offset: Int = 0) {\n  options: sceneSnapshots(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class GetSparseDatasetQuery(BaseModel):
    """No documentation found for this operation."""
    sparse_dataset: SparseDataset = Field(alias='sparseDataset')
    'Get a single sparse dataset by ID'

    class Arguments(BaseModel):
        """Arguments for GetSparseDataset """
        id: ID

    class Meta:
        """Meta class for GetSparseDataset """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment SparseStore on SparseStore {\n  id\n  key\n  bucket\n  path\n  spec\n  shape\n  layouts {\n    path\n    encoding\n    encodingVersion\n    indexedAxis\n    indexOrder\n    nnz\n    dtype\n    chunks\n    rangeReadable\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment SparseArray on SparseArray {\n  id\n  indexedAxis\n  indexedAxisName\n  path\n  store {\n    ...SparseStore\n    __typename\n  }\n  __typename\n}\n\nfragment SparseAxisReference on SparseAxisReference {\n  id\n  axis\n  references {\n    id\n    name\n    __typename\n  }\n  __typename\n}\n\nfragment SparseDataset on SparseDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  axisNames\n  shape\n  indexableAxes\n  arrays {\n    ...SparseArray\n    __typename\n  }\n  axisReferences {\n    ...SparseAxisReference\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  __typename\n}\n\nquery GetSparseDataset($id: ID!) {\n  sparseDataset(id: $id) {\n    ...SparseDataset\n    __typename\n  }\n}'

class SearchSparseDatasetsQueryOptions(SparseDatasetTrait, BaseModel):
    """A sparse matrix over two enumerated axes -- objects on one, features on the other -- stored as anndata-spelled zarr groups. It exists because a colouring names one *column*, so a colourable measurement is a column of a table: right for a few hundred features and impossible for a transcriptome, where a feature stops being a schema fact and becomes a data one. **Each axis is identified exactly once**, by its own `identifiedBy` -- a source whose contents are the ids, or the table whose rows the positions are. Its stores, axes and coordinate system are fixed at creation; a recomputation is a new dataset"""
    __identifier__: ClassVar[Literal['@mikro/sparsedataset']] = '@mikro/sparsedataset'
    typename: Literal['SparseDataset'] = Field(alias='__typename', default='SparseDataset', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchSparseDatasetsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchSparseDatasetsQueryOptions, ...]
    'List sparse datasets (matrices over two enumerated axes, stored as anndata-spelled zarr groups)'

    class Arguments(BaseModel):
        """Arguments for SearchSparseDatasets """
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)

    class Meta:
        """Meta class for SearchSparseDatasets """
        document = 'query SearchSparseDatasets($search: String, $values: [ID!]) {\n  options: sparseDatasets(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: 10 }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'

class GetTableDatasetQuery(BaseModel):
    """No documentation found for this operation."""
    table_dataset: TableDataset = Field(alias='tableDataset')
    'Get a single table dataset by ID'

    class Arguments(BaseModel):
        """Arguments for GetTableDataset """
        id: ID

    class Meta:
        """Meta class for GetTableDataset """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ParquetStore on ParquetStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment TableDataset on TableDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  store {\n    ...ParquetStore\n    __typename\n  }\n  columns {\n    id\n    order\n    name\n    dtype\n    role\n    axisType\n    unit\n    longName\n    references {\n      id\n      __typename\n    }\n    nodeReferences {\n      id\n      __typename\n    }\n    variesOver\n    bounds {\n      axis\n      side\n      __typename\n    }\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  axisNames\n  provenanceMetadata\n  visualizations {\n    __typename\n    id\n    name\n  }\n  __typename\n}\n\nquery GetTableDataset($id: ID!) {\n  tableDataset(id: $id) {\n    ...TableDataset\n    __typename\n  }\n}'

class GetTableDatasetsQuery(BaseModel):
    """No documentation found for this operation."""
    table_datasets: tuple[TableDataset, ...] = Field(alias='tableDatasets')
    'List table datasets (Parquet-backed tables of scientific records: measurements, localizations, expression levels)'

    class Arguments(BaseModel):
        """Arguments for GetTableDatasets """
        filters: TableDatasetFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for GetTableDatasets """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment ParquetStore on ParquetStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nfragment TableDataset on TableDataset {\n  key\n  descriptors\n  id\n  name\n  description\n  store {\n    ...ParquetStore\n    __typename\n  }\n  columns {\n    id\n    order\n    name\n    dtype\n    role\n    axisType\n    unit\n    longName\n    references {\n      id\n      __typename\n    }\n    nodeReferences {\n      id\n      __typename\n    }\n    variesOver\n    bounds {\n      axis\n      side\n      __typename\n    }\n    __typename\n  }\n  coordinateSystem {\n    ...CoordinateSystem\n    __typename\n  }\n  derivedFrom {\n    ...Transformation\n    __typename\n  }\n  axisNames\n  provenanceMetadata\n  visualizations {\n    __typename\n    id\n    name\n  }\n  __typename\n}\n\nquery GetTableDatasets($filters: TableDatasetFilter, $pagination: OffsetPaginationInput) {\n  tableDatasets(filters: $filters, pagination: $pagination) {\n    ...TableDataset\n    __typename\n  }\n}'

class GetTransformationQueryTransformationBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    model_config = ConfigDict(frozen=True)

class GetTransformationQueryTransformationBaseAffineTransformation(TransformationAffineTransformation, GetTransformationQueryTransformationBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class GetTransformationQueryTransformationBaseByDimensionTransformation(TransformationByDimensionTransformation, GetTransformationQueryTransformationBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class GetTransformationQueryTransformationBaseIdentityTransformation(TransformationIdentityTransformation, GetTransformationQueryTransformationBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class GetTransformationQueryTransformationBaseMapAxisTransformation(TransformationMapAxisTransformation, GetTransformationQueryTransformationBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class GetTransformationQueryTransformationBaseRotationTransformation(TransformationRotationTransformation, GetTransformationQueryTransformationBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class GetTransformationQueryTransformationBaseScaleTransformation(TransformationScaleTransformation, GetTransformationQueryTransformationBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class GetTransformationQueryTransformationBaseSequenceTransformation(TransformationSequenceTransformation, GetTransformationQueryTransformationBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class GetTransformationQueryTransformationBaseTranslationTransformation(TransformationTranslationTransformation, GetTransformationQueryTransformationBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class GetTransformationQueryTransformationBaseUnmappableTransformation(TransformationUnmappableTransformation, GetTransformationQueryTransformationBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class GetTransformationQueryTransformationBaseCatchAll(TransformationCatch, GetTransformationQueryTransformationBase, BaseModel):
    """Catch all class for GetTransformationQueryTransformationBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetTransformationQuery(BaseModel):
    """No documentation found for this operation."""
    transformation: Annotated[GetTransformationQueryTransformationBaseAffineTransformation | GetTransformationQueryTransformationBaseByDimensionTransformation | GetTransformationQueryTransformationBaseIdentityTransformation | GetTransformationQueryTransformationBaseMapAxisTransformation | GetTransformationQueryTransformationBaseRotationTransformation | GetTransformationQueryTransformationBaseScaleTransformation | GetTransformationQueryTransformationBaseSequenceTransformation | GetTransformationQueryTransformationBaseTranslationTransformation | GetTransformationQueryTransformationBaseUnmappableTransformation, Field(discriminator='typename')] | GetTransformationQueryTransformationBaseCatchAll
    'Get a single transformation by ID'

    class Arguments(BaseModel):
        """Arguments for GetTransformation """
        id: ID

    class Meta:
        """Meta class for GetTransformation """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nquery GetTransformation($id: ID!) {\n  transformation(id: $id) {\n    ...Transformation\n    __typename\n  }\n}'

class GetTransformationsQueryTransformationsBase(BaseModel):
    """A directed edge of the coordinate graph, mapping `input` to `output`. Direction is always forward. The concrete kind (Scale, Translation, Affine, Sequence, ...) carries the parameters"""
    model_config = ConfigDict(frozen=True)

class GetTransformationsQueryTransformationsBaseAffineTransformation(TransformationAffineTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, BaseModel):
    """A general affine map, given as an M x (N+1) matrix with rows outermost"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['AffineTransformation'] = Field(alias='__typename', default='AffineTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseByDimensionTransformation(TransformationByDimensionTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, BaseModel):
    """Parts side by side, each mapping its own input axes onto its own output axes by one kind -- a pixel size on (y, x), the instants of each frame read from an array on t, a label mask's ids. Disjoint on both sides, so every axis has one map. An axis no part names is one the edge says nothing about: nothing passes through implicitly, which is how a registration crosses a rank boundary -- a (c,y,x) dataset placed into a (t,z,y,x) world names y and x and says nothing about c, t and z. `inputAxes` and `outputAxes` are the parts' axes, in part order"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ByDimensionTransformation'] = Field(alias='__typename', default='ByDimensionTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseIdentityTransformation(TransformationIdentityTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, BaseModel):
    """The identity map: input and output coordinates are the same"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['IdentityTransformation'] = Field(alias='__typename', default='IdentityTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseMapAxisTransformation(TransformationMapAxisTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, BaseModel):
    """A permutation of axes, mapping each input axis to an output axis by name"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['MapAxisTransformation'] = Field(alias='__typename', default='MapAxisTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseRotationTransformation(TransformationRotationTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, BaseModel):
    """A rotation, given as an orthonormal matrix"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['RotationTransformation'] = Field(alias='__typename', default='RotationTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseScaleTransformation(TransformationScaleTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, BaseModel):
    """A per-axis multiplication, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['ScaleTransformation'] = Field(alias='__typename', default='ScaleTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseSequenceTransformation(TransformationSequenceTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, BaseModel):
    """An ordered composition of steps, applied first to last: one edge, carrying its map as `steps`. The ingest writes one for a stepped lens and for a downsampled pyramid level (a scale, then the half-voxel translation)"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['SequenceTransformation'] = Field(alias='__typename', default='SequenceTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseTranslationTransformation(TransformationTranslationTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, BaseModel):
    """A per-axis offset, with one entry per input axis"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['TranslationTransformation'] = Field(alias='__typename', default='TranslationTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseUnmappableTransformation(TransformationUnmappableTransformation, GetTransformationsQueryTransformationsBase, TransformationTrait, BaseModel):
    """A declared NON-correspondence: the two systems are related -- one was computed from the other -- and no point of either maps to a point of the other. It has no parameters, no rank and no matrix, and no placement search will walk it, in either direction. This is what a per-object measurement table's relation to the image it was measured from looks like"""
    __identifier__: ClassVar[Literal['@mikro/transformation']] = '@mikro/transformation'
    typename: Literal['UnmappableTransformation'] = Field(alias='__typename', default='UnmappableTransformation', exclude=True)

class GetTransformationsQueryTransformationsBaseCatchAll(TransformationCatch, GetTransformationsQueryTransformationsBase, BaseModel):
    """Catch all class for GetTransformationsQueryTransformationsBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetTransformationsQuery(BaseModel):
    """No documentation found for this operation."""
    transformations: tuple[Annotated[GetTransformationsQueryTransformationsBaseAffineTransformation | GetTransformationsQueryTransformationsBaseByDimensionTransformation | GetTransformationsQueryTransformationsBaseIdentityTransformation | GetTransformationsQueryTransformationsBaseMapAxisTransformation | GetTransformationsQueryTransformationsBaseRotationTransformation | GetTransformationsQueryTransformationsBaseScaleTransformation | GetTransformationsQueryTransformationsBaseSequenceTransformation | GetTransformationsQueryTransformationsBaseTranslationTransformation | GetTransformationsQueryTransformationsBaseUnmappableTransformation, Field(discriminator='typename')] | GetTransformationsQueryTransformationsBaseCatchAll, ...]
    'List transformations (the directed edges of the coordinate graph). Compose them client-side; the server never resolves a path to world, because the same dataset can sit in two scenes under two registrations'

    class Arguments(BaseModel):
        """Arguments for GetTransformations """
        filters: TransformationFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        """Meta class for GetTransformations """
        document = 'fragment Axis on Axis {\n  id\n  order\n  name\n  type\n  unit\n  longName\n  metricGroup\n  __typename\n}\n\nfragment CoordinateSystem on CoordinateSystem {\n  id\n  name\n  epoch\n  reference\n  referenceApp\n  axes {\n    ...Axis\n    __typename\n  }\n  __typename\n}\n\nfragment TransformationPart on TransformationPart {\n  kind\n  inputAxes\n  outputAxes\n  scale\n  translation\n  affine\n  field {\n    unit\n    min\n    max\n    values\n    spatial\n    dereference\n    field {\n      id\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment Transformation on Transformation {\n  id\n  kind\n  name\n  version\n  frameRelation\n  validity\n  selector {\n    axis\n    index\n    __typename\n  }\n  region {\n    annotation\n    mask\n    label\n    __typename\n  }\n  input {\n    ...CoordinateSystem\n    __typename\n  }\n  output {\n    ...CoordinateSystem\n    __typename\n  }\n  ... on ScaleTransformation {\n    scale\n  }\n  ... on TranslationTransformation {\n    translation\n  }\n  ... on AffineTransformation {\n    affine\n  }\n  ... on RotationTransformation {\n    affine\n  }\n  ... on MapAxisTransformation {\n    inputAxes\n    outputAxes\n  }\n  ... on SequenceTransformation {\n    steps {\n      kind\n      scale\n      translation\n      affine\n      reason\n    }\n  }\n  ... on ByDimensionTransformation {\n    inputAxes\n    outputAxes\n    parts {\n      ...TransformationPart\n    }\n  }\n  __typename\n}\n\nquery GetTransformations($filters: TransformationFilter, $pagination: OffsetPaginationInput) {\n  transformations(filters: $filters, pagination: $pagination) {\n    ...Transformation\n    __typename\n  }\n}'

class LineageManifestQuery(BaseModel):
    """ What an export of these roots would vouch for, and what keeps it from being exported."""
    lineage_manifest: LineageManifest = Field(alias='lineageManifest')
    'What an export of some roots would vouch for: every node below them for `down` hops and everything above them, each with its statement and digest, and why any of it cannot be exported yet (bytes not hashed, a digest not final). Nothing is signed or stored'

    class Arguments(BaseModel):
        """Arguments for LineageManifest """
        roots: list[LineageRootInput]
        down: int | None = Field(default=None)

    class Meta:
        """Meta class for LineageManifest """
        document = 'fragment LineageManifest on LineageManifest {\n  roots\n  exportable\n  nodes {\n    key\n    kind\n    name\n    depth\n    digest\n    statement\n    parents\n    problems\n    __typename\n  }\n  __typename\n}\n\nquery LineageManifest($roots: [LineageRootInput!]!, $down: Int) {\n  lineageManifest(roots: $roots, down: $down) {\n    ...LineageManifest\n    __typename\n  }\n}'

class LineageExportsQuery(BaseModel):
    """No documentation found for this operation."""
    lineage_exports: tuple[LineageExport, ...] = Field(alias='lineageExports')
    "The organization's signed lineage exports, newest first"

    class Arguments(BaseModel):
        """Arguments for LineageExports """
        pass

    class Meta:
        """Meta class for LineageExports """
        document = 'fragment LineageExport on LineageExport {\n  id\n  sequence\n  digest\n  previous\n  roots\n  nodeCount\n  keyid\n  envelope\n  keys\n  createdAt\n  __typename\n}\n\nquery LineageExports {\n  lineageExports {\n    ...LineageExport\n    __typename\n  }\n}'

class TrustedHubsQuery(BaseModel):
    """No documentation found for this operation."""
    trusted_hubs: tuple[TrustedHub, ...] = Field(alias='trustedHubs')
    'The hubs whose signed lineage this organization believes'

    class Arguments(BaseModel):
        """Arguments for TrustedHubs """
        pass

    class Meta:
        """Meta class for TrustedHubs """
        document = 'fragment TrustedHub on TrustedHub {\n  id\n  hub\n  name\n  keys\n  createdAt\n  __typename\n}\n\nquery TrustedHubs {\n  trustedHubs {\n    ...TrustedHub\n    __typename\n  }\n}'

class PlanImportQuery(BaseModel):
    """No documentation found for this operation."""
    plan_import: ImportPlan = Field(alias='planImport')
    "Check a signed lineage envelope against the organization's trusted hubs and say, node by node, what is held here already (by the digest of its bytes, never by name), what is new and what is only named. Refused unless a pinned key of the hub it speaks for signed it. Nothing is imported"

    class Arguments(BaseModel):
        """Arguments for PlanImport """
        envelope: Any

    class Meta:
        """Meta class for PlanImport """
        document = 'fragment TrustedHub on TrustedHub {\n  id\n  hub\n  name\n  keys\n  createdAt\n  __typename\n}\n\nfragment ImportPlan on ImportPlan {\n  hub {\n    ...TrustedHub\n    __typename\n  }\n  service\n  organization\n  signer\n  createdAt\n  digest\n  entries {\n    digest\n    state\n    kind\n    name\n    held\n    __typename\n  }\n  __typename\n}\n\nquery PlanImport($envelope: JSON!) {\n  planImport(envelope: $envelope) {\n    ...ImportPlan\n    __typename\n  }\n}'

class WatchFilesSubscriptionFiles(BaseModel):
    """No documentation"""
    typename: Literal['FileEvent'] = Field(alias='__typename', default='FileEvent', exclude=True)
    create: File | None = Field(default=None)
    delete: ID | None = Field(default=None)
    update: File | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class WatchFilesSubscription(BaseModel):
    """No documentation found for this operation."""
    files: WatchFilesSubscriptionFiles
    'Subscribe to real-time file updates'

    class Arguments(BaseModel):
        """Arguments for WatchFiles """
        folder: ID | None = Field(default=None)

    class Meta:
        """Meta class for WatchFiles """
        document = 'fragment BigFileStore on BigFileStore {\n  id\n  key\n  bucket\n  path\n  __typename\n}\n\nfragment File on File {\n  descriptors\n  id\n  name\n  store {\n    ...BigFileStore\n    __typename\n  }\n  __typename\n}\n\nsubscription WatchFiles($folder: ID) {\n  files(folder: $folder) {\n    create {\n      ...File\n      __typename\n    }\n    delete\n    update {\n      ...File\n      __typename\n    }\n    __typename\n  }\n}'
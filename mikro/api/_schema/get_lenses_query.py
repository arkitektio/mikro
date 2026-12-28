from collections.abc import Iterable
from datetime import datetime
from mikro.traits import Lensable
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .descriptor_constraint_input import DescriptorConstraintInput
from .enums import AnnotationLensRelation, ArrayDatasetSpec, LayerKind, LensKind, SparseDatasetSpec, TableDatasetSpec
from .fits_constraint_input import FitsConstraintInput
from .offset_pagination_input import OffsetPaginationInput
from .task_call_filter import TaskCallFilter

class LensFilter(_DeferredModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    created_before: datetime | None = Field(validation_alias=AliasChoices('created_before', 'createdBefore'), serialization_alias='createdBefore', default=None, description='Filter for items created before this datetime')
    created_after: datetime | None = Field(validation_alias=AliasChoices('created_after', 'createdAfter'), serialization_alias='createdAfter', default=None, description='Filter for items created after this datetime')
    owner: ID | None = Field(default=None, description="Filter by the creator's subject ID")
    created_through_task: str | None = Field(validation_alias=AliasChoices('created_through_task', 'createdThroughTask'), serialization_alias='createdThroughTask', default=None, description='Filter by the rekuest task id the item was created through')
    created_through: ID | None = Field(validation_alias=AliasChoices('created_through', 'createdThrough'), serialization_alias='createdThrough', default=None, description='Filter by the database ID of the task the item was created through (the `createdThrough { id }` field)')
    made_by: 'TaskCallFilter | None' = Field(validation_alias=AliasChoices('made_by', 'madeBy'), serialization_alias='madeBy', default=None, description='Filter by what was called to make the item: the action, and the args it ran with')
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
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, created_before: 'datetime | None'=None, created_after: 'datetime | None'=None, owner: 'IDCoercible | None'=None, created_through_task: 'str | None'=None, created_through: 'IDCoercible | None'=None, made_by: 'TaskCallFilter | None'=None, assigned_by: 'IDCoercible | None'=None, created_through_by: 'IDCoercible | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, and_: 'LensFilter | None'=None, or_: 'LensFilter | None'=None, not_: 'LensFilter | None'=None, distinct: 'bool | None'=None, requires: 'Iterable[DescriptorConstraintInput] | None'=None, fits: 'Iterable[FitsConstraintInput] | None'=None, kind: 'LensKind | None'=None, cropped: 'bool | None'=None, array_spec: 'Iterable[ArrayDatasetSpec] | None'=None, table_spec: 'Iterable[TableDatasetSpec] | None'=None, sparse_spec: 'Iterable[SparseDatasetSpec] | None'=None, dataset: 'IDCoercible | None'=None, measured_with: 'IDCoercible | None'=None, table_dataset: 'IDCoercible | None'=None, sparse_dataset: 'IDCoercible | None'=None, mesh_collection: 'IDCoercible | None'=None, network_collection: 'IDCoercible | None'=None, annotation_collection: 'IDCoercible | None'=None, fixture: 'IDCoercible | None'=None, sliced: 'bool | None'=None, not_derived: 'bool | None'=None, search: 'str | None'=None, placeable_in: 'LensPlaceableFilter | None'=None, judged: 'IDCoercible | None'=None, related_to: 'LensRelationInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensPlaceableFilter(_DeferredModel):
    """What a lens picker is asking for: a destination space, and optionally which sort of candidate. Structured rather than a bare space id because `derivedOnly` and `asLayer` are qualifications *of* the placeability question -- a lens is not derived or label-shaped in the abstract, it is those things on the way into a particular space"""
    space: ID = Field(description='The space to be placed into. A *space*, not a scene: every scene over one world offers the same candidates, so a scene-shaped argument would ask for more than the answer depends on. Pass `scene.worldCoordinateSystem.id` to ask it of a scene')
    derived_only: bool | None = Field(validation_alias=AliasChoices('derived_only', 'derivedOnly'), serialization_alias='derivedOnly', default=None, description="Keep only the lenses that *needed* a lineage tree to get here: the segmentations, deconvolutions and projections placed by an ancestor's registration. What the space registers directly is dropped, even when it is itself a derived dataset -- it does not need its lineage to be placeable. A narrowing of the candidate list and nothing more: every lens it keeps is one `createLayer` accepts, and every lens it drops is too")
    as_layer: LayerKind | None = Field(validation_alias=AliasChoices('as_layer', 'asLayer'), serialization_alias='asLayer', default=None, description='Keep only the lenses that could source a layer of this kind, named as `LayerKind` names it. The six array kinds require the lens to be drawable at all -- an x and a y axis of more than one pixel, the gate layer creation applies -- and three ask something further: `LABEL` a primary derivation declaring CATEGORIZED, `RGB` a channel axis with at least three positions to cut the components from, and `PHASOR` a MICROTIME or SPECTRUM axis. `RGB` is capacity only -- whether those three channels *are* red, green and blue is not a question any axis can answer, which is why RGB is never inferred. The five container kinds keep the lenses over the container the kind draws: `POINT` and `TRACK` a table with coordinate columns, `MESH` a mesh collection, `NETWORK` a network collection, `ANNOTATION` an annotation collection; a sparse lens answers `placeableIn` without `asLayer` only, since nothing draws a matrix. Note that *omitting* this applies no renderability gate, so `IMAGE` is a real narrowing rather than a no-op: the unqualified filter answers what is placeable, which is a spatial question, not what is drawable')

    @_signature_only
    def __init__(self, *, space: 'IDCoercible', derived_only: 'bool | None'=None, as_layer: 'LayerKind | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LensRelationInput(_DeferredModel):
    """The lenses related to an annotation"""
    annotation: ID | None = None
    relation: Annotated[AnnotationLensRelation | None, GraphQLDefault('OVERLAPS'), BeforeValidator(_not_null)] = None
    'Default: OVERLAPS'

    @_signature_only
    def __init__(self, *, annotation: 'IDCoercible | None'=None, relation: 'AnnotationLensRelation'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GetLensesQueryLensesBase(_DeferredModel):
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    kind: LensKind
    'What this lens selects over: an array by slices, or a table, a sparse dataset, a mesh, a network or an annotation collection by windows'
    model_config = ConfigDict(frozen=True)

class GetLensesQueryLensesBaseAnnotationLens(GetLensesQueryLensesBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class GetLensesQueryLensesBaseArrayLens(GetLensesQueryLensesBase, Lensable, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class GetLensesQueryLensesBaseFixtureLens(GetLensesQueryLensesBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class GetLensesQueryLensesBaseMeshLens(GetLensesQueryLensesBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class GetLensesQueryLensesBaseNetworkLens(GetLensesQueryLensesBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class GetLensesQueryLensesBaseSparseLens(GetLensesQueryLensesBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class GetLensesQueryLensesBaseTableLens(GetLensesQueryLensesBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class GetLensesQueryLensesBaseCatchAll(GetLensesQueryLensesBase, _DeferredModel):
    """Catch all class for GetLensesQueryLensesBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetLensesQuery(_DeferredModel):
    """ Lenses of every kind. Most have no name and are known by their container's, which
 is what `filters.search` matches too; `filters.sliced: true` keeps the ones that cut
 something out, which is what a list meant for people wants."""
    lenses: tuple[Annotated[GetLensesQueryLensesBaseAnnotationLens | GetLensesQueryLensesBaseArrayLens | GetLensesQueryLensesBaseFixtureLens | GetLensesQueryLensesBaseMeshLens | GetLensesQueryLensesBaseNetworkLens | GetLensesQueryLensesBaseSparseLens | GetLensesQueryLensesBaseTableLens, Field(discriminator='typename')] | GetLensesQueryLensesBaseCatchAll, ...]
    'List lenses: selections over array datasets (by slices) and over tables, sparse datasets, meshes, networks and annotation collections (by windows), a heterogeneous list of lens kinds'

    class Arguments(_DeferredModel):
        filters: LensFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = 'query GetLenses($filters: LensFilter, $pagination: OffsetPaginationInput) {\n  lenses(filters: $filters, pagination: $pagination) {\n    id\n    name\n    kind\n    __typename\n  }\n}'
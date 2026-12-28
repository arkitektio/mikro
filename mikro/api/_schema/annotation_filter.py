from collections.abc import Iterable
from datetime import datetime
from mikro.scalars import Corners
from mikro.traits import RangeInputTrait
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .coordinate_input import CoordinateInput
from .descriptor_constraint_input import DescriptorConstraintInput
from .enums import AnnotationKindChoices, AnnotationLensRelation, Origin
from .str_filter_lookup import StrFilterLookup

class AnnotationFilter(_DeferredModel):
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

class AnnotationRelationInput(_DeferredModel):
    """The annotations related to a lens"""
    lens: ID | None = None
    dataset: ID | None = None
    relation: Annotated[AnnotationLensRelation | None, GraphQLDefault('OVERLAPS'), BeforeValidator(_not_null)] = None
    'Default: OVERLAPS'

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible | None'=None, dataset: 'IDCoercible | None'=None, relation: 'AnnotationLensRelation'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class BoundingBoxInput(RangeInputTrait, _DeferredModel):
    """An axis-aligned box as a min and a max corner, in the coordinate order of the frame it is asked in"""
    min: tuple[float, ...]
    max: tuple[float, ...]

    @_signature_only
    def __init__(self, *, min: 'Iterable[float]', max: 'Iterable[float]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class JudgedAsInput(_DeferredModel):
    """A role a lens played for a shape, and optionally which lens and whose word"""
    role: str = Field(description='The role, as the app spells it: `traced_on`')
    lens: ID | None = Field(default=None, description='Only where this lens played it')
    app: str | None = Field(default=None, description="Only where this app said so (its identifier): two apps' same word need not mean the same")

    @_signature_only
    def __init__(self, *, role: 'str', lens: 'IDCoercible | None'=None, app: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
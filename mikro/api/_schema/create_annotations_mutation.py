from collections.abc import Iterable
from mikro.scalars import ThreeDVector
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .annotation import Annotation
from .annotation_source_input import AnnotationSourceInput
from .base import _signature_only
from .coordinate_input import CoordinateInput
from .documents import _fragment_Annotation, _fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_CoordinateSystem
from .enums import AnnotationKind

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

class CreateAnnotationsInput(BaseModel):
    """Input for drawing many annotations in one call. Provide exactly one of `collection` or `scene` (same semantics as createAnnotation); the transform chain and version resolve once for the whole batch"""
    collection: ID | None = None
    scene: ID | None = None
    annotations: tuple[AnnotationSpecInput, ...]

    @_signature_only
    def __init__(self, *, collection: 'IDCoercible | None'=None, scene: 'IDCoercible | None'=None, annotations: 'Iterable[AnnotationSpecInput]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateAnnotationsMutation(BaseModel):
    """No documentation found for this operation."""
    create_annotations: tuple[Annotation, ...] = Field(alias='createAnnotations')
    'Draw many annotations in one call, into a collection or onto a scene (exactly one of the two, same semantics as createAnnotation). The transform chain and version resolve once for the whole batch, and the rows insert in bulk'

    class Arguments(BaseModel):
        input: CreateAnnotationsInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_AnnotationCollectionRef, _fragment_CoordinateSystem, _fragment_Annotation, 'mutation CreateAnnotations($input: CreateAnnotationsInput!) {\n  createAnnotations(input: $input) {\n    ...Annotation\n    __typename\n  }\n}'))
AnnotationSpecInput.model_rebuild()
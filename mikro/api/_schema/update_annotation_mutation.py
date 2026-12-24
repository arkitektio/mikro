from collections.abc import Iterable
from mikro.scalars import ThreeDVector
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .annotation import Annotation
from .annotation_source_input import AnnotationSourceInput
from .base import _DeferredModel, _signature_only
from .coordinate_input import CoordinateInput
from .documents import _fragment_Annotation, _fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_CoordinateSystem
from .enums import AnnotationKind

class UpdateAnnotationInput(_DeferredModel):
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

class UpdateAnnotationMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_annotation: Annotation = Field(alias='updateAnnotation')
    'Edit an annotation: name, kind, vectors, pins or styling. New vectors re-derive the bounding box against the current transform chain'

    class Arguments(_DeferredModel):
        input: UpdateAnnotationInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_AnnotationCollectionRef, _fragment_CoordinateSystem, _fragment_Annotation, 'mutation UpdateAnnotation($input: UpdateAnnotationInput!) {\n  updateAnnotation(input: $input) {\n    ...Annotation\n    __typename\n  }\n}'))
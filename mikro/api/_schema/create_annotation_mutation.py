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

class CreateAnnotationInput(_DeferredModel):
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

class CreateAnnotationMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_annotation: Annotation = Field(alias='createAnnotation')
    "Draw an annotation into a collection, or onto a scene (exactly one of the two). Drawing on a scene finds its annotation collection or mints it on first use: a coordinate system copying the world's axes, an identity registration into the world, and one annotation layer. A shape a person drew passes `judgedFrom` (the lenses looked at, or empty); that needs `mikro_judge`"

    class Arguments(_DeferredModel):
        input: CreateAnnotationInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_AnnotationCollectionRef, _fragment_CoordinateSystem, _fragment_Annotation, 'mutation CreateAnnotation($input: CreateAnnotationInput!) {\n  createAnnotation(input: $input) {\n    ...Annotation\n    __typename\n  }\n}'))
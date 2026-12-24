from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .annotation_lens import AnnotationLens
from .base import _signature_only
from .documents import _fragment_AnnotationLens, _fragment_Window
from .window_input import WindowInput

class CreateAnnotationLensInput(BaseModel):
    """Input for the lens making a selection over an annotation collection, by windows in its drawing space"""
    annotation_collection: ID | None = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection', default=None, description='The annotation collection to select over. Exactly one of this and `lens`')
    lens: ID | None = Field(default=None, description="A lens over the annotation collection to select within, in place of the container: the windows then intersect with its own, and the result is the annotation collection's lens for what that keeps")
    windows: tuple['WindowInput', ...] | None = Field(default=None, description="Windows, one per axis to restrict, each keeping the positions whose value lies between its min and its max (an omitted side is open). Omit for everything: the annotation collection's whole lens, or the lens cut from")

    @_signature_only
    def __init__(self, *, annotation_collection: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, windows: 'Iterable[WindowInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateAnnotationLensMutation(BaseModel):
    """No documentation found for this operation."""
    create_annotation_lens: AnnotationLens = Field(alias='createAnnotationLens')
    "The lens keeping these windows of an annotation collection's drawing space: the one that exists, or a new one"

    class Arguments(BaseModel):
        input: CreateAnnotationLensInput

    class Meta:
        document = '\n\n'.join((_fragment_Window, _fragment_AnnotationLens, 'mutation CreateAnnotationLens($input: CreateAnnotationLensInput!) {\n  createAnnotationLens(input: $input) {\n    ...AnnotationLens\n    __typename\n  }\n}'))
CreateAnnotationLensInput.model_rebuild()
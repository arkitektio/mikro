from collections.abc import Iterable
from mikro.scalars import AxisName
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .annotation_collection import AnnotationCollection
from .axis_input import AxisInput
from .base import _signature_only
from .documents import _fragment_Annotation, _fragment_AnnotationCollection, _fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_CoordinateSystem
from .source_file_input import SourceFileInput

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

class CreateAnnotationCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    create_annotation_collection: AnnotationCollection = Field(alias='createAnnotationCollection')
    "Create an annotation collection explicitly, in a coordinate system of its own, optionally derived from the system the shapes are drawn over. The common path -- drawing on a scene -- goes through createAnnotation instead, which mints the scene's collection on first use"

    class Arguments(BaseModel):
        input: CreateAnnotationCollectionInput

    class Meta:
        document = '\n\n'.join((_fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_Annotation, _fragment_CoordinateSystem, _fragment_AnnotationCollection, 'mutation CreateAnnotationCollection($input: CreateAnnotationCollectionInput!) {\n  createAnnotationCollection(input: $input) {\n    ...AnnotationCollection\n    __typename\n  }\n}'))
CreateAnnotationCollectionInput.model_rebuild()
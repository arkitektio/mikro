from pydantic import Field
from .annotation import Annotation
from .annotation_filter import AnnotationFilter
from .base import _DeferredModel
from .documents import _fragment_Annotation, _fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_CoordinateSystem
from .offset_pagination_input import OffsetPaginationInput

class GetAnnotationsQuery(_DeferredModel):
    """No documentation found for this operation."""
    annotations: tuple[Annotation, ...]
    "List annotations (human-drawn shapes, each in its collection's coordinate system)"

    class Arguments(_DeferredModel):
        filters: AnnotationFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_AnnotationCollectionRef, _fragment_CoordinateSystem, _fragment_Annotation, 'query GetAnnotations($filters: AnnotationFilter, $pagination: OffsetPaginationInput) {\n  annotations(filters: $filters, pagination: $pagination) {\n    ...Annotation\n    __typename\n  }\n}'))
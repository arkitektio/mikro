from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .annotation import Annotation
from .annotation_filter import AnnotationFilter
from .base import _DeferredModel
from .documents import _fragment_Annotation, _fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_CoordinateSystem, _fragment_LensPlacement
from .lens_placement import LensPlacement

class GetPlacedAnnotationsQueryAnnotations(Annotation, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    placement_on: LensPlacement | None = Field(default=None, alias='placementOn')
    "Where this annotation's vertices land on a lens: the route from its drawing space into the lens' space, composed. The one destination a client names, so the server can answer it -- what every app placing a traced path on an image used to walk itself. Null when the two never meet"
    model_config = ConfigDict(frozen=True)

class GetPlacedAnnotationsQuery(_DeferredModel):
    """ Listed and placed in one request, so the server builds the world's graph once."""
    annotations: tuple[GetPlacedAnnotationsQueryAnnotations, ...]
    "List annotations (human-drawn shapes, each in its collection's coordinate system)"

    class Arguments(_DeferredModel):
        lens: ID
        filters: AnnotationFilter | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_AnnotationCollectionRef, _fragment_CoordinateSystem, _fragment_Annotation, _fragment_LensPlacement, 'query GetPlacedAnnotations($lens: ID!, $filters: AnnotationFilter) {\n  annotations(filters: $filters) {\n    ...Annotation\n    placementOn(lens: $lens) {\n      ...LensPlacement\n      __typename\n    }\n    __typename\n  }\n}'))
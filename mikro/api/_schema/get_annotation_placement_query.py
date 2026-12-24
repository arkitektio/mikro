from mikro.traits import AnnotationTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_LensPlacement
from .lens_placement import LensPlacement

class GetAnnotationPlacementQueryAnnotation(AnnotationTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotation']] = '@mikro/annotation'
    typename: Literal['Annotation'] = Field(alias='__typename', default='Annotation', exclude=True)
    placement_on: LensPlacement | None = Field(default=None, alias='placementOn')
    "Where this annotation's vertices land on a lens: the route from its drawing space into the lens' space, composed. The one destination a client names, so the server can answer it -- what every app placing a traced path on an image used to walk itself. Null when the two never meet"
    model_config = ConfigDict(frozen=True)

class GetAnnotationPlacementQuery(_DeferredModel):
    """No documentation found for this operation."""
    annotation: GetAnnotationPlacementQueryAnnotation
    'Get a single annotation by ID (or by the UUID that was its ID before shapes got integer ids)'

    class Arguments(_DeferredModel):
        annotation: ID
        lens: ID

    class Meta:
        document = '\n\n'.join((_fragment_LensPlacement, 'query GetAnnotationPlacement($annotation: ID!, $lens: ID!) {\n  annotation(id: $annotation) {\n    placementOn(lens: $lens) {\n      ...LensPlacement\n      __typename\n    }\n    __typename\n  }\n}'))
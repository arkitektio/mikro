from pydantic import BaseModel
from rath.scalars import ID
from .annotation import Annotation
from .documents import _fragment_Annotation, _fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_CoordinateSystem

class GetAnnotationQuery(BaseModel):
    """No documentation found for this operation."""
    annotation: Annotation
    'Get a single annotation by ID (or by the UUID that was its ID before shapes got integer ids)'

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_AnnotationCollectionRef, _fragment_CoordinateSystem, _fragment_Annotation, 'query GetAnnotation($id: ID!) {\n  annotation(id: $id) {\n    ...Annotation\n    __typename\n  }\n}'))
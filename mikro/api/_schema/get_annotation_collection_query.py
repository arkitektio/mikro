from pydantic import BaseModel, Field
from rath.scalars import ID
from .annotation_collection import AnnotationCollection
from .documents import _fragment_Annotation, _fragment_AnnotationCollection, _fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_CoordinateSystem

class GetAnnotationCollectionQuery(BaseModel):
    """No documentation found for this operation."""
    annotation_collection: AnnotationCollection = Field(alias='annotationCollection')
    'Get a single annotation collection by ID'

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_Annotation, _fragment_CoordinateSystem, _fragment_AnnotationCollection, 'query GetAnnotationCollection($id: ID!) {\n  annotationCollection(id: $id) {\n    ...AnnotationCollection\n    __typename\n  }\n}'))
from pydantic import BaseModel, Field
from rath.scalars import ID
from .documents import _fragment_KindFeature, _fragment_KindShape
from .kind_shape import KindShape

class KindShapeQuery(BaseModel):
    """No documentation found for this operation."""
    entity_kind: KindShape = Field(alias='entityKind')
    'Get a kind by ID'

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_KindFeature, _fragment_KindShape, 'query KindShape($id: ID!) {\n  entityKind(id: $id) {\n    ...KindShape\n    __typename\n  }\n}'))
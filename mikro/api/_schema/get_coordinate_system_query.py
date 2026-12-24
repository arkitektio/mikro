from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Axis, _fragment_CoordinateSystem

class GetCoordinateSystemQuery(_DeferredModel):
    """No documentation found for this operation."""
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    'Get a single coordinate system by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, 'query GetCoordinateSystem($id: ID!) {\n  coordinateSystem(id: $id) {\n    ...CoordinateSystem\n    __typename\n  }\n}'))
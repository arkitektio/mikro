from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Fixture, _fragment_FixtureLens, _fragment_KulisseStore, _fragment_Transformation, _fragment_TransformationPart, _fragment_Window
from .fixture import Fixture

class GetFixtureQuery(_DeferredModel):
    """No documentation found for this operation."""
    fixture: Fixture
    'Get a single fixture by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_Window, _fragment_CoordinateSystem, _fragment_FixtureLens, _fragment_KulisseStore, _fragment_Transformation, _fragment_Fixture, 'query GetFixture($id: ID!) {\n  fixture(id: $id) {\n    ...Fixture\n    __typename\n  }\n}'))
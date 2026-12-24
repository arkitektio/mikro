from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Grid, _fragment_GridLayer
from .grid import Grid

class GetGridQuery(_DeferredModel):
    """No documentation found for this operation."""
    grid: Grid
    'Get a single grid by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_GridLayer, _fragment_Grid, 'query GetGrid($id: ID!) {\n  grid(id: $id) {\n    ...Grid\n    __typename\n  }\n}'))
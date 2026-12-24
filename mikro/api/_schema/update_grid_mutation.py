from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Grid, _fragment_GridLayer
from .grid import Grid

class UpdateGridInput(_DeferredModel):
    """Input for renaming or re-describing a grid. Its world is not editable: a grid over another space is another grid"""
    id: ID
    name: str | None = None
    description: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateGridMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_grid: Grid = Field(alias='updateGrid')
    'Rename or re-describe a grid. Its world is fixed'

    class Arguments(_DeferredModel):
        input: UpdateGridInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_GridLayer, _fragment_Grid, 'mutation UpdateGrid($input: UpdateGridInput!) {\n  updateGrid(input: $input) {\n    ...Grid\n    __typename\n  }\n}'))
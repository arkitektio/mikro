from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Grid, _fragment_GridLayer
from .grid import Grid

class UpdateGridInput(BaseModel):
    """Input for renaming or re-describing a grid. Its world is not editable: a grid over another space is another grid"""
    id: ID
    name: str | None = None
    description: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateGridMutation(BaseModel):
    """No documentation found for this operation."""
    update_grid: Grid = Field(alias='updateGrid')
    'Rename or re-describe a grid. Its world is fixed'

    class Arguments(BaseModel):
        input: UpdateGridInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_GridLayer, _fragment_Grid, 'mutation UpdateGrid($input: UpdateGridInput!) {\n  updateGrid(input: $input) {\n    ...Grid\n    __typename\n  }\n}'))
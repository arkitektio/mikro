from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Grid, _fragment_GridLayer
from .grid import Grid

class CreateGridInput(_DeferredModel):
    """Input for creating a grid over an existing space whose one or two enumerating axes (INDEX, CHANNEL, CATEGORY) are its rows and columns -- a sparse dataset's own space, a long-form table's. Adopted as it is, never minted. It starts with no layers"""
    name: str
    coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem')
    description: str | None = None

    @_signature_only
    def __init__(self, *, name: 'str', coordinate_system: 'IDCoercible', description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateGridMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_grid: Grid = Field(alias='createGrid')
    "Create a grid over an existing space whose one or two enumerating axes (INDEX, CHANNEL, CATEGORY) are its rows and columns: members in order, a value as each cell's colour"

    class Arguments(_DeferredModel):
        input: CreateGridInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_GridLayer, _fragment_Grid, 'mutation CreateGrid($input: CreateGridInput!) {\n  createGrid(input: $input) {\n    ...Grid\n    __typename\n  }\n}'))
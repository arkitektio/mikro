from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_GridLayer
from .enums import ColorMap
from .grid_layer_cells_grid_layer import GridLayerCellsGridLayer

class CreateCellsGridLayerInput(_DeferredModel):
    """Input for drawing a table's rows in a grid: each row a cell at its position along the grid's axes -- the table's frame -- coloured by the value of `valueColumn`"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    colormap: ColorMap | None = None
    min: float | None = None
    max: float | None = None
    grid: ID
    lens: ID
    value_column: str | None = Field(validation_alias=AliasChoices('value_column', 'valueColumn'), serialization_alias='valueColumn', default=None)

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, colormap: 'ColorMap | None'=None, min: 'float | None'=None, max: 'float | None'=None, grid: 'IDCoercible', lens: 'IDCoercible', value_column: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateCellsGridLayerMutation(_DeferredModel):
    """ A table's rows, one cell each, coloured by a numeric column."""
    create_cells_grid_layer: GridLayerCellsGridLayer = Field(alias='createCellsGridLayer')
    "Draw a table's rows in a grid: one cell per row at its position along the grid's axes, coloured by a numeric column -- a long-form table's mean per cell and channel"

    class Arguments(_DeferredModel):
        input: CreateCellsGridLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_GridLayer, 'mutation CreateCellsGridLayer($input: CreateCellsGridLayerInput!) {\n  createCellsGridLayer(input: $input) {\n    ...GridLayer\n    __typename\n  }\n}'))
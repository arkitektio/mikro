from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_GridLayer
from .enums import ColorMap
from .grid_layer_heatmap_grid_layer import GridLayerHeatmapGridLayer

class CreateHeatmapGridLayerInput(_DeferredModel):
    """Input for drawing an array or a sparse matrix in a grid: its lens leaves free exactly the grid's axes, placed in its world, and each position is a cell coloured by the value there"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    colormap: ColorMap | None = None
    min: float | None = None
    max: float | None = None
    grid: ID
    lens: ID

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, colormap: 'ColorMap | None'=None, min: 'float | None'=None, max: 'float | None'=None, grid: 'IDCoercible', lens: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateHeatmapGridLayerMutation(_DeferredModel):
    """ An array or a sparse matrix, one cell per position: genes against cells."""
    create_heatmap_grid_layer: GridLayerHeatmapGridLayer = Field(alias='createHeatmapGridLayer')
    "Draw an array or a sparse matrix in a grid: one cell per position along the grid's axes, coloured by the value there -- genes against cells"

    class Arguments(_DeferredModel):
        input: CreateHeatmapGridLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_GridLayer, 'mutation CreateHeatmapGridLayer($input: CreateHeatmapGridLayerInput!) {\n  createHeatmapGridLayer(input: $input) {\n    ...GridLayer\n    __typename\n  }\n}'))
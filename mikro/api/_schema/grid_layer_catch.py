from pydantic import Field
from rath.scalars import ID
from .enums import ColorMap, GridLayerKind, PlacementState
from .grid_layer_as_affine import GridLayerAsAffine
from .grid_layer_base import GridLayerBase
from .grid_layer_grid import GridLayerGrid

class GridLayerCatch(GridLayerBase):
    """Catch all class for GridLayerBase"""
    typename: str = Field(alias='__typename', exclude=True)
    "A layer drawn in a grid: a lens placed in the grid's world, covering its rows and columns, each cell coloured by a value. It carries view state only; where its data sits (`asAffine`, `placement`) is derived from the graph on read. The concrete kind says what it reads: HeatmapGridLayer an array or a sparse matrix, CellsGridLayer a table's rows"
    id: ID
    kind: GridLayerKind
    name: str | None = Field(default=None)
    grid: GridLayerGrid
    visible: bool
    order: int
    opacity: float
    colormap: ColorMap
    'How a value becomes a colour'
    min: float | None = Field(default=None)
    'The value drawn at the bottom of the colormap. Null lets the viewer choose'
    max: float | None = Field(default=None)
    'The value drawn at the top of the colormap. Null lets the viewer choose'
    placement: PlacementState
    "Whether this layer has a place in its grid's world, and if not, why not. Derived, never stored"
    as_affine: GridLayerAsAffine | None = Field(default=None, alias='asAffine')
    "This layer's placement composed into one affine map from its lens' space onto the grid's world: which of its positions is which row and column. Derived on read. Null when the layer is no longer placed"
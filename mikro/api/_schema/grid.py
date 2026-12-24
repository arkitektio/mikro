from mikro.traits import GridTrait, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Any, ClassVar, Literal
from .axis import Axis
from .base import _DeferredModel
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Grid, _fragment_GridLayer
from .grid_layer_catch import GridLayerCatch
from .grid_layer_cells_grid_layer import GridLayerCellsGridLayer
from .grid_layer_heatmap_grid_layer import GridLayerHeatmapGridLayer

class GridGridLayersBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class GridGridLayersBaseCellsGridLayer(GridLayerCellsGridLayer, GridGridLayersBase, _DeferredModel):
    typename: Literal['CellsGridLayer'] = Field(alias='__typename', default='CellsGridLayer', exclude=True)

class GridGridLayersBaseHeatmapGridLayer(GridLayerHeatmapGridLayer, GridGridLayersBase, _DeferredModel):
    typename: Literal['HeatmapGridLayer'] = Field(alias='__typename', default='HeatmapGridLayer', exclude=True)

class GridGridLayersBaseCatchAll(GridLayerCatch, GridGridLayersBase, _DeferredModel):
    """Catch all class for GridGridLayersBase"""
    typename: str = Field(alias='__typename', exclude=True)

class Grid(GridTrait, MikroFetchable, _DeferredModel):
    """A composition that shows **which**: its rows and columns are the members of its world's one or two enumerating axes (INDEX, CHANNEL, CATEGORY), in order and with no distance between them, and a value is drawn as a cell's colour. Beside a scene, which shows *where* (screen axes a place), and a chart, which shows *how much* (values as position): row 3 of a grid comes after row 2, it is not one unit from it. Examples: a sparse matrix of genes against cells as a heatmap; a long-form table's mean per cell and channel; a plate's wells. It adopts its world -- the space whose members it lays out -- names data through lenses and owns none of it"""
    __identifier__: ClassVar[Literal['@mikro/grid']] = '@mikro/grid'
    typename: Literal['Grid'] = Field(alias='__typename', default='Grid', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    description: str | None = Field(default=None)
    row_axis: Axis = Field(alias='rowAxis')
    "The axis whose members are the rows: the world's first axis"
    column_axis: Axis | None = Field(default=None, alias='columnAxis')
    "The axis whose members are the columns: the world's second axis. Null for a grid of one axis, a single column of rows"
    world_coordinate_system: CoordinateSystem = Field(alias='worldCoordinateSystem')
    'The space whose members this grid lays out: one or two enumerating axes, rows then columns. Never owned by the grid: several compositions can share it, and deleting a grid never deletes it'
    grid_layers: tuple[Annotated[GridGridLayersBaseCellsGridLayer | GridGridLayersBaseHeatmapGridLayer, Field(discriminator='typename')] | GridGridLayersBaseCatchAll, ...] = Field(alias='gridLayers')
    'The layers drawn in this grid, back to front (a heterogeneous list of layer kinds)'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_GridLayer, _fragment_Grid))
        name = 'Grid'
        type = 'Grid'
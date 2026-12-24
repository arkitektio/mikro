from kanne.scalars import Unit
from mikro.traits import HasParquestStoreTrait, TableDatasetLensTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .grid_layer_base import GridLayerBase

class GridLayerCellsLensWindows(_DeferredModel):
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class GridLayerCellsLens(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    windows: tuple[GridLayerCellsLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class GridLayerCellsTable(HasParquestStoreTrait, TableDatasetLensTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tabledataset']] = '@mikro/tabledataset'
    typename: Literal['TableDataset'] = Field(alias='__typename', default='TableDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class GridLayerCellsGridLayer(GridLayerBase, _DeferredModel):
    """A layer that draws a table's rows as cells: each row at its position along the grid's axes (the table's frame), coloured by the value of `valueColumn`. Example: a long-form `(cell, c, mean)` table, cells against channels coloured by `mean`; a plate's `(row, column)` wells coloured by a readout"""
    typename: Literal['CellsGridLayer'] = Field(alias='__typename', default='CellsGridLayer', exclude=True)
    cells_lens: GridLayerCellsLens = Field(alias='cellsLens')
    'The table lens whose rows are drawn: the rows its windows keep'
    cells_table: GridLayerCellsTable = Field(alias='cellsTable')
    'The table dataset whose rows are drawn: the container of the lens'
    value_column: str = Field(alias='valueColumn')
    "The numeric column whose value colours each row's cell"
    value_unit: Unit | None = Field(default=None, alias='valueUnit')
    'The unit of `valueColumn`, as the table declares it. Null when the column declares none'
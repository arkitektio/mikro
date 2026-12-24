from pydantic import Field
from typing import Literal
from .base import _DeferredModel
from .enums import ColorMap
from .layer_base import LayerBase
from .layer_table_dataset import LayerTableDataset
from .layer_table_lens import LayerTableLens

class LayerTrackLayer(LayerBase, _DeferredModel):
    """A layer that renders trajectories (e.g. particle/cell tracks) from a table dataset, grouped by its TRACK_ID column."""
    typename: Literal['TrackLayer'] = Field(alias='__typename', default='TrackLayer', exclude=True)
    table_lens: LayerTableLens = Field(alias='tableLens')
    "The table lens this layer draws through: the rows its windows keep, in the table's own space"
    table_dataset: LayerTableDataset = Field(alias='tableDataset')
    'The table dataset the tracks are drawn from: the container of the lens. Its coordinate and TRACK_ID columns provide the trajectories -- the column fields below are derived from its schema, never stored per layer'
    color_by_column: str | None = Field(default=None, alias='colorByColumn')
    line_width: float | None = Field(default=None, alias='lineWidth')
    colormap: ColorMap | None = Field(default=None)
    track_id_column: str | None = Field(default=None, alias='trackIdColumn')
    "The dataset's TRACK_ID column, which groups rows into tracks"
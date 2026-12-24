from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .enums import ColorMap, ColorSourceKind
from .layer_base import LayerBase
from .layer_table_dataset import LayerTableDataset
from .layer_table_lens import LayerTableLens

class LayerPointColorBysJoinPath(_DeferredModel):
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerPointColorBys(_DeferredModel):
    typename: Literal['LabelColorBy'] = Field(alias='__typename', default='LabelColorBy', exclude=True)
    kind: ColorSourceKind
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    lens: ID | None = Field(default=None)
    join_path: tuple[LayerPointColorBysJoinPath, ...] = Field(alias='joinPath')
    colormap: ColorMap | None = Field(default=None)
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerPointFilterBysJoinPath(_DeferredModel):
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerPointFilterBys(_DeferredModel):
    typename: Literal['LabelFilterBy'] = Field(alias='__typename', default='LabelFilterBy', exclude=True)
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    join_path: tuple[LayerPointFilterBysJoinPath, ...] = Field(alias='joinPath')
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    values: tuple[str, ...] | None = Field(default=None)
    exclude: bool
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerPointLayer(LayerBase, _DeferredModel):
    """A layer that renders a point cloud (e.g. SMLM localisations, centroids) from a table dataset."""
    typename: Literal['PointLayer'] = Field(alias='__typename', default='PointLayer', exclude=True)
    table_lens: LayerTableLens = Field(alias='tableLens')
    "The table lens this layer draws through: the rows its windows keep, in the table's own space"
    table_dataset: LayerTableDataset = Field(alias='tableDataset')
    'The table dataset the points are drawn from: the container of the lens. Its declared coordinate columns provide the coordinates and its own system provides the placement -- the column fields below are derived from its schema, never stored per layer'
    point_size: float | None = Field(default=None, alias='pointSize')
    colormap: ColorMap | None = Field(default=None)
    active_color_by: int | None = Field(default=None, alias='activeColorBy')
    'Which entry of `colorBys` is drawn, as an index into it. Null means every point takes the flat colour -- the distinction between a position and a measurement drawn at one'
    point_color_bys: tuple[LayerPointColorBys, ...] = Field(alias='pointColorBys')
    "The colourings this layer offers, in the order a picker should show them. Each names a column of a table this layer's ids key into, or one slice of a sparse matrix they index, already checked to be reachable. Empty means there is nothing to pick"
    active_filter_bys: tuple[int, ...] = Field(alias='activeFilterBys')
    'Which entries of `filterBys` are applied, as indices into it. They combine with AND: a point is drawn when every active rule keeps it. Empty applies none of them, so everything draws'
    point_filter_bys: tuple[LayerPointFilterBys, ...] = Field(alias='pointFilterBys')
    "The filters this layer offers, in the order a picker should show them. Each keeps or drops points by a column of a table this layer's ids key into. Empty means nothing is offered and every point draws"
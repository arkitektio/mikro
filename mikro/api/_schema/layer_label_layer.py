from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .enums import ColorMap, ColorSourceKind, PlacementState, PlacementValidity
from .layer_base import LayerBase
from .layer_lens import LayerLens

class LayerLabelRenderColorBysJoinPath(BaseModel):
    """One hop of a join path: the column whose values identify rows of the next table. The target is not named here -- the next step names it, and which of its columns holds row identity is already declared on it"""
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerLabelRenderColorBys(BaseModel):
    """One entry of a label layer's colour picker: colour the mask's objects by a column of the table its FIELD edge keys into, instead of by hashing their id. The table is named, never the join: which of its columns holds row identity is already declared there, and the edge that makes the lookup possible is already in the coordinate graph"""
    typename: Literal['LabelColorBy'] = Field(alias='__typename', default='LabelColorBy', exclude=True)
    kind: ColorSourceKind
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    lens: ID | None = Field(default=None)
    join_path: tuple[LayerLabelRenderColorBysJoinPath, ...] = Field(alias='joinPath')
    colormap: ColorMap | None = Field(default=None)
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerLabelRenderFilterBysJoinPath(BaseModel):
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerLabelRenderFilterBys(BaseModel):
    """One entry of a label layer's filter picker: draw only the objects whose row in the keyed table satisfies this rule. The sibling of `LabelColorBy` over the same FIELD edge -- same table, same column check -- deciding whether an object is drawn rather than what colour it takes"""
    typename: Literal['LabelFilterBy'] = Field(alias='__typename', default='LabelFilterBy', exclude=True)
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    join_path: tuple[LayerLabelRenderFilterBysJoinPath, ...] = Field(alias='joinPath')
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    values: tuple[str, ...] | None = Field(default=None)
    exclude: bool
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerLabelRender(BaseModel):
    """How a label layer's discrete object ids become color. Not a transfer function and not a node graph: a label map has one source, no compositing tree, and none of an intensity image's vocabulary -- contrast limits, gamma and colormaps are all meaningless over ids"""
    typename: Literal['LabelRender'] = Field(alias='__typename', default='LabelRender', exclude=True)
    seed: int
    background: int
    opacity: float | None = Field(default=None)
    contour: bool
    contour_width: float | None = Field(default=None, alias='contourWidth')
    selected: tuple[int, ...]
    selection_color: tuple[int, ...] | None = Field(default=None, alias='selectionColor')
    show_unselected: bool = Field(alias='showUnselected')
    color_bys: tuple[LayerLabelRenderColorBys, ...] = Field(alias='colorBys')
    active_color_by: int | None = Field(default=None, alias='activeColorBy')
    filter_bys: tuple[LayerLabelRenderFilterBys, ...] = Field(alias='filterBys')
    active_filter_bys: tuple[int, ...] = Field(alias='activeFilterBys')
    model_config = ConfigDict(frozen=True)

class LayerLabelLayer(LayerBase, BaseModel):
    """A layer that renders array (lens) data whose values are discrete object ids -- a segmentation or an instance map. It shares the image layer's source and the same coordinate-graph placement, and none of its render settings: contrast limits, gamma, colormaps and intensity projections are all meaningless over ids."""
    typename: Literal['LabelLayer'] = Field(alias='__typename', default='LabelLayer', exclude=True)
    lens: LayerLens
    "The array lens this layer draws through: the selection, and the space the data is placed from. Read through the layer's own prefetch rather than the optimizer's, which cannot follow a polymorphic foreign key to the kind"
    label_render: LayerLabelRender | None = Field(default=None, alias='labelRender')
    "How this layer's object ids become color: the hashing, the transparent background id, contour-or-fill, the selection, and any `colorBy`"
    placement: PlacementState
    "Whether this layer has a place in its scene's world, and if not, why not. A null `pathToWorld` means three different things -- nobody has registered this data yet, its geometry did not survive the operation that produced it and it can never be placed, or it is registered per index and you have not said which index -- and a client should not have to guess which. UNREGISTERED is a gap to close; UNMAPPABLE is a fact to badge; CONDITIONAL is a placement to ask again for with `at`. Pass the same `at` you would pass `pathToWorld` to be told about that coordinate. Derived, never stored"
    placement_validity: PlacementValidity = Field(alias='placementValidity')
    "How much this layer's placement is actually known: the weakest edge on its path to world. UNKNOWN while the path rests on an edge a client marked as guessed, and when there is no path at all; MANUAL once someone authored the registration; VALIDATED once it was checked, and by construction when the path is empty -- data in its own space is placed exactly. A layer placed per index reports one of its scoped routes rather than UNKNOWN; pass `at` for that coordinate's exact answer. Derived, never stored -- and distinct from a single edge's `validity`: this is the minimum over the whole path"
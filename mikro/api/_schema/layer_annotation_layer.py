from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .enums import ColorMap, ColorSourceKind
from .layer_base import LayerBase

class LayerAnnotationColorBysJoinPath(_DeferredModel):
    """One hop of a join path: the column whose values identify rows of the next table. The target is not named here -- the next step names it, and which of its columns holds row identity is already declared on it"""
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerAnnotationColorBys(_DeferredModel):
    """One entry of a label layer's colour picker: colour the mask's objects by a column of the table its FIELD edge keys into, instead of by hashing their id. The table is named, never the join: which of its columns holds row identity is already declared there, and the edge that makes the lookup possible is already in the coordinate graph"""
    typename: Literal['LabelColorBy'] = Field(alias='__typename', default='LabelColorBy', exclude=True)
    kind: ColorSourceKind
    table: ID | None = Field(default=None)
    column: str | None = Field(default=None)
    lens: ID | None = Field(default=None)
    join_path: tuple[LayerAnnotationColorBysJoinPath, ...] = Field(alias='joinPath')
    colormap: ColorMap | None = Field(default=None)
    min: float | None = Field(default=None)
    max: float | None = Field(default=None)
    label: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerAnnotationLayer(LayerBase, _DeferredModel):
    """A layer that renders an annotation collection's drawn shapes (polygons, boxes, ellipses, lines, paths) in a scene. One layer per collection: per-shape styling lives on the annotations themselves."""
    typename: Literal['AnnotationLayer'] = Field(alias='__typename', default='AnnotationLayer', exclude=True)
    active_color_by: int | None = Field(default=None, alias='activeColorBy')
    'Which entry of `colorBys` is drawn, as an index into it. Null draws each shape in its own stroke and fill'
    annotation_color_bys: tuple[LayerAnnotationColorBys, ...] = Field(alias='annotationColorBys')
    'The colourings this layer offers, in the order a picker should show them. Each names a column of a table keyed by this collection: a shape takes the value of the row its `index` keys. Empty means there is nothing to pick'
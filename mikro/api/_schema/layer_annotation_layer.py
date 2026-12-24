from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .enums import ColorMap, ColorSourceKind
from .layer_base import LayerBase

class LayerAnnotationColorBysJoinPath(BaseModel):
    typename: Literal['JoinStep'] = Field(alias='__typename', default='JoinStep', exclude=True)
    table: ID
    column: str
    model_config = ConfigDict(frozen=True)

class LayerAnnotationColorBys(BaseModel):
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

class LayerAnnotationLayer(LayerBase, BaseModel):
    """A layer that renders an annotation collection's drawn shapes (polygons, boxes, ellipses, lines, paths) in a scene. One layer per collection: per-shape styling lives on the annotations themselves."""
    typename: Literal['AnnotationLayer'] = Field(alias='__typename', default='AnnotationLayer', exclude=True)
    active_color_by: int | None = Field(default=None, alias='activeColorBy')
    'Which entry of `colorBys` is drawn, as an index into it. Null draws each shape in its own stroke and fill'
    annotation_color_bys: tuple[LayerAnnotationColorBys, ...] = Field(alias='annotationColorBys')
    'The colourings this layer offers, in the order a picker should show them. Each names a column of a table keyed by this collection: a shape takes the value of the row its `index` keys. Empty means there is nothing to pick'
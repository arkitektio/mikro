from pydantic import Field
from rath.scalars import ID
from .enums import LayerKind
from .layer_base import LayerBase
from .layer_scene import LayerScene

class LayerCatch(LayerBase):
    """Catch all class for LayerBase"""
    typename: str = Field(alias='__typename', exclude=True)
    "A layer placed in a scene and alpha-blended over the layers below it. It carries view state only: a spatial fact is a coordinate system or a transformation edge, never a field here, and every spatial question a layer answers -- `pathToWorld`, `placement`, `placementValidity`, `placementInvariance` -- is derived from the graph on read and stored nowhere, so refining one edge updates every layer that looks through it. Which columns hold a point layer's coordinates is likewise the table dataset's declaration, not a per-layer copy. The concrete kind carries its own data source and render settings: IntensityLayer, RgbLayer, PhasorLayer and LabelLayer each state a recipe of fixed shape as fields, ImageLayer carries a composable render graph for the layers that genuinely composite, and AnnotationLayer, PointLayer, TrackLayer, MeshLayer and NetworkLayer draw through a lens over a collection or a table -- every layer, of every kind, draws through a lens of its source's kind."
    id: ID
    kind: LayerKind
    name: str | None = Field(default=None)
    scene: LayerScene
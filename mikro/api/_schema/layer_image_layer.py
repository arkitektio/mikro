from pydantic import Field
from typing import Literal
from .base import _DeferredModel
from .layer_base import LayerBase
from .layer_lens import LayerLens

class LayerImageLayer(LayerBase, _DeferredModel):
    """The general image layer: array (lens) data rendered through a composable render graph. The kind for a layer that actually **composites** -- several channels blended together, a hand-authored transfer curve, a solid tint, per-channel opacity. When the recipe's shape is fixed instead, one of IntensityLayer, RgbLayer or PhasorLayer says so directly and carries its settings as fields, which is why those are not this type with a flag. Its rendering is described entirely by the render graph; its placement, entirely by the coordinate graph."""
    typename: Literal['ImageLayer'] = Field(alias='__typename', default='ImageLayer', exclude=True)
    lens: LayerLens
    "The array lens this layer draws through: the selection, and the space the data is placed from. Read through the layer's own prefetch rather than the optimizer's, which cannot follow a polymorphic foreign key to the kind"
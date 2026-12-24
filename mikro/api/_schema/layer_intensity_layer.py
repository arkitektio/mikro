from pydantic import Field
from typing import Literal
from .base import _DeferredModel
from .enums import ColorMap, ProjectionMode
from .layer_base import LayerBase
from .layer_lens import LayerLens

class LayerIntensityLayer(LayerBase, _DeferredModel):
    """A single-channel lens through one colormap -- or one solid tint -- with contrast limits and gamma, optionally projected over z. Which channel is drawn is the lens' selection, not a field here. The fluorescence workhorse, and the layer a renderer can take straight to a single-channel texture and a LUT without walking a tree. Its settings are fields rather than a render graph because there is nothing here to composite: the graph form of this was a blend node with a single child, and additively blending one thing is that thing. Anything that *would* need the tree -- a second channel, an authored transfer curve, per-channel opacity -- is an ImageLayer. A tint is not among them: it names the hue one ramp ends at, which is what `colormap` does, so it is a field here rather than a reason to author a graph."""
    typename: Literal['IntensityLayer'] = Field(alias='__typename', default='IntensityLayer', exclude=True)
    lens: LayerLens
    "The array lens this layer draws through: the selection, and the space the data is placed from. Read through the layer's own prefetch rather than the optimizer's, which cannot follow a polymorphic foreign key to the kind"
    intensity_colormap: ColorMap = Field(alias='intensityColormap')
    color: tuple[int, ...] | None = Field(default=None)
    clim_min: float | None = Field(default=None, alias='climMin')
    clim_max: float | None = Field(default=None, alias='climMax')
    gamma: float | None = Field(default=None)
    projection_mode: ProjectionMode | None = Field(default=None, alias='projectionMode')
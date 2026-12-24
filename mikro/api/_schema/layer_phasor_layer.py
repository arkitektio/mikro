from kanne.scalars import GenericQuantity
from pydantic import ConfigDict, Field
from typing import Literal
from .base import _DeferredModel
from .enums import ColorMap, PhasorColorMode, PhasorCursorKind
from .layer_base import LayerBase
from .layer_lens import LayerLens

class LayerPhasorRenderTransferIntensity(_DeferredModel):
    """How a single channel's intensities are mapped to color before compositing"""
    typename: Literal['TransferFunction'] = Field(alias='__typename', default='TransferFunction', exclude=True)
    clim_min: float | None = Field(default=None, alias='climMin')
    clim_max: float | None = Field(default=None, alias='climMax')
    colormap: ColorMap | None = Field(default=None)
    color: tuple[int, ...] | None = Field(default=None)
    gamma: float | None = Field(default=None)
    opacity: float | None = Field(default=None)
    invert: bool | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

class LayerPhasorRenderTransferCursors(_DeferredModel):
    """A region of phasor space, and the color the pixels falling inside it are painted"""
    typename: Literal['PhasorCursor'] = Field(alias='__typename', default='PhasorCursor', exclude=True)
    kind: PhasorCursorKind
    g: float | None = Field(default=None)
    s: float | None = Field(default=None)
    radius: float | None = Field(default=None)
    points: tuple[tuple[float, ...], ...] | None = Field(default=None)
    color: tuple[int, ...] | None = Field(default=None)
    label: str | None = Field(default=None)
    visible: bool
    model_config = ConfigDict(frozen=True)

class LayerPhasorRenderTransfer(_DeferredModel):
    """How a phasor becomes the pixel's color. The transfer function of a phasor source: it maps the reduction's output -- a (g, s) pair plus a photon count -- rather than a sampled scalar, which is why it is not a TransferFunction"""
    typename: Literal['PhasorTransfer'] = Field(alias='__typename', default='PhasorTransfer', exclude=True)
    mode: PhasorColorMode
    min: GenericQuantity | None = Field(default=None)
    max: GenericQuantity | None = Field(default=None)
    colormap: ColorMap
    weight_by_intensity: bool = Field(alias='weightByIntensity')
    intensity: LayerPhasorRenderTransferIntensity
    cursors: tuple[LayerPhasorRenderTransferCursors, ...]
    model_config = ConfigDict(frozen=True)

class LayerPhasorRender(_DeferredModel):
    """How a phasor layer draws: which axis is reduced to a phasor, at which harmonic, and how the resulting (g, s) becomes color. The whole recipe of a PHASOR layer, as `labelRender` is the whole recipe of a LABEL one -- for a phasor composited *with* other channels, an IMAGE layer's graph carries a `PhasorNode` instead"""
    typename: Literal['PhasorRender'] = Field(alias='__typename', default='PhasorRender', exclude=True)
    phasor_axis: str = Field(alias='phasorAxis')
    harmonic: int
    transfer: LayerPhasorRenderTransfer
    model_config = ConfigDict(frozen=True)

class LayerPhasorLayer(LayerBase, _DeferredModel):
    """One axis of a lens -- MICROTIME or SPECTRUM -- reduced per pixel to a phasor and coloured by it: over microtime the phase reads as a fluorescence lifetime, over a spectrum as a spectral centre of mass. Its recipe lives in `phasorRender` rather than in fields, as a label layer's lives in `labelRender`, because a phasor's transfer maps the *reduction's* output -- a (g, s) pair plus a photon count -- and carries a list of cursors. A phasor composited *with* an ordinary intensity channel is still expressible: that is an ImageLayer whose graph carries a `PhasorNode`."""
    typename: Literal['PhasorLayer'] = Field(alias='__typename', default='PhasorLayer', exclude=True)
    lens: LayerLens
    "The array lens this layer draws through: the selection, and the space the data is placed from. Read through the layer's own prefetch rather than the optimizer's, which cannot follow a polymorphic foreign key to the kind"
    phasor_render: LayerPhasorRender | None = Field(default=None, alias='phasorRender')
    'Which axis is reduced to a phasor, at which harmonic, and how the resulting (g, s) becomes color'
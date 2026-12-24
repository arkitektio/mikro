from mikro.traits import Lensable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .layer_base import LayerBase
from .layer_lens import LayerLens

class LayerRedLensSlices(_DeferredModel):
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    step: int | None = Field(default=None)
    'The step size of the slice, or None to use the default step'
    model_config = ConfigDict(frozen=True)

class LayerRedLens(Lensable, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    id: ID
    slices: tuple[LayerRedLensSlices, ...]
    'The slices, in the one normalized spelling: dataset axis order, explicit ints, a step always present. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class LayerGreenLensSlices(_DeferredModel):
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    step: int | None = Field(default=None)
    'The step size of the slice, or None to use the default step'
    model_config = ConfigDict(frozen=True)

class LayerGreenLens(Lensable, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    id: ID
    slices: tuple[LayerGreenLensSlices, ...]
    'The slices, in the one normalized spelling: dataset axis order, explicit ints, a step always present. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class LayerBlueLensSlices(_DeferredModel):
    typename: Literal['Slice'] = Field(alias='__typename', default='Slice', exclude=True)
    axis: str
    "The name of the axis the slice acts on, e.g. 'x', 'y', 'z', 'c', or 't'"
    start: int | None = Field(default=None)
    'The starting index of the slice, or None to start from the beginning'
    stop: int | None = Field(default=None)
    'The stopping index of the slice, or None to go to the end'
    step: int | None = Field(default=None)
    'The step size of the slice, or None to use the default step'
    model_config = ConfigDict(frozen=True)

class LayerBlueLens(Lensable, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)
    id: ID
    slices: tuple[LayerBlueLensSlices, ...]
    'The slices, in the one normalized spelling: dataset axis order, explicit ints, a step always present. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class LayerRgbLayer(LayerBase, _DeferredModel):
    """Three single-channel lenses, each a crop of `lens`, as the red, green and blue components of one picture -- a photograph, a brightfield slide -- sharing one pair of contrast limits. A renderer can upload this as a single RGB texture in one pass. Its own kind rather than a three-child blend because the two are **indistinguishable as graphs**, and a three-marker fluorescence acquisition coloured red/green/blue is by far the commoner reading of that shape -- so as a graph the authored fact was destroyed at write time. Never inferred, for the same reason. There is no per-channel colormap here and no per-channel visibility: the channel *is* the colour, and the three are components of one picture rather than three signals to hide and reorder separately. Wanting to do that means wanting three layers, or an ImageLayer."""
    typename: Literal['RgbLayer'] = Field(alias='__typename', default='RgbLayer', exclude=True)
    lens: LayerLens
    "The array lens this layer draws through: the selection, and the space the data is placed from. Read through the layer's own prefetch rather than the optimizer's, which cannot follow a polymorphic foreign key to the kind"
    red_lens: LayerRedLens = Field(alias='redLens')
    'The single-channel lens drawn as red: a crop of `lens` with its channel axis at one position'
    green_lens: LayerGreenLens = Field(alias='greenLens')
    'The single-channel lens drawn as green: a crop of `lens` with its channel axis at one position'
    blue_lens: LayerBlueLens = Field(alias='blueLens')
    'The single-channel lens drawn as blue: a crop of `lens` with its channel axis at one position'
    clim_min: float | None = Field(default=None, alias='climMin')
    clim_max: float | None = Field(default=None, alias='climMax')
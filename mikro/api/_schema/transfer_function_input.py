from collections.abc import Iterable
from mikro.traits import RGBAColorInputTrait
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .enums import ColorMap

class ColorStopInput(_DeferredModel):
    """One stop of a colour gradient: a position on the normalized 0..1 the colormap is indexed with, and the RGBA colour there"""
    position: float
    color: tuple[int, ...]

    @_signature_only
    def __init__(self, *, position: 'float', color: 'Iterable[int]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LookupStopInput(_DeferredModel):
    """One control point of an intensity transfer curve: a raw intensity, and the normalized value it maps to. The two sides are on different scales -- `position` in the data's units, `value` in the 0..1 the colormap is indexed with"""
    position: float
    value: float
    model_config = ConfigDict(frozen=True, extra='forbid')

class TransferFunctionInput(RGBAColorInputTrait, _DeferredModel):
    """Transfer-function settings for a channel source in a layer render graph"""
    clim_min: float | None = Field(validation_alias=AliasChoices('clim_min', 'climMin'), serialization_alias='climMin', default=None)
    clim_max: float | None = Field(validation_alias=AliasChoices('clim_max', 'climMax'), serialization_alias='climMax', default=None)
    colormap: ColorMap | None = None
    color: tuple[int, ...] | None = None
    gamma: float | None = None
    opacity: float | None = None
    invert: bool | None = None
    stops: tuple[LookupStopInput, ...] | None = None
    color_stops: tuple[ColorStopInput, ...] | None = Field(validation_alias=AliasChoices('color_stops', 'colorStops'), serialization_alias='colorStops', default=None)

    @_signature_only
    def __init__(self, *, clim_min: 'float | None'=None, clim_max: 'float | None'=None, colormap: 'ColorMap | None'=None, color: 'Iterable[int] | None'=None, gamma: 'float | None'=None, opacity: 'float | None'=None, invert: 'bool | None'=None, stops: 'Iterable[LookupStopInput] | None'=None, color_stops: 'Iterable[ColorStopInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
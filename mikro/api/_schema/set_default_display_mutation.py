from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Literal
from .base import _DeferredModel, _signature_only
from .enums import ColorMap

class SetDefaultDisplayInput(_DeferredModel):
    """Input for setting how a channel is drawn unless a layer says otherwise"""
    colormap: ColorMap | None = None
    color: tuple[int, ...] | None = None
    clim_min: float | None = Field(validation_alias=AliasChoices('clim_min', 'climMin'), serialization_alias='climMin', default=None)
    clim_max: float | None = Field(validation_alias=AliasChoices('clim_max', 'climMax'), serialization_alias='climMax', default=None)
    gamma: float | None = None
    rgb: tuple[int, ...] | None = None
    white_balance: tuple[float, ...] | None = Field(validation_alias=AliasChoices('white_balance', 'whiteBalance'), serialization_alias='whiteBalance', default=None)
    lens: ID | None = Field(default=None, description='The single-channel array lens whose channel to set it for')
    layer: ID | None = Field(default=None, description="An intensity layer whose look to make the default of its lens' channel")

    @_signature_only
    def __init__(self, *, colormap: 'ColorMap | None'=None, color: 'Iterable[int] | None'=None, clim_min: 'float | None'=None, clim_max: 'float | None'=None, gamma: 'float | None'=None, rgb: 'Iterable[int] | None'=None, white_balance: 'Iterable[float] | None'=None, lens: 'IDCoercible | None'=None, layer: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetDefaultDisplayMutationSetDefaultDisplay(_DeferredModel):
    """How the values at an anchor's coordinates are drawn unless a layer says otherwise: what a new intensity layer over them takes for what it leaves unset, and what data derived from them inherits (the colour through any but a CATEGORIZED derivation, the window only through IDENTICAL ones)"""
    typename: Literal['DefaultDisplay'] = Field(alias='__typename', default='DefaultDisplay', exclude=True)
    id: ID
    colormap: ColorMap | None = Field(default=None)
    "The colormap; 'intensity' beside a tint"
    color: tuple[int, ...] | None = Field(default=None)
    'A solid RGBA tint, four components 0..255'
    clim_min: float | None = Field(default=None, alias='climMin')
    'Lower contrast limit'
    clim_max: float | None = Field(default=None, alias='climMax')
    'Upper contrast limit'
    gamma: float | None = Field(default=None)
    'Gamma correction'
    model_config = ConfigDict(frozen=True)

class SetDefaultDisplayMutation(_DeferredModel):
    """No documentation found for this operation."""
    set_default_display: SetDefaultDisplayMutationSetDefaultDisplay | None = Field(default=None, alias='setDefaultDisplay')
    "Set how a channel is drawn unless a layer says otherwise -- from fields, or from an intensity layer ('make this the default') -- or remove it by naming a lens and no field. It sits at the channel's coordinate anchor; every intensity layer created over the channel without a colour, and data derived from it, reads it"

    class Arguments(_DeferredModel):
        input: SetDefaultDisplayInput

    class Meta:
        document = 'mutation SetDefaultDisplay($input: SetDefaultDisplayInput!) {\n  setDefaultDisplay(input: $input) {\n    id\n    colormap\n    color\n    climMin\n    climMax\n    gamma\n    __typename\n  }\n}'
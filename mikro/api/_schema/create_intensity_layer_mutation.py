from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Layer
from .enums import Blending, ColorMap
from .layer_intensity_layer import LayerIntensityLayer

class CreateIntensityLayerInput(_DeferredModel):
    """Create a single-channel intensity layer rendered through a colormap (e.g. a fluorescence channel)"""
    lens: ID
    scene: ID
    colormap: ColorMap | None = None
    color: tuple[int, ...] | None = None
    clim_min: float | None = Field(validation_alias=AliasChoices('clim_min', 'climMin'), serialization_alias='climMin', default=None)
    clim_max: float | None = Field(validation_alias=AliasChoices('clim_max', 'climMax'), serialization_alias='climMax', default=None)
    gamma: float | None = None
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', scene: 'IDCoercible', colormap: 'ColorMap | None'=None, color: 'Iterable[int] | None'=None, clim_min: 'float | None'=None, clim_max: 'float | None'=None, gamma: 'float | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateIntensityLayerMutation(_DeferredModel):
    """ One channel through one colormap -- or one solid RGBA tint, for a colour that is a
 measured fact (an emission wavelength, the acquisition software's own choice) and matches
 no named map. The fluorescence workhorse."""
    create_intensity_layer: LayerIntensityLayer = Field(alias='createIntensityLayer')
    'Create an intensity layer: one channel of a lens through one colormap -- or one solid RGBA tint, for a colour that is a measured fact rather than a choice -- with contrast limits and gamma. The fluorescence workhorse, and its own kind -- its settings are fields, not a render graph, because there is nothing here to composite'

    class Arguments(_DeferredModel):
        input: CreateIntensityLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation CreateIntensityLayer($input: CreateIntensityLayerInput!) {\n  createIntensityLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
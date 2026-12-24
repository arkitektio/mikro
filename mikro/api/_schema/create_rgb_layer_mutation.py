from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Layer
from .layer_rgb_layer import LayerRgbLayer

class CreateRgbLayerInput(_DeferredModel):
    """Create a layer that composites three single-channel lenses, each a crop of `lens`, as the red, green and blue components of one picture"""
    lens: ID
    scene: ID
    red_lens: ID = Field(validation_alias=AliasChoices('red_lens', 'redLens'), serialization_alias='redLens')
    green_lens: ID = Field(validation_alias=AliasChoices('green_lens', 'greenLens'), serialization_alias='greenLens')
    blue_lens: ID = Field(validation_alias=AliasChoices('blue_lens', 'blueLens'), serialization_alias='blueLens')
    clim_min: float | None = Field(validation_alias=AliasChoices('clim_min', 'climMin'), serialization_alias='climMin', default=None)
    clim_max: float | None = Field(validation_alias=AliasChoices('clim_max', 'climMax'), serialization_alias='climMax', default=None)
    white_balance: tuple[float, ...] | None = Field(validation_alias=AliasChoices('white_balance', 'whiteBalance'), serialization_alias='whiteBalance', default=None)
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', scene: 'IDCoercible', red_lens: 'IDCoercible', green_lens: 'IDCoercible', blue_lens: 'IDCoercible', clim_min: 'float | None'=None, clim_max: 'float | None'=None, white_balance: 'Iterable[float] | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateRgbLayerMutation(_DeferredModel):
    """ Three channels as the red, green and blue of one picture. Never inferred and always
 stated: a flat three-channel image is a three-marker fluorescence acquisition far more
 often than a photograph, and the two are indistinguishable as graphs. Note the server
 forces NORMAL blending here -- a photograph sits *over* what is beneath it -- and takes
 no `blending` argument at all."""
    create_rgb_layer: LayerRgbLayer = Field(alias='createRgbLayer')
    'Create an RGB layer: three channels of a lens as the red, green and blue components of one picture -- a photograph, a brightfield slide -- sharing one pair of contrast limits. Its own kind rather than a three-channel render graph, because as a graph it is indistinguishable from three fluorescence markers somebody tinted red, green and blue, which is the commoner reading. Never inferred from that shape: a bootstrapped scene reaches this kind only on evidence ingest recorded -- channels labelled red, green and blue, or arrays read out of a PNG -- so state it here for a photograph that arrived with neither'

    class Arguments(_DeferredModel):
        input: CreateRgbLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation CreateRgbLayer($input: CreateRgbLayerInput!) {\n  createRgbLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
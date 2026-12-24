from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Layer
from .enums import Blending, ColorMap, ProjectionMode
from .layer_intensity_layer import LayerIntensityLayer

class CreateVolumeLayerInput(_DeferredModel):
    """Create a single-channel layer rendered as a 3D volume projection (MIP / attenuated-MIP / volume / isosurface) over its z-axis"""
    lens: ID
    scene: ID
    mode: ProjectionMode | None = None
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
    def __init__(self, *, lens: 'IDCoercible', scene: 'IDCoercible', mode: 'ProjectionMode | None'=None, colormap: 'ColorMap | None'=None, color: 'Iterable[int] | None'=None, clim_min: 'float | None'=None, clim_max: 'float | None'=None, gamma: 'float | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateVolumeLayerMutation(_DeferredModel):
    """ The same layer drawn through z rather than flat. A projection collapses an axis, it does
 not composite anything, so this returns an IntensityLayer with `projectionMode` set
 rather than a kind of its own."""
    create_volume_layer: LayerIntensityLayer = Field(alias='createVolumeLayer')
    'Create a single-channel layer rendered as a 3D volume projection (MIP / attenuated-MIP / volume / isosurface). Returns an IntensityLayer with `projectionMode` set, not a kind of its own: a projection collapses z, it does not composite anything, so it is a setting on one channel. Update it with updateIntensityLayer'

    class Arguments(_DeferredModel):
        input: CreateVolumeLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation CreateVolumeLayer($input: CreateVolumeLayerInput!) {\n  createVolumeLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
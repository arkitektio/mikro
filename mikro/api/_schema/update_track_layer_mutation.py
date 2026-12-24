from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Layer
from .enums import Blending, ColorMap
from .layer_track_layer import LayerTrackLayer

class UpdateTrackLayerInput(_DeferredModel):
    """Retune a track layer after creation -- its line width, its colouring column and the compositing it takes part in"""
    id: ID
    color_by_column: str | None = Field(validation_alias=AliasChoices('color_by_column', 'colorByColumn'), serialization_alias='colorByColumn', default=None)
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    tail_window: int | None = Field(validation_alias=AliasChoices('tail_window', 'tailWindow'), serialization_alias='tailWindow', default=None)
    colormap: ColorMap | None = None
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', color_by_column: 'str | None'=None, line_width: 'float | None'=None, tail_window: 'int | None'=None, colormap: 'ColorMap | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateTrackLayerMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_track_layer: LayerTrackLayer = Field(alias='updateTrackLayer')
    'Retune a track layer after creation -- its line width, its colouring column and the compositing it takes part in.'

    class Arguments(_DeferredModel):
        input: UpdateTrackLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation UpdateTrackLayer($input: UpdateTrackLayerInput!) {\n  updateTrackLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
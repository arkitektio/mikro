from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Layer
from .enums import Blending, ColorMap
from .layer_track_layer import LayerTrackLayer

class CreateTrackLayerInput(_DeferredModel):
    """Create a layer that renders trajectories (e.g. particle/cell tracks) from a table dataset, grouped by its TRACK_ID column"""
    scene: ID
    lens: ID
    color_by_column: str | None = Field(validation_alias=AliasChoices('color_by_column', 'colorByColumn'), serialization_alias='colorByColumn', default=None)
    line_width: float | None = Field(validation_alias=AliasChoices('line_width', 'lineWidth'), serialization_alias='lineWidth', default=None)
    colormap: ColorMap | None = None
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', lens: 'IDCoercible', color_by_column: 'str | None'=None, line_width: 'float | None'=None, colormap: 'ColorMap | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateTrackLayerMutation(_DeferredModel):
    """ Trajectories from a table dataset, one polyline per value of its TRACK_ID column.
 The trajectory itself is the table's declaration — coordinate, track and time
 columns are derived, never stored per layer — so the input only styles it."""
    create_track_layer: LayerTrackLayer = Field(alias='createTrackLayer')
    'Create a layer that renders trajectories from columns of a table, grouped by a track id'

    class Arguments(_DeferredModel):
        input: CreateTrackLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation CreateTrackLayer($input: CreateTrackLayerInput!) {\n  createTrackLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
from collections.abc import Iterable
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene
from .scene import Scene

class ReorderLayersInput(_DeferredModel):
    """Input for restacking a scene: its layers in their new back-to-front order"""
    scene: ID = Field(description='The ID of the scene whose layers to reorder')
    layers: tuple[ID, ...] = Field(description='Every layer of the scene, once each, back to front')

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', layers: 'Iterable[IDCoercible]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ReorderLayersMutation(_DeferredModel):
    """ Restacks a scene: every layer once, back to front."""
    reorder_layers: Scene = Field(alias='reorderLayers')
    "Restack a scene's layers: pass all of them, back to front, and each one's `order` becomes its position. A list that misses a layer or names another scene's is refused"

    class Arguments(_DeferredModel):
        input: ReorderLayersInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene, 'mutation ReorderLayers($input: ReorderLayersInput!) {\n  reorderLayers(input: $input) {\n    ...Scene\n    __typename\n  }\n}'))
from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Layer
from .enums import Blending
from .layer_fixture_layer import LayerFixtureLayer

class CreateFixtureLayerInput(_DeferredModel):
    """Create a layer that renders a fixture in a scene. The model's own coordinate system is the layer's space, so it must already have a path to the scene's world"""
    scene: ID
    lens: ID
    material_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('material_color', 'materialColor'), serialization_alias='materialColor', default=None)
    wireframe: bool | None = None
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None
    name: str | None = None

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', lens: 'IDCoercible', material_color: 'Iterable[int] | None'=None, wireframe: 'bool | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateFixtureLayerMutation(_DeferredModel):
    """ A fixture's own materials are drawn unless `materialColor` overrides all of them; an update
 that sends `materialColor: null` returns to them, one that omits it keeps the override."""
    create_fixture_layer: LayerFixtureLayer = Field(alias='createFixtureLayer')
    'Create a layer that renders a fixture in a scene'

    class Arguments(_DeferredModel):
        input: CreateFixtureLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation CreateFixtureLayer($input: CreateFixtureLayerInput!) {\n  createFixtureLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
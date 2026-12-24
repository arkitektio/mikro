from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Layer
from .enums import Blending
from .layer_fixture_layer import LayerFixtureLayer

class UpdateFixtureLayerInput(_DeferredModel):
    """Retune how a fixture layer is drawn. A patch: an omitted field keeps its value, and an explicit `null` for `materialColor` returns to the model's own materials. The model and the scene are not editable"""
    id: ID = Field(description='The ID of the fixture layer to update')
    material_color: tuple[int, ...] | None = Field(validation_alias=AliasChoices('material_color', 'materialColor'), serialization_alias='materialColor', default=None, description="One RGBA colour replacing every material of the model, each component 0..255. Null draws the model's own materials as authored. Omit to keep the current one")
    wireframe: bool | None = Field(default=None, description='Whether to draw the model as a wireframe')
    blending: Blending | None = Field(default=None, description='Layer-level blend mode')
    opacity: float | None = Field(default=None, description='Layer alpha, from 0 (transparent) to 1 (opaque)')
    visible: bool | None = Field(default=None, description='Whether the layer participates in compositing')
    order: int | None = Field(default=None, description='Explicit z-index for back-to-front compositing')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', material_color: 'Iterable[int] | None'=None, wireframe: 'bool | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateFixtureLayerMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_fixture_layer: LayerFixtureLayer = Field(alias='updateFixtureLayer')
    'Retune how a fixture layer is drawn: its material override, wireframe and compositing. A patch -- an omitted field keeps its value'

    class Arguments(_DeferredModel):
        input: UpdateFixtureLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation UpdateFixtureLayer($input: UpdateFixtureLayerInput!) {\n  updateFixtureLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
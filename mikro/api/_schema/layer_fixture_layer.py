from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .layer_base import LayerBase

class LayerFixtureLensWindows(_DeferredModel):
    typename: Literal['Window'] = Field(alias='__typename', default='Window', exclude=True)
    axis: str
    "The name of the axis the window constrains, e.g. 't' for a table's time column"
    min: float | None = Field(default=None)
    'The smallest position kept, inclusive, or None for no lower bound'
    max: float | None = Field(default=None)
    'The largest position kept, inclusive, or None for no upper bound'
    model_config = ConfigDict(frozen=True)

class LayerFixtureLens(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)
    id: ID
    windows: tuple[LayerFixtureLensWindows, ...]
    'The windows, in the one normalized spelling: container axis order, floats, an open side as null. Empty for the whole lens'
    model_config = ConfigDict(frozen=True)

class LayerFixture(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/fixture']] = '@mikro/fixture'
    typename: Literal['Fixture'] = Field(alias='__typename', default='Fixture', exclude=True)
    id: ID
    label: str
    "What to call this model: its name, or its file's original name when it has none"
    model_config = ConfigDict(frozen=True)

class LayerFixtureLayer(LayerBase, _DeferredModel):
    """A layer that renders a fixture -- a coverslip, a dish, a holder -- placed in a scene. The model's own materials are drawn unless `materialColor` overrides them."""
    typename: Literal['FixtureLayer'] = Field(alias='__typename', default='FixtureLayer', exclude=True)
    fixture_lens: LayerFixtureLens = Field(alias='fixtureLens')
    'The fixture lens this layer draws through'
    fixture: LayerFixture | None = Field(default=None)
    "The fixture this layer renders: the container of the lens. Its geometry is the glTF file in the model's `store`, fetched whole rather than through this API"
    material_color: tuple[int, ...] | None = Field(default=None, alias='materialColor')
    "One RGBA colour replacing every material of the model, each component 0..255. Null draws the model's own materials as authored"
    wireframe: bool
    'Whether the model is drawn as a wireframe instead of solid surfaces'
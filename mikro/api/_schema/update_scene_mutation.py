from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene
from .enums import PreferredView
from .scene import Scene

class UpdateSceneInput(_DeferredModel):
    """Input for setting a scene's viewer preferences. Every field is optional and an omitted one is left alone, so a client may set one preference without restating the others"""
    id: ID = Field(description='The ID of the scene to update')
    preferred_view: PreferredView | None = Field(validation_alias=AliasChoices('preferred_view', 'preferredView'), serialization_alias='preferredView', default=None)
    background_color: tuple[float, ...] | None = Field(validation_alias=AliasChoices('background_color', 'backgroundColor'), serialization_alias='backgroundColor', default=None)

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', preferred_view: 'PreferredView | None'=None, background_color: 'Iterable[float] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateSceneMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_scene: Scene = Field(alias='updateScene')
    "Set a scene's viewer preferences: how a client should open it"

    class Arguments(_DeferredModel):
        input: UpdateSceneInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene, 'mutation UpdateScene($input: UpdateSceneInput!) {\n  updateScene(input: $input) {\n    ...Scene\n    __typename\n  }\n}'))
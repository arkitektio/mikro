from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene
from .enums import Blending, PreferredView
from .physical_axis_input import PhysicalAxisInput
from .scene import Scene

class CreateSceneInput(BaseModel):
    """Input type for creating a scene over a world coordinate system: an adopted existing system (a shared space, a dataset's intrinsic grid, a physical space), or one created for it"""
    name: str
    blending: Blending | None = None
    preferred_view: PreferredView | None = Field(validation_alias=AliasChoices('preferred_view', 'preferredView'), serialization_alias='preferredView', default=None)
    background_color: tuple[float, ...] | None = Field(validation_alias=AliasChoices('background_color', 'backgroundColor'), serialization_alias='backgroundColor', default=None)
    axes: tuple['PhysicalAxisInput', ...] | None = None
    epoch: datetime | None = None
    reference: str | None = None
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None)
    default_for: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('default_for', 'defaultFor'), serialization_alias='defaultFor', default=None)

    @_signature_only
    def __init__(self, *, name: 'str', blending: 'Blending | None'=None, preferred_view: 'PreferredView | None'=None, background_color: 'Iterable[float] | None'=None, axes: 'Iterable[PhysicalAxisInput] | None'=None, epoch: 'datetime | None'=None, reference: 'str | None'=None, coordinate_system: 'IDCoercible | None'=None, default_for: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSceneMutation(BaseModel):
    """No documentation found for this operation."""
    create_scene: Scene = Field(alias='createScene')
    'Create a new scene over a world coordinate system: an adopted existing system, or an ordinary SHARED one created for it (never owned by the scene -- it outlives it)'

    class Arguments(BaseModel):
        input: CreateSceneInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene, 'mutation CreateScene($input: CreateSceneInput!) {\n  createScene(input: $input) {\n    ...Scene\n    __typename\n  }\n}'))
CreateSceneInput.model_rebuild()
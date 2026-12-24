from mikro.traits import MikroFetchable, SceneTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene
from .enums import PreferredView

class Scene(SceneTrait, MikroFetchable, _DeferredModel):
    """A composition that shows **where**: every screen axis is an axis of its world -- a place, with a time or space axis -- and each layer is placed there by the graph's edges, so refining a registration moves what is drawn. Values are drawn as appearance: an image's intensity as colour, a table's `area` as the colour or size of its points. The counterpart of a chart, which shows *how much*: there values are drawn as position. The same table lens may be drawn both ways -- nuclei at their `(y, x)` on the image here, at `(area, volume)` in a VALUES chart. If rotating the view makes sense, it is a scene. The scene carries no units of its own -- they are per-axis, on the axes of its world system"""
    __identifier__: ClassVar[Literal['@mikro/scene']] = '@mikro/scene'
    typename: Literal['Scene'] = Field(alias='__typename', default='Scene', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    name: str
    id: ID
    preferred_view: PreferredView = Field(alias='preferredView')
    'How a viewer should open this scene: flat, volumetric, or its own choice. A preference, not a constraint -- nothing server-side reads it, and a viewer that cannot render volumes is not wrong to show the slice view'
    background_color: tuple[float, ...] | None = Field(default=None, alias='backgroundColor')
    'The viewer background, as RGBA. Null lets the viewer use its own'
    world_coordinate_system: CoordinateSystem = Field(alias='worldCoordinateSystem')
    'The shared space this scene composes its layers over. Never owned by the scene: many scenes can share it, it outlives each of them, and deleting a scene never deletes it'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene))
        name = 'Scene'
        type = 'Scene'
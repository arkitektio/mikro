from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_MediaStore, _fragment_Scene, _fragment_SceneSnapshot
from .media_store import MediaStore
from .scene import Scene

class SceneSnapshot(MikroFetchable, _DeferredModel):
    """A pre-rendered picture of a composition: every layer of the scene, blended. Clients use snapshots to preview without compositing the layers themselves. A picture of the scene, not of any one lens in it -- `Lens.latestSnapshot` and `ArrayDataset.latestSnapshot` offer the newest picture of the scene the lens nominates, which may stage other data too"""
    __identifier__: ClassVar[Literal['@mikro/scenesnapshot']] = '@mikro/scenesnapshot'
    typename: Literal['SceneSnapshot'] = Field(alias='__typename', default='SceneSnapshot', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    scene: Scene
    'The composition this is a picture of'
    store: MediaStore
    'The media store holding the rendered image. Ask it for an accessGrant to actually fetch the bytes'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_MediaStore, _fragment_Scene, _fragment_SceneSnapshot))
        name = 'SceneSnapshot'
        type = 'SceneSnapshot'
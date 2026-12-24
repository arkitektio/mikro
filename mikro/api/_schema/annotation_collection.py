from mikro.scalars import DerivationKey
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .annotation import Annotation
from .base import _DeferredModel
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Annotation, _fragment_AnnotationCollection, _fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_CoordinateSystem

class AnnotationCollection(MikroFetchable, _DeferredModel):
    """A named set of human-drawn annotations, owning the coordinate system they are drawn in. The CRUD counterpart of a table dataset's machine-produced rows: shapes a person draws and edits, sharing one drawing space and one registration story"""
    __identifier__: ClassVar[Literal['@mikro/annotationcollection']] = '@mikro/annotationcollection'
    typename: Literal['AnnotationCollection'] = Field(alias='__typename', default='AnnotationCollection', exclude=True)
    key: DerivationKey
    'What the app that made it calls this output (`mask`); `root` on a root. See `DerivationKey`'
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    description: str | None = Field(default=None)
    coordinate_system: CoordinateSystem = Field(alias='coordinateSystem')
    "The coordinate system the annotations' vectors are expressed in. The collection owns it; `derivedFrom` relates it to whatever the shapes are drawn over"
    annotations: tuple[Annotation, ...]
    'The annotations in this collection'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_AnnotationCollectionRef, _fragment_Axis, _fragment_Annotation, _fragment_CoordinateSystem, _fragment_AnnotationCollection))
        name = 'AnnotationCollection'
        type = 'AnnotationCollection'
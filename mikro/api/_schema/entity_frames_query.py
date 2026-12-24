from mikro.traits import CoordinateSystemTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_SpecimenFrame
from .specimen_frame import SpecimenFrame

class EntityFramesQueryEntityFrame(CoordinateSystemTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class EntityFramesQueryEntity(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    frame: EntityFramesQueryEntityFrame | None = Field(default=None)
    "A specimen's main frame: what its other frames align to"
    frames: tuple[SpecimenFrame, ...]
    "A specimen's frames, one per time it was measured; a structure's or reagent's: none"
    model_config = ConfigDict(frozen=True)

class EntityFramesQuery(_DeferredModel):
    """ A specimen's frames, one per time it was measured; its main one first in `frame`."""
    entity: EntityFramesQueryEntity
    'Get an entity by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_SpecimenFrame, 'query EntityFrames($id: ID!) {\n  entity(id: $id) {\n    id\n    frame {\n      id\n      __typename\n    }\n    frames {\n      ...SpecimenFrame\n      __typename\n    }\n    __typename\n  }\n}'))
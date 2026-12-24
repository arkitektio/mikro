from datetime import datetime
from mikro.traits import CoordinateSystemTrait, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_SpecimenFrame

class SpecimenFrameFrame(CoordinateSystemTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class SpecimenFrameEvent(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/event']] = '@mikro/event'
    typename: Literal['Event'] = Field(alias='__typename', default='Event', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class SpecimenFrame(MikroFetchable, _DeferredModel):
    """A specimen at one time, in 3D: a frame its data of that event is placed in"""
    typename: Literal['SpecimenFrame'] = Field(alias='__typename', default='SpecimenFrame', exclude=True)
    id: ID
    frame: SpecimenFrameFrame
    event: SpecimenFrameEvent | None = Field(default=None)
    'When: the session it was measured at'
    main: bool
    "It is its specimen's main frame"
    aligned: bool
    "An edge path joins it to the main frame through the specimen's own frames"
    created_at: datetime = Field(alias='createdAt')
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_SpecimenFrame
        name = 'SpecimenFrame'
        type = 'SpecimenFrame'
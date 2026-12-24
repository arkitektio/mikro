from datetime import datetime
from mikro.traits import CoordinateSystemTrait, MikroFetchable
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .documents import _fragment_SpecimenFrame

class SpecimenFrameFrame(CoordinateSystemTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class SpecimenFrameEvent(BaseModel):
    __identifier__: ClassVar[Literal['@mikro/event']] = '@mikro/event'
    typename: Literal['Event'] = Field(alias='__typename', default='Event', exclude=True)
    id: ID
    model_config = ConfigDict(frozen=True)

class SpecimenFrame(MikroFetchable, BaseModel):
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
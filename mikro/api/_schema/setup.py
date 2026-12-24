from mikro.traits import CoordinateSystemTrait, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_Setup

class SetupFrames(CoordinateSystemTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class Setup(MikroFetchable, _DeferredModel):
    """One physical setup, by the `parts` it has or had (`setSetupParts`), and by instruments grouped in it by hand (`revisions`). A label over content: no instrument's ref changes"""
    typename: Literal['Setup'] = Field(alias='__typename', default='Setup', exclude=True)
    id: ID
    name: str
    'What the facility calls it'
    category: str | None = Field(default=None)
    "What kind of machine it is: 'vibratome', 'confocal'"
    description: str | None = Field(default=None)
    'Free text about it'
    frames: tuple[SetupFrames, ...]
    'Its own frames (its stage, its bore): they hold whatever was mounted'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_Setup
        name = 'Setup'
        type = 'Setup'
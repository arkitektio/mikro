from datetime import datetime
from mikro.traits import CoordinateSystemTrait, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .axis import Axis
from .base import _DeferredModel
from .documents import _fragment_Axis, _fragment_CoordinateSystem

class CoordinateSystem(CoordinateSystemTrait, MikroFetchable, _DeferredModel):
    """A named coordinate space: a node in the transformation graph. Its axes are ordered, and that order is the order of the array's dimensions"""
    __identifier__: ClassVar[Literal['@mikro/coordinatesystem']] = '@mikro/coordinatesystem'
    typename: Literal['CoordinateSystem'] = Field(alias='__typename', default='CoordinateSystem', exclude=True)
    id: ID
    name: str
    epoch: datetime | None = Field(default=None)
    "The wall-clock instant this system's time axis has its origin at: `wall_clock = epoch + t * unit`. A property of the space, not of any composition over it. Meaningful only for a unit-carrying system with a TIME axis (a shared world space); null when the clock is unanchored -- the time axis is still a perfectly composable relative coordinate"
    reference: str | None = Field(default=None)
    "The frame this space is, by which callers find it again instead of minting a second one: a URI (`nifti:mni152`) names a frame shared by everyone in the organization, a plain key (`stage`) one of `referenceApp`'s own. The spatial counterpart of `epoch`, an identity rather than a value. Null for a space nobody needs to find again"
    reference_app: str | None = Field(default=None, alias='referenceApp')
    'The identifier of the app an app-scoped `reference` belongs to; null for a URI reference, which belongs to nobody'
    axes: tuple[Axis, ...]
    "The system's axes, in the order the data has them: for a system backed by an array, its store's dimension order; for a table, its coordinate columns as declared. No ordering by type is imposed on either. What matters downstream is that the *spatial* axes are in array order, which is what the render axes are derived from"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem))
        name = 'CoordinateSystem'
        type = 'CoordinateSystem'
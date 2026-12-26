from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_AnchorState
from .enums import ValueQuantity

class AnchorStateChannelLabel(_DeferredModel):
    """The channel truth: a human-readable label for a channel, pinned to a coordinate anchor"""
    typename: Literal['ChannelLabel'] = Field(alias='__typename', default='ChannelLabel', exclude=True)
    label: str
    model_config = ConfigDict(frozen=True)

class AnchorStateMeaning(_DeferredModel):
    """What the values at an anchor's coordinates are of, and in which unit"""
    typename: Literal['ValueMeaning'] = Field(alias='__typename', default='ValueMeaning', exclude=True)
    quantity: ValueQuantity
    'What they are of'
    unit: str | None = Field(default=None)
    "Their unit, as the source spells it, e.g. 'cm/s' or 'HU'. Null: they have none, or nobody said"
    model_config = ConfigDict(frozen=True)

class AnchorStatePositionLabel(_DeferredModel):
    """What a person calls the data at a coordinate anchor's positions, e.g. 'GFP'. Beside the channel label ingest recorded, and read before it: it is how a lens pinning those positions is named"""
    typename: Literal['PositionLabel'] = Field(alias='__typename', default='PositionLabel', exclude=True)
    label: str
    'The name'
    model_config = ConfigDict(frozen=True)

class AnchorState(MikroFetchable, _DeferredModel):
    """Describes the values at specific coordinates of an array, table or sparse dataset: what they are called, what they are of, whether they are a segmentation, how they are distributed. How they came to be is said by the dataset's `recording`; the microscope and scanner states and the metadata of older data still hang here. Exactly one of `dataset`, `table` and `sparse` is set"""
    __identifier__: ClassVar[Literal['@mikro/coordinateanchor']] = '@mikro/coordinateanchor'
    typename: Literal['CoordinateAnchor'] = Field(alias='__typename', default='CoordinateAnchor', exclude=True)
    id: ID
    coordinates: Any
    "The coordinates this anchor is pinned to, e.g. {'c': 0, 't': 5}. For an array dataset these are level-0 pixel indices, i.e. coordinates of its INTRINSIC system; for a table dataset they are values of its coordinate columns, keyed by column name; for a sparse dataset they are positions along its enumerated axes. An anchor that omits an axis is global along it"
    channel_label: AnchorStateChannelLabel | None = Field(default=None, alias='channelLabel')
    'The channel label ingest recorded at this coordinate'
    meaning: AnchorStateMeaning | None = Field(default=None)
    'What the values at this coordinate are of. Null: nobody said, or simply how much signal there was'
    position_label: AnchorStatePositionLabel | None = Field(default=None, alias='positionLabel')
    'What a person calls the data at this coordinate (`setPositionLabel`): read before `channelLabel` when a lens is named'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_AnchorState
        name = 'AnchorState'
        type = 'CoordinateAnchor'
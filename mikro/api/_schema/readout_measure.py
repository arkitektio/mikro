from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_ReadoutMeasure, _fragment_ReadoutPath
from .enums import ReadoutAggregate, ReadoutSource
from .readout_path import ReadoutPath

class ReadoutMeasure(MikroFetchable, _DeferredModel):
    """One measure of a readout (or a kind's default): what it reads, on which feature, and how it makes one value"""
    typename: Literal['ReadoutMeasure'] = Field(alias='__typename', default='ReadoutMeasure', exclude=True)
    key: str
    label: str | None = Field(default=None)
    feature: str
    source: ReadoutSource
    source_key: str | None = Field(default=None, alias='sourceKey')
    "The scalars' key (`ais_suite/ais_length`) or the attribute's"
    protocol: ID | None = Field(default=None)
    'Only data recorded by a measurement following it'
    unit: str | None = Field(default=None)
    aggregate: ReadoutAggregate
    path: ReadoutPath | None = Field(default=None)
    "(SCALAR, TABLE) Where its value lies, down from the data measuring its feature; none: about the feature itself, or (TABLE) the rows' table, row by row"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_ReadoutPath, _fragment_ReadoutMeasure))
        name = 'ReadoutMeasure'
        type = 'ReadoutMeasure'
from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_StockCheck

class StockCheckEntity(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    name: str
    'Its name; its code (S-07) for a user blind to a project it is in'
    model_config = ConfigDict(frozen=True)

class StockCheck(MikroFetchable, _DeferredModel):
    """How much of a counted entity someone found there, and when: later uses draw from it"""
    typename: Literal['StockCheck'] = Field(alias='__typename', default='StockCheck', exclude=True)
    id: ID
    amount: float
    "In its kind's unit"
    at: datetime
    note: str | None = Field(default=None)
    entity: StockCheckEntity
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_StockCheck
        name = 'StockCheck'
        type = 'StockCheck'
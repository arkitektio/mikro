from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_Stock, _fragment_StockCheck
from .stock_check import StockCheck

class Stock(MikroFetchable, _DeferredModel):
    """An estimate, not a count: what a counted entity probably has left"""
    typename: Literal['Stock'] = Field(alias='__typename', default='Stock', exclude=True)
    unit: str
    'What its kind counts in'
    amount: float | None = Field(default=None)
    'What it had at `since`: its last check, else its starting amount; null, never said'
    since: datetime
    since_check: bool = Field(alias='sinceCheck')
    "Whether `amount` is a stock check's, not its starting amount"
    used: float
    'What the uses since say they took'
    uses: int
    'Its uses since, in events'
    uncounted_uses: int = Field(alias='uncountedUses')
    'Uses that said no amount: the estimate leaves them out'
    leftover: float | None = Field(default=None)
    '`amount` less `used`; null, no amount to start from'
    probably_empty: bool = Field(alias='probablyEmpty')
    'Whether the leftover is gone: check it, it may be wrong'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_Stock
        name = 'Stock'
        type = 'Stock'

class GetStockQueryEntity(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/entity']] = '@mikro/entity'
    typename: Literal['Entity'] = Field(alias='__typename', default='Entity', exclude=True)
    id: ID
    stock: Stock | None = Field(default=None)
    '(a QUANTIFIED kind) how much is probably left: its last stock check, else its starting amount, less the uses recorded since; null, it is not counted'
    stock_checks: tuple[StockCheck, ...] = Field(alias='stockChecks')
    'Its stock checks, newest first'
    model_config = ConfigDict(frozen=True)

class GetStockQuery(_DeferredModel):
    """No documentation found for this operation."""
    entity: GetStockQueryEntity
    'Get an entity by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Stock, _fragment_StockCheck, 'query GetStock($id: ID!) {\n  entity(id: $id) {\n    id\n    stock {\n      ...Stock\n      __typename\n    }\n    stockChecks {\n      ...StockCheck\n      __typename\n    }\n    __typename\n  }\n}'))
from datetime import datetime
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .amount_input import AmountInput
from .base import _DeferredModel, _signature_only
from .documents import _fragment_StockCheck
from .stock_check import StockCheck

class RecordStockCheckInput(_DeferredModel):
    """What someone found of a counted entity: later uses draw from it"""
    entity: ID
    amount: AmountInput
    at: datetime | None = Field(default=None, description='When it was looked at; unset, now')
    note: str | None = None

    @_signature_only
    def __init__(self, *, entity: 'IDCoercible', amount: 'AmountInput', at: 'datetime | None'=None, note: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RecordStockCheckMutation(_DeferredModel):
    """No documentation found for this operation."""
    record_stock_check: StockCheck = Field(alias='recordStockCheck')
    'Record how much of a counted entity is there: its stock estimate starts again from it'

    class Arguments(_DeferredModel):
        input: RecordStockCheckInput

    class Meta:
        document = '\n\n'.join((_fragment_StockCheck, 'mutation RecordStockCheck($input: RecordStockCheckInput!) {\n  recordStockCheck(input: $input) {\n    ...StockCheck\n    __typename\n  }\n}'))
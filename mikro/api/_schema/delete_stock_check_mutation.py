from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class DeleteStockCheckInput(_DeferredModel):
    """Delete a stock check: the estimate falls back"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteStockCheckMutation(_DeferredModel):
    """No documentation found for this operation."""
    delete_stock_check: ID = Field(alias='deleteStockCheck')
    'Delete a stock check'

    class Arguments(_DeferredModel):
        input: DeleteStockCheckInput

    class Meta:
        document = 'mutation DeleteStockCheck($input: DeleteStockCheckInput!) {\n  deleteStockCheck(input: $input)\n}'
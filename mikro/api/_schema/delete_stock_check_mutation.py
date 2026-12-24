from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only

class DeleteStockCheckInput(BaseModel):
    """Delete a stock check: the estimate falls back"""
    id: ID

    @_signature_only
    def __init__(self, *, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class DeleteStockCheckMutation(BaseModel):
    """No documentation found for this operation."""
    delete_stock_check: ID = Field(alias='deleteStockCheck')
    'Delete a stock check'

    class Arguments(BaseModel):
        input: DeleteStockCheckInput

    class Meta:
        document = 'mutation DeleteStockCheck($input: DeleteStockCheckInput!) {\n  deleteStockCheck(input: $input)\n}'
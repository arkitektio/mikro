from pydantic import ConfigDict, Field
from .base import _DeferredModel

class AmountInput(_DeferredModel):
    """An amount: a number in a unit"""
    value: float
    unit: str = Field(description='µl, mg, count')
    model_config = ConfigDict(frozen=True, extra='forbid')
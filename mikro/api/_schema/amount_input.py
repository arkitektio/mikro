from pydantic import BaseModel, ConfigDict, Field

class AmountInput(BaseModel):
    """An amount: a number in a unit"""
    value: float
    unit: str = Field(description='µl, mg, count')
    model_config = ConfigDict(frozen=True, extra='forbid')
from pydantic import BaseModel, ConfigDict, Field
from .enums import AxisType

class AxisConstraintInput(BaseModel):
    """An axis a dataset must have (of its intrinsic system): its type or name, how many positions it has, and how many such axes"""
    type: AxisType | None = Field(default=None, description='Its type: SPACE, TIME, CHANNEL...')
    name: str | None = Field(default=None, description="Its name, ignoring case: 'z', 'c'")
    size: 'IntRangeInput | None' = Field(default=None, description='How many positions it has at full resolution: {gte: 512} for at least 512 pixels, {gt: 1} for more than one plane')
    count: 'IntRangeInput | None' = Field(default=None, description='How many of its axes match; left out, at least one. {gte: 3} for three such, {exact: 0} for none')
    model_config = ConfigDict(frozen=True, extra='forbid')

class IntRangeInput(BaseModel):
    """A range of whole numbers: every bound given holds"""
    exact: int | None = None
    gt: int | None = None
    gte: int | None = None
    lt: int | None = None
    lte: int | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
AxisConstraintInput.model_rebuild()
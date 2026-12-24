from pydantic import BaseModel, ConfigDict

class CoordinateInput(BaseModel):
    """A discrete coordinate an annotation is pinned to, e.g. a timepoint or a channel"""
    name: str
    value: int
    model_config = ConfigDict(frozen=True, extra='forbid')
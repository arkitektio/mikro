from pydantic import BaseModel, ConfigDict

class AxisAnchorInput(BaseModel):
    """Input type for an axis anchor, which pins one axis to one discrete position"""
    axis: str
    value: int
    model_config = ConfigDict(frozen=True, extra='forbid')
from pydantic import BaseModel, ConfigDict

class ThingSlotInput(BaseModel):
    """A thing (a rekuest agent of kind THING) a plan of the protocol binds: a key, and its design, shown when binding"""
    key: str
    label: str | None = None
    description: str | None = None
    model: str | None = None
    print: str | None = None
    vendor: str | None = None
    part: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
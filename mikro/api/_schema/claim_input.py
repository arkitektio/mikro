from mikro.scalars import PlainValue
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .enums import ClaimKind
from .pieces_value_input import AxisValueInput

class ClaimInput(BaseModel):
    """Something the machine states about its own doing that is no part's setting: a dose, the angle its light met the sample at, what it calls its sequence"""
    kind: ClaimKind = Field(description='What it claims')
    value: AxisValueInput = Field(description='What it says it was')
    part: ID | None = Field(default=None, description='The id in `recordedWith` of the part it is about, if it is about one')
    name: str | None = Field(default=None, description='(OTHER) What the maker calls it')
    of: str | None = Field(default=None, description="What it is of, where the machine states several: 'whole body' and 'head', '32 cm phantom'")

    @_signature_only
    def __init__(self, *, kind: 'ClaimKind', value: 'AxisValueInput | PlainValue', part: 'IDCoercible | None'=None, name: 'str | None'=None, of: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
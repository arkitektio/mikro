from mikro.scalars import PlainValue
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .enums import ClaimKind
from .pieces_value_input import AxisValueInput

class ClaimInput(_DeferredModel):
    """What the machine says its settings came to, and no part's setting: a flip angle, a magnification, a dose. It stands where it holds: on the HOLD or the READ it came of, or on the whole recording"""
    kind: ClaimKind = Field(description='What it claims')
    value: AxisValueInput = Field(description='What it says it was')
    part: ID | None = Field(default=None, description='The id in `recordedWith` of the part it is about, if it is about one. In a HOLD or a READ, one of those it has settings of')
    name: str | None = Field(default=None, description='(OTHER) What the maker calls it')
    of: str | None = Field(default=None, description="What it is of, where the machine states several: 'whole body' and 'head', '32 cm phantom'")

    @_signature_only
    def __init__(self, *, kind: 'ClaimKind', value: 'AxisValueInput | PlainValue', part: 'IDCoercible | None'=None, name: 'str | None'=None, of: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
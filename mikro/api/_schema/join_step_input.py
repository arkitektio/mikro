from pydantic import ConfigDict
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class JoinStepInput(_DeferredModel):
    """One hop of a join path: the column whose values identify rows of the next table. The target is not named here -- the next step names it, and which of its columns holds row identity is already declared on it"""
    table: ID
    column: str

    @_signature_only
    def __init__(self, *, table: 'IDCoercible', column: 'str') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
from collections.abc import Iterable
from pydantic import ConfigDict
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class ProjectBlindInput(_DeferredModel):
    """Users to keep blind to a project's groups, or (unblinding, none named) everyone"""
    project: ID
    subs: tuple[ID, ...] | None = None

    @_signature_only
    def __init__(self, *, project: 'IDCoercible', subs: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
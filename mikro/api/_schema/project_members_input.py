from collections.abc import Iterable
from pydantic import ConfigDict
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class ProjectMembersInput(_DeferredModel):
    """Entities to add to a project, or take out of it"""
    project: ID
    entities: tuple[ID, ...]

    @_signature_only
    def __init__(self, *, project: 'IDCoercible', entities: 'Iterable[IDCoercible]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
from pydantic import ConfigDict
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .enums import AnnotationRelation

class AnnotationSourceInput(_DeferredModel):
    """One thing a new shape was made from: a shape and how, or (`judgedFrom`) a lens it was judged on"""
    annotation: ID | None = None
    relation: AnnotationRelation | None = None
    lens: ID | None = None
    role: str | None = None
    reason: str | None = None

    @_signature_only
    def __init__(self, *, annotation: 'IDCoercible | None'=None, relation: 'AnnotationRelation | None'=None, lens: 'IDCoercible | None'=None, role: 'str | None'=None, reason: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
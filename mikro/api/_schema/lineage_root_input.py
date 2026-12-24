from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .enums import LineageNodeKind

class LineageRootInput(BaseModel):
    """The node a lineage walk starts from"""
    kind: LineageNodeKind = Field(description='What the root is')
    id: ID = Field(description='Its ID')

    @_signature_only
    def __init__(self, *, kind: 'LineageNodeKind', id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
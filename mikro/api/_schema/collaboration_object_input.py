from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only

class CollaborationObjectInput(_DeferredModel):
    """An object to put in, or take out of, a collaboration"""
    collaboration: ID = Field(description="The collaboration's key (lok's)")
    identifier: str = Field(description='The structure the object is known by: @mikro/scene')
    object: ID = Field(description="The object's id")
    name: str | None = Field(default=None, description="The collaboration's name, kept here when this is the first thing put in")

    @_signature_only
    def __init__(self, *, collaboration: 'IDCoercible', identifier: 'str', object: 'IDCoercible', name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
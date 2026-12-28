from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only

class PlannedParticipantInput(_DeferredModel):
    """Who or what a plan will involve: an entity that exists, or `count` of a kind still to be made"""
    role: str = Field(description="Its role in the protocol; a planned measurement's targets: `target`")
    entity: ID | None = None
    kind: ID | None = None
    count: Annotated[int | None, GraphQLDefault('1'), BeforeValidator(_not_null)] = None
    'Default: 1'

    @_signature_only
    def __init__(self, *, role: 'str', entity: 'IDCoercible | None'=None, kind: 'IDCoercible | None'=None, count: 'int'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
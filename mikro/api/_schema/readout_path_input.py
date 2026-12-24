from collections.abc import Iterable
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _signature_only
from .enums import ReadoutPick
from .lineage_step_input import LineageStepInput

class ReadoutPathInput(_DeferredModel):
    """A readout's rows as a path: from the data that MEASURES each member's `feature`, down its lineage step by step (the lineage page's steps), to the table TABLE columns read -- a step's match, or the table a matched mask's labels key"""
    feature: Annotated[str | None, GraphQLDefault('general')] = Field(default=None, description="The member's feature whose measured data the path starts at")
    "The member's feature whose measured data the path starts at\nDefault: general"
    protocol: ID | None = Field(default=None, description='Only data recorded by a measurement following this protocol')
    steps: Annotated[tuple[LineageStepInput, ...] | None, GraphQLDefault('[]')] = None
    'Default: []'
    pick: Annotated[ReadoutPick | None, GraphQLDefault('ONLY')] = Field(default=None, description='Which table when the path ends at several: ONLY warns and reads none')
    'Which table when the path ends at several: ONLY warns and reads none\nDefault: ONLY'

    @_signature_only
    def __init__(self, *, feature: 'str | None'=None, protocol: 'IDCoercible | None'=None, steps: 'Iterable[LineageStepInput] | None'=None, pick: 'ReadoutPick | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
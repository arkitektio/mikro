from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .enums import EventCategory

class EntityGraphEventFilter(_DeferredModel):
    """Which events a walk goes through: participations, MADE_FROM and mentions of other events are left out"""
    categories: tuple[EventCategory, ...] | None = None
    from_: datetime | None = Field(validation_alias=AliasChoices('from_', 'from'), serialization_alias='from', default=None, description='Only events from then on (an event without a start, by when it was recorded)')
    to: datetime | None = Field(default=None, description='Only events before then')

    @_signature_only
    def __init__(self, *, categories: 'Iterable[EventCategory] | None'=None, from_: 'datetime | None'=None, to: 'datetime | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
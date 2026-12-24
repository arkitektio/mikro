from collections.abc import Iterable
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .enums import KindCategory, RoleDirection

class EntityGraphPartnerFilter(_DeferredModel):
    """Which partners a walk reaches: the participants an event leads to, and the other end of a MADE_FROM. Every set field must hold"""
    roles: tuple[str, ...] | None = Field(default=None, description='Only in these roles: `primary`, `slice`')
    directions: tuple[RoleDirection, ...] | None = Field(default=None, description='Only so: THROUGH and OUT leave out the reagents put in')
    categories: tuple[KindCategory, ...] | None = Field(default=None, description='Only entities of kinds of these categories')
    kinds: tuple[ID, ...] | None = Field(default=None, description='Only entities of these kinds')

    @_signature_only
    def __init__(self, *, roles: 'Iterable[str] | None'=None, directions: 'Iterable[RoleDirection] | None'=None, categories: 'Iterable[KindCategory] | None'=None, kinds: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
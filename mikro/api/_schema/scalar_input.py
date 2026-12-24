from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .derived_from_input import DerivedFromInput

class ScalarInput(_DeferredModel):
    """One value: a quantity (magnitude and unit) or a code, exactly one, and what it was computed from"""
    key: str
    magnitude: float | None = None
    unit: str | None = None
    code: str | None = None
    name: str | None = None
    supersedes: ID | None = None
    derived_from: tuple[DerivedFromInput, ...] | None = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    judged_from: tuple[DerivedFromInput, ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)

    @_signature_only
    def __init__(self, *, key: 'str', magnitude: 'float | None'=None, unit: 'str | None'=None, code: 'str | None'=None, name: 'str | None'=None, supersedes: 'IDCoercible | None'=None, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
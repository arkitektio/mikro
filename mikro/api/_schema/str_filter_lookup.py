from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only

class StrFilterLookup(_DeferredModel):
    """No documentation"""
    exact: str | None = None
    i_exact: str | None = Field(validation_alias=AliasChoices('i_exact', 'iExact'), serialization_alias='iExact', default=None)
    contains: str | None = None
    i_contains: str | None = Field(validation_alias=AliasChoices('i_contains', 'iContains'), serialization_alias='iContains', default=None)
    in_list: tuple[str, ...] | None = Field(validation_alias=AliasChoices('in_list', 'inList'), serialization_alias='inList', default=None)
    gt: str | None = None
    gte: str | None = None
    lt: str | None = None
    lte: str | None = None
    starts_with: str | None = Field(validation_alias=AliasChoices('starts_with', 'startsWith'), serialization_alias='startsWith', default=None)
    i_starts_with: str | None = Field(validation_alias=AliasChoices('i_starts_with', 'iStartsWith'), serialization_alias='iStartsWith', default=None)
    ends_with: str | None = Field(validation_alias=AliasChoices('ends_with', 'endsWith'), serialization_alias='endsWith', default=None)
    i_ends_with: str | None = Field(validation_alias=AliasChoices('i_ends_with', 'iEndsWith'), serialization_alias='iEndsWith', default=None)
    range: tuple[str, ...] | None = None
    is_null: bool | None = Field(validation_alias=AliasChoices('is_null', 'isNull'), serialization_alias='isNull', default=None)
    regex: str | None = None
    i_regex: str | None = Field(validation_alias=AliasChoices('i_regex', 'iRegex'), serialization_alias='iRegex', default=None)

    @_signature_only
    def __init__(self, *, exact: 'str | None'=None, i_exact: 'str | None'=None, contains: 'str | None'=None, i_contains: 'str | None'=None, in_list: 'Iterable[str] | None'=None, gt: 'str | None'=None, gte: 'str | None'=None, lt: 'str | None'=None, lte: 'str | None'=None, starts_with: 'str | None'=None, i_starts_with: 'str | None'=None, ends_with: 'str | None'=None, i_ends_with: 'str | None'=None, range: 'Iterable[str] | None'=None, is_null: 'bool | None'=None, regex: 'str | None'=None, i_regex: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
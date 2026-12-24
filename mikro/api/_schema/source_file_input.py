from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .enums import ValueRelation

class SourceFileInput(_DeferredModel):
    """One file this container was produced from -- the CZI a converter read to write these arrays, the CSV this table was loaded from. Recorded as a link between bytes and data, deliberately not as a coordinate-graph edge: a file has no space, so there is no map to state and `derivedFrom` is the wrong mechanism"""
    file: ID
    series_identifier: str | None = Field(validation_alias=AliasChoices('series_identifier', 'seriesIdentifier'), serialization_alias='seriesIdentifier', default=None)
    value_relation: ValueRelation | None = Field(validation_alias=AliasChoices('value_relation', 'valueRelation'), serialization_alias='valueRelation', default=None)

    @_signature_only
    def __init__(self, *, file: 'IDCoercible', series_identifier: 'str | None'=None, value_relation: 'ValueRelation | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
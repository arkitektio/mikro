from collections.abc import Iterable
from mikro.traits import SparseAxisInputTrait
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .identification_input import IdentificationInput

class SparseAxisInput(SparseAxisInputTrait, _DeferredModel):
    """One axis of a sparse matrix, and what its positions **are**. `identifiedBy` is a list because fan-in is real -- a nucleus mask and a cell mask may key the same axis, one edge each -- and it may not be empty: an axis nothing identifies is not a lax dataset, it is one no source could ever key. There is no `type` field: both axes of a sparse matrix enumerate and neither has a metric, so INDEX is the only thing it could ever be"""
    name: str
    identified_by: tuple[IdentificationInput, ...] = Field(validation_alias=AliasChoices('identified_by', 'identifiedBy'), serialization_alias='identifiedBy')
    long_name: str | None = Field(validation_alias=AliasChoices('long_name', 'longName'), serialization_alias='longName', default=None)
    description: str | None = None

    @_signature_only
    def __init__(self, *, name: 'str', identified_by: 'Iterable[IdentificationInput]', long_name: 'str | None'=None, description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
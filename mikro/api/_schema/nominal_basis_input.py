from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel
from .enums import KnownBy

class NominalBasisInput(_DeferredModel):
    """How one nominal value is known, where it was not read off the part"""
    of: str
    known_by: KnownBy = Field(validation_alias=AliasChoices('known_by', 'knownBy'), serialization_alias='knownBy')
    reason: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
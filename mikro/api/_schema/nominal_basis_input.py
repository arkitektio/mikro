from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from .enums import KnownBy

class NominalBasisInput(BaseModel):
    """How one nominal value is known, where it was not read off the part"""
    of: str
    known_by: KnownBy = Field(validation_alias=AliasChoices('known_by', 'knownBy'), serialization_alias='knownBy')
    reason: str | None = None
    model_config = ConfigDict(frozen=True, extra='forbid')
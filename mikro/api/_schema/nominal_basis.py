from mikro.traits import MikroFetchable
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal
from .documents import _fragment_NominalBasis
from .enums import KnownBy

class NominalBasis(MikroFetchable, BaseModel):
    """How one nominal value is known, where it was not read off the part"""
    typename: Literal['NominalBasis'] = Field(alias='__typename', default='NominalBasis', exclude=True)
    of: str
    known_by: KnownBy = Field(alias='knownBy')
    reason: str | None = Field(default=None)
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_NominalBasis
        name = 'NominalBasis'
        type = 'NominalBasis'
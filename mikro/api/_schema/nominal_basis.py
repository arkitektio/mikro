from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_NominalBasis
from .enums import KnownBy

class NominalBasis(MikroFetchable, _DeferredModel):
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
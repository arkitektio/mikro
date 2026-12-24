from collections.abc import Iterable
from pydantic import ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .nominal_basis_input import NominalBasisInput

class WaveplateNominalInput(_DeferredModel):
    """What WAVEPLATE is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    retardance: float | None = Field(default=None, description="Retardance in waves: a waveplate's, or a phase ring's")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, retardance: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
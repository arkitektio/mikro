from collections.abc import Iterable
from pydantic import ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .nominal_basis_input import NominalBasisInput

class SplitterNominalInput(_DeferredModel):
    """What BEAM_SPLITTER is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    reflects: float | None = Field(default=None, description='The fraction a splitter reflects, 0-1')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, reflects: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
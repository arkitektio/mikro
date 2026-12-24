from collections.abc import Iterable
from kanne.scalars import Length, LengthCoercible
from mikro.scalars import LengthRange
from pydantic import ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .nominal_basis_input import NominalBasisInput
from .spectrum_input import SpectrumInput

class FilterNominalInput(_DeferredModel):
    """What FILTER is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    bands: tuple['SpectrumInput', ...] | None = Field(default=None, description='What a filter lets through')
    material: str | None = Field(default=None, description="What an electron source's tip, an X-ray tube's anode or a filter's sheet is of, e.g. 'W'")
    thickness: Length | None = Field(default=None, description="How thick a filter's sheet is")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, bands: 'Iterable[SpectrumInput | LengthRange] | None'=None, material: 'str | None'=None, thickness: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
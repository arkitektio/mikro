from collections.abc import Iterable
from kanne.scalars import Length, LengthCoercible
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .nominal_basis_input import NominalBasisInput

class LensNominalInput(_DeferredModel):
    """What LENS is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    focal_length: Length | None = Field(validation_alias=AliasChoices('focal_length', 'focalLength'), serialization_alias='focalLength', default=None, description="A lens' focal length, of glass or an electron lens")
    numerical_aperture: float | None = Field(validation_alias=AliasChoices('numerical_aperture', 'numericalAperture'), serialization_alias='numericalAperture', default=None, description='Numerical aperture')
    magnification: float | None = Field(default=None, description="An objective's engraved magnification, or a camera adapter's")

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, focal_length: 'LengthCoercible | None'=None, numerical_aperture: 'float | None'=None, magnification: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
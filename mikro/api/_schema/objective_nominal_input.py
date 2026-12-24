from collections.abc import Iterable
from kanne.scalars import Length, LengthCoercible
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .nominal_basis_input import NominalBasisInput

class ObjectiveNominalInput(_DeferredModel):
    """What OBJECTIVE is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple[NominalBasisInput, ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    magnification: float | None = Field(default=None, description="An objective's engraved magnification, or a camera adapter's")
    design_tube_length: Length | None = Field(validation_alias=AliasChoices('design_tube_length', 'designTubeLength'), serialization_alias='designTubeLength', default=None, description="The tube lens an objective's magnification is engraved for, e.g. '200 mm'")
    numerical_aperture: float | None = Field(validation_alias=AliasChoices('numerical_aperture', 'numericalAperture'), serialization_alias='numericalAperture', default=None, description='Numerical aperture')
    immersion: str | None = Field(default=None, description='The medium an objective is made for')
    working_distance: Length | None = Field(validation_alias=AliasChoices('working_distance', 'workingDistance'), serialization_alias='workingDistance', default=None, description='Working distance')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, magnification: 'float | None'=None, design_tube_length: 'LengthCoercible | None'=None, numerical_aperture: 'float | None'=None, immersion: 'str | None'=None, working_distance: 'LengthCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
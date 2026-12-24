from collections.abc import Iterable
from kanne.scalars import Length, LengthCoercible
from pydantic import AliasChoices, ConfigDict, Field
from .base import _DeferredModel, _signature_only
from .enums import DetectorMode, DetectorType
from .nominal_basis_input import NominalBasisInput

class CameraNominalInput(_DeferredModel):
    """What CCD is sold as. Published for codegen; the wire type is the flat NominalInput"""
    basis: tuple['NominalBasisInput', ...] | None = Field(default=None, description='How some of these are known. Those it does not name, the part or its maker says')
    pixel_size: Length | None = Field(validation_alias=AliasChoices('pixel_size', 'pixelSize'), serialization_alias='pixelSize', default=None, description="A camera's or detector's physical pixel, unbinned")
    width: int | None = Field(default=None, description='Pixels across')
    height: int | None = Field(default=None, description='Pixels down')
    modes: tuple[DetectorMode, ...] | None = Field(default=None, description='The modes a detector or camera can work in. One: it can only ever work in that')
    detector_type: DetectorType | None = Field(validation_alias=AliasChoices('detector_type', 'detectorType'), serialization_alias='detectorType', default=None, description='How a detector or camera turns what hits it into a signal')

    @_signature_only
    def __init__(self, *, basis: 'Iterable[NominalBasisInput] | None'=None, pixel_size: 'LengthCoercible | None'=None, width: 'int | None'=None, height: 'int | None'=None, modes: 'Iterable[DetectorMode] | None'=None, detector_type: 'DetectorType | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
from collections.abc import Iterable
from kanne.scalars import GenericQuantity, GenericQuantityCoercible
from mikro.traits import RGBAColorInputTrait
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from .base import _signature_only
from .enums import ColorMap, PhasorColorMode, PhasorCursorKind
from .transfer_function_input import TransferFunctionInput

class PhasorCursorInput(RGBAColorInputTrait, BaseModel):
    """A region of phasor space, and the color the pixels falling inside it are painted. A color rule on the image, not a plot widget"""
    kind: PhasorCursorKind | None = None
    g: float | None = None
    s: float | None = None
    radius: float | None = None
    points: tuple[tuple[float, ...], ...] | None = None
    color: tuple[int, ...] | None = None
    label: str | None = None
    visible: bool | None = None

    @_signature_only
    def __init__(self, *, kind: 'PhasorCursorKind | None'=None, g: 'float | None'=None, s: 'float | None'=None, radius: 'float | None'=None, points: 'Iterable[Iterable[float]] | None'=None, color: 'Iterable[int] | None'=None, label: 'str | None'=None, visible: 'bool | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PhasorTransferInput(BaseModel):
    """How a phasor becomes the pixel's color: the transfer function of a phasor source"""
    mode: PhasorColorMode | None = None
    min: GenericQuantity | None = None
    max: GenericQuantity | None = None
    colormap: ColorMap | None = None
    weight_by_intensity: bool | None = Field(validation_alias=AliasChoices('weight_by_intensity', 'weightByIntensity'), serialization_alias='weightByIntensity', default=None)
    intensity: 'TransferFunctionInput | None' = None
    cursors: tuple[PhasorCursorInput, ...] | None = None

    @_signature_only
    def __init__(self, *, mode: 'PhasorColorMode | None'=None, min: 'GenericQuantityCoercible | None'=None, max: 'GenericQuantityCoercible | None'=None, colormap: 'ColorMap | None'=None, weight_by_intensity: 'bool | None'=None, intensity: 'TransferFunctionInput | None'=None, cursors: 'Iterable[PhasorCursorInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
PhasorTransferInput.model_rebuild()
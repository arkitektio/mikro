from mikro.traits import SparseColorByInputTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Literal
from .base import _DeferredModel, _signature_only
from .enums import ColorMap

class SparseColorByInput(SparseColorByInputTrait, _DeferredModel):
    """The fields a SPARSE member of a colour picker entry reads. Published for codegen; the wire type is the flat LabelColorByInput / MeshColorByInput / NetworkColorByInput"""
    kind: Literal['SPARSE'] = Field(default='SPARSE')
    colormap: ColorMap | None = None
    min: float | None = None
    max: float | None = None
    label: str | None = None
    lens: ID

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['SPARSE']"='SPARSE', colormap: 'ColorMap | None'=None, min: 'float | None'=None, max: 'float | None'=None, label: 'str | None'=None, lens: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
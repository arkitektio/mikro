from mikro.traits import GraphColorByInputTrait
from pydantic import BeforeValidator, ConfigDict, Field
from typing import Annotated, Literal
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .column_color_by_input import ColumnColorByInput
from .enums import ColorMap, GraphTarget
from .sparse_color_by_input import SparseColorByInput

class GraphColorByInput(GraphColorByInputTrait, _DeferredModel):
    """The fields a GRAPH member of a colour picker entry reads: a per-node value the network collection itself carries. Published for codegen; the wire type is the flat NetworkColorByInput -- and only that one, because a mask and a mesh have no per-node values to read"""
    kind: Literal['GRAPH'] = Field(default='GRAPH')
    colormap: ColorMap | None = None
    min: float | None = None
    max: float | None = None
    label: str | None = None
    attribute: str
    target: Annotated[GraphTarget | None, GraphQLDefault('NODE'), BeforeValidator(_not_null)] = None
    'Default: NODE'

    def model_post_init(self, context: object, /) -> None:
        self.__pydantic_fields_set__.update({'kind'})

    @_signature_only
    def __init__(self, *, kind: "Literal['GRAPH']"='GRAPH', colormap: 'ColorMap | None'=None, min: 'float | None'=None, max: 'float | None'=None, label: 'str | None'=None, attribute: 'str', target: 'GraphTarget'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
NetworkColorByInput = Annotated[ColumnColorByInput | GraphColorByInput | SparseColorByInput, Field(discriminator='kind')]
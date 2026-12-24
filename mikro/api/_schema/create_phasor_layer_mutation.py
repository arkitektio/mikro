from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_Layer
from .enums import Blending
from .layer_phasor_layer import LayerPhasorLayer
from .phasor_transfer_input import PhasorTransferInput

class CreatePhasorLayerInput(BaseModel):
    """Create a layer that reduces one axis of a lens to a phasor and colors each pixel by it -- a lifetime overlay over a FLIM cube, or a spectral one over a hyperspectral cube"""
    lens: ID
    scene: ID
    phasor_axis: str | None = Field(validation_alias=AliasChoices('phasor_axis', 'phasorAxis'), serialization_alias='phasorAxis', default=None)
    harmonic: int | None = None
    transfer: 'PhasorTransferInput | None' = None
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', scene: 'IDCoercible', phasor_axis: 'str | None'=None, harmonic: 'int | None'=None, transfer: 'PhasorTransferInput | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreatePhasorLayerMutation(BaseModel):
    """No documentation found for this operation."""
    create_phasor_layer: LayerPhasorLayer = Field(alias='createPhasorLayer')
    'Create a phasor layer, reducing one axis of a lens to a phasor and coloring each pixel by it: a lifetime overlay over a FLIM (microtime) cube, or a spectral one over a hyperspectral cube. For a phasor composited *with* an ordinary intensity channel, use createLayer with a PhasorNode in the graph'

    class Arguments(BaseModel):
        input: CreatePhasorLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation CreatePhasorLayer($input: CreatePhasorLayerInput!) {\n  createPhasorLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
CreatePhasorLayerInput.model_rebuild()
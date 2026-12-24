from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_Layer
from .enums import Blending, ProjectionMode
from .layer_image_layer import LayerImageLayer
from .phasor_transfer_input import PhasorTransferInput
from .transfer_function_input import TransferFunctionInput

class CreateLayerInput(BaseModel):
    """Input for creating an image layer: an array lens drawn through a composable render graph"""
    lens: ID
    scene: ID
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None
    render_graph: 'LayerRenderGraphInput' = Field(validation_alias=AliasChoices('render_graph', 'renderGraph'), serialization_alias='renderGraph')

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', scene: 'IDCoercible', blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, render_graph: 'LayerRenderGraphInput') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LayerNodeInput(BaseModel):
    """A node in a layer's internal render graph. A 'channel' node samples one single-channel lens through a transfer function; a 'phasor' node reduces an axis to a phasor and colors the pixel by it; a 'blend' node composites its children; a 'projection' node projects theirs over z."""
    kind: str
    label: str | None = None
    lens: ID | None = None
    visible: bool | None = None
    transfer: 'TransferFunctionInput | None' = None
    blending: Blending | None = None
    mode: ProjectionMode | None = None
    phasor_axis: str | None = Field(validation_alias=AliasChoices('phasor_axis', 'phasorAxis'), serialization_alias='phasorAxis', default=None)
    harmonic: int | None = None
    phasor_transfer: 'PhasorTransferInput | None' = Field(validation_alias=AliasChoices('phasor_transfer', 'phasorTransfer'), serialization_alias='phasorTransfer', default=None)
    children: tuple['LayerNodeInput', ...] | None = None

    @_signature_only
    def __init__(self, *, kind: 'str', label: 'str | None'=None, lens: 'IDCoercible | None'=None, visible: 'bool | None'=None, transfer: 'TransferFunctionInput | None'=None, blending: 'Blending | None'=None, mode: 'ProjectionMode | None'=None, phasor_axis: 'str | None'=None, harmonic: 'int | None'=None, phasor_transfer: 'PhasorTransferInput | None'=None, children: 'Iterable[LayerNodeInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LayerRenderGraphInput(BaseModel):
    """The composable render recipe inside a single layer, rooted at a blend node"""
    root: LayerNodeInput
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateLayerMutation(BaseModel):
    """No documentation found for this operation."""
    create_layer: LayerImageLayer = Field(alias='createLayer')
    'Create a general image layer: array (lens) data rendered through a composable render graph. The kind for a layer that actually composites -- several channels together, an authored transfer curve, a tint, per-channel opacity. For a recipe of fixed shape, createIntensityLayer, createRgbLayer, createVolumeLayer and createPhasorLayer make a layer of that kind, whose settings are fields rather than a tree'

    class Arguments(BaseModel):
        input: CreateLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation CreateLayer($input: CreateLayerInput!) {\n  createLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
CreateLayerInput.model_rebuild()
LayerNodeInput.model_rebuild()
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_Layer
from .label_render_input import LabelRenderInput
from .layer_label_layer import LayerLabelLayer

class CreateLabelLayerInput(BaseModel):
    """Create a label layer that renders an instance / segmentation map: an array whose values are discrete object ids"""
    lens: ID
    scene: ID
    render: 'LabelRenderInput | None' = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', scene: 'IDCoercible', render: 'LabelRenderInput | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateLabelLayerMutation(BaseModel):
    """No documentation found for this operation."""
    create_label_layer: LayerLabelLayer = Field(alias='createLabelLayer')
    "Create a label layer that renders an instance / segmentation map -- an array whose values are discrete object ids. Its own layer kind, not an image layer: ids take a hashed colour, a transparent background value and an optional `colorBy` over the table they key into, and none of an image's contrast limits, gamma or colormaps"

    class Arguments(BaseModel):
        input: CreateLabelLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation CreateLabelLayer($input: CreateLabelLayerInput!) {\n  createLabelLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
CreateLabelLayerInput.model_rebuild()
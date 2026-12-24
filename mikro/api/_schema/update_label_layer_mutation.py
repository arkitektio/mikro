from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Layer
from .label_render_input import LabelRenderInput
from .layer_label_layer import LayerLabelLayer

class UpdateLabelLayerInput(_DeferredModel):
    """Update a label layer's render settings. Every field is a patch: what is not sent keeps its current value"""
    id: ID
    render: LabelRenderInput | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', render: 'LabelRenderInput | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateLabelLayerMutation(_DeferredModel):
    """ Retune a label layer after creation -- above all, switch or republish its colour picker.
 The server has had this mutation since the picker landed; no document ever asked for it,
 which is why a label layer's colouring was write-once-at-create from Python."""
    update_label_layer: LayerLabelLayer = Field(alias='updateLabelLayer')
    "Update a label layer's render settings -- the selection, contour, hashing seed or `colorBy`. A patch: what is not sent keeps its current value"

    class Arguments(_DeferredModel):
        input: UpdateLabelLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation UpdateLabelLayer($input: UpdateLabelLayerInput!) {\n  updateLabelLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Layer
from .enums import Blending
from .label_color_by_input import LabelColorByInput
from .layer_annotation_layer import LayerAnnotationLayer

class UpdateAnnotationLayerInput(_DeferredModel):
    """Retune how an annotation layer is drawn. A patch: an omitted field keeps its value, an explicit `null` on `activeColorBy` draws no colouring"""
    id: ID = Field(description='The ID of the annotation layer to update')
    color_bys: tuple[LabelColorByInput, ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None, description='Replaces the published picker wholesale. Pass `[]` to remove every colouring')
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None, description='Which entry of `colorBys` is drawn. `null` draws none; omit to leave the choice alone. A new, shorter `colorBys` that loses the active entry draws none')
    blending: Blending | None = Field(default=None, description='Layer-level blend mode')
    opacity: float | None = Field(default=None, description='Layer alpha, from 0 (transparent) to 1 (opaque)')
    visible: bool | None = Field(default=None, description='Whether the layer participates in compositing')
    order: int | None = Field(default=None, description='Explicit z-index for back-to-front compositing')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', color_bys: 'Iterable[LabelColorByInput] | None'=None, active_color_by: 'int | None'=None, blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateAnnotationLayerMutation(_DeferredModel):
    """ Switch or republish its colour picker; `[]` clears, an omitted field leaves alone."""
    update_annotation_layer: LayerAnnotationLayer = Field(alias='updateAnnotationLayer')
    'Retune how an annotation layer is drawn: its colour picker over the tables the collection keys, and its compositing. A patch -- an omitted field keeps its value'

    class Arguments(_DeferredModel):
        input: UpdateAnnotationLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation UpdateAnnotationLayer($input: UpdateAnnotationLayerInput!) {\n  updateAnnotationLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
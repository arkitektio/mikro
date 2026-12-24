from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_Layer
from .enums import Blending
from .label_color_by_input import LabelColorByInput
from .layer_annotation_layer import LayerAnnotationLayer

class CreateAnnotationLayerInput(BaseModel):
    """Create a layer that renders an annotation collection's drawn shapes in a scene. The collection's own coordinate system is the layer's space, so it must already have a path to the scene's world"""
    scene: ID
    lens: ID
    blending: Blending | None = None
    opacity: float | None = None
    visible: bool | None = None
    order: int | None = None
    color_bys: tuple['LabelColorByInput', ...] | None = Field(validation_alias=AliasChoices('color_bys', 'colorBys'), serialization_alias='colorBys', default=None)
    active_color_by: int | None = Field(validation_alias=AliasChoices('active_color_by', 'activeColorBy'), serialization_alias='activeColorBy', default=None)

    @_signature_only
    def __init__(self, *, scene: 'IDCoercible', lens: 'IDCoercible', blending: 'Blending | None'=None, opacity: 'float | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, color_bys: 'Iterable[LabelColorByInput] | None'=None, active_color_by: 'int | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateAnnotationLayerMutation(BaseModel):
    """ An annotation collection in another scene, optionally coloured by a table it keys."""
    create_annotation_layer: LayerAnnotationLayer = Field(alias='createAnnotationLayer')
    "Create a layer that renders an annotation collection's drawn shapes in a scene. The explicit path for a second scene: the collection's system must already be registered into that scene's world"

    class Arguments(BaseModel):
        input: CreateAnnotationLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'mutation CreateAnnotationLayer($input: CreateAnnotationLayerInput!) {\n  createAnnotationLayer(input: $input) {\n    ...Layer\n    __typename\n  }\n}'))
CreateAnnotationLayerInput.model_rebuild()
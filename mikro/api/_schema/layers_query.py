from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Layer
from .enums import BlendingChoices, LayerKindChoices
from .layer_annotation_layer import LayerAnnotationLayer
from .layer_catch import LayerCatch
from .layer_fixture_layer import LayerFixtureLayer
from .layer_image_layer import LayerImageLayer
from .layer_intensity_layer import LayerIntensityLayer
from .layer_label_layer import LayerLabelLayer
from .layer_mesh_layer import LayerMeshLayer
from .layer_network_layer import LayerNetworkLayer
from .layer_phasor_layer import LayerPhasorLayer
from .layer_point_layer import LayerPointLayer
from .layer_rgb_layer import LayerRgbLayer
from .layer_track_layer import LayerTrackLayer
from .layer_vector_layer import LayerVectorLayer
from .offset_pagination_input import OffsetPaginationInput

class LayerFilter(_DeferredModel):
    """No documentation"""
    created_with_app: str | None = Field(validation_alias=AliasChoices('created_with_app', 'createdWithApp'), serialization_alias='createdWithApp', default=None, description="Filter by the app it was made with (its identifier, e.g. 'openuc'): through one of the app's clients, by a task or not")
    ids: tuple[ID, ...] | None = Field(default=None, description='Filter by list of IDs')
    in_collaboration: ID | None = Field(validation_alias=AliasChoices('in_collaboration', 'inCollaboration'), serialization_alias='inCollaboration', default=None, description='Only what is in this collaboration (its key): put in, or part of what was')
    created_under: ID | None = Field(validation_alias=AliasChoices('created_under', 'createdUnder'), serialization_alias='createdUnder', default=None, description='Only what the workflow (its root task id) created')
    id: ID | None = None
    kind: LayerKindChoices | None = None
    blending: BlendingChoices | None = None
    and_: 'LayerFilter | None' = Field(validation_alias=AliasChoices('and_', 'AND'), serialization_alias='AND', default=None)
    or_: 'LayerFilter | None' = Field(validation_alias=AliasChoices('or_', 'OR'), serialization_alias='OR', default=None)
    not_: 'LayerFilter | None' = Field(validation_alias=AliasChoices('not_', 'NOT'), serialization_alias='NOT', default=None)
    distinct: bool | None = Field(validation_alias=AliasChoices('distinct', 'DISTINCT'), serialization_alias='DISTINCT', default=None)
    scene: ID | None = Field(default=None, description='Filter by the scene this layer is placed in')
    lens: ID | None = Field(default=None, description='Filter image layers by the lens they render')

    @_signature_only
    def __init__(self, *, created_with_app: 'str | None'=None, ids: 'Iterable[IDCoercible] | None'=None, in_collaboration: 'IDCoercible | None'=None, created_under: 'IDCoercible | None'=None, id: 'IDCoercible | None'=None, kind: 'LayerKindChoices | None'=None, blending: 'BlendingChoices | None'=None, and_: 'LayerFilter | None'=None, or_: 'LayerFilter | None'=None, not_: 'LayerFilter | None'=None, distinct: 'bool | None'=None, scene: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class LayersQueryLayersBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class LayersQueryLayersBaseAnnotationLayer(LayerAnnotationLayer, LayersQueryLayersBase, _DeferredModel):
    typename: Literal['AnnotationLayer'] = Field(alias='__typename', default='AnnotationLayer', exclude=True)

class LayersQueryLayersBaseFixtureLayer(LayerFixtureLayer, LayersQueryLayersBase, _DeferredModel):
    typename: Literal['FixtureLayer'] = Field(alias='__typename', default='FixtureLayer', exclude=True)

class LayersQueryLayersBaseImageLayer(LayerImageLayer, LayersQueryLayersBase, _DeferredModel):
    typename: Literal['ImageLayer'] = Field(alias='__typename', default='ImageLayer', exclude=True)

class LayersQueryLayersBaseIntensityLayer(LayerIntensityLayer, LayersQueryLayersBase, _DeferredModel):
    typename: Literal['IntensityLayer'] = Field(alias='__typename', default='IntensityLayer', exclude=True)

class LayersQueryLayersBaseLabelLayer(LayerLabelLayer, LayersQueryLayersBase, _DeferredModel):
    typename: Literal['LabelLayer'] = Field(alias='__typename', default='LabelLayer', exclude=True)

class LayersQueryLayersBaseMeshLayer(LayerMeshLayer, LayersQueryLayersBase, _DeferredModel):
    typename: Literal['MeshLayer'] = Field(alias='__typename', default='MeshLayer', exclude=True)

class LayersQueryLayersBaseNetworkLayer(LayerNetworkLayer, LayersQueryLayersBase, _DeferredModel):
    typename: Literal['NetworkLayer'] = Field(alias='__typename', default='NetworkLayer', exclude=True)

class LayersQueryLayersBasePhasorLayer(LayerPhasorLayer, LayersQueryLayersBase, _DeferredModel):
    typename: Literal['PhasorLayer'] = Field(alias='__typename', default='PhasorLayer', exclude=True)

class LayersQueryLayersBasePointLayer(LayerPointLayer, LayersQueryLayersBase, _DeferredModel):
    typename: Literal['PointLayer'] = Field(alias='__typename', default='PointLayer', exclude=True)

class LayersQueryLayersBaseRgbLayer(LayerRgbLayer, LayersQueryLayersBase, _DeferredModel):
    typename: Literal['RgbLayer'] = Field(alias='__typename', default='RgbLayer', exclude=True)

class LayersQueryLayersBaseTrackLayer(LayerTrackLayer, LayersQueryLayersBase, _DeferredModel):
    typename: Literal['TrackLayer'] = Field(alias='__typename', default='TrackLayer', exclude=True)

class LayersQueryLayersBaseVectorLayer(LayerVectorLayer, LayersQueryLayersBase, _DeferredModel):
    typename: Literal['VectorLayer'] = Field(alias='__typename', default='VectorLayer', exclude=True)

class LayersQueryLayersBaseCatchAll(LayerCatch, LayersQueryLayersBase, _DeferredModel):
    """Catch all class for LayersQueryLayersBase"""
    typename: str = Field(alias='__typename', exclude=True)

class LayersQuery(_DeferredModel):
    """ No `ordering` variable, matching every other list query here: turms cannot parse a list
 literal as a variable default, and the server's `ordering` already defaults to `[]`."""
    layers: tuple[Annotated[LayersQueryLayersBaseAnnotationLayer | LayersQueryLayersBaseFixtureLayer | LayersQueryLayersBaseImageLayer | LayersQueryLayersBaseIntensityLayer | LayersQueryLayersBaseLabelLayer | LayersQueryLayersBaseMeshLayer | LayersQueryLayersBaseNetworkLayer | LayersQueryLayersBasePhasorLayer | LayersQueryLayersBasePointLayer | LayersQueryLayersBaseRgbLayer | LayersQueryLayersBaseTrackLayer | LayersQueryLayersBaseVectorLayer, Field(discriminator='typename')] | LayersQueryLayersBaseCatchAll, ...]
    'List layers placed in scenes (a heterogeneous list of layer kinds)'

    class Arguments(_DeferredModel):
        filters: LayerFilter | None = Field(default=None)
        pagination: OffsetPaginationInput | None = Field(default=None)

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'query Layers($filters: LayerFilter, $pagination: OffsetPaginationInput) {\n  layers(filters: $filters, pagination: $pagination) {\n    ...Layer\n    __typename\n  }\n}'))
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Literal
from .documents import _fragment_Layer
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

class GetLayerQueryLayerBase(BaseModel):
    pass
    model_config = ConfigDict(frozen=True)

class GetLayerQueryLayerBaseAnnotationLayer(LayerAnnotationLayer, GetLayerQueryLayerBase, BaseModel):
    typename: Literal['AnnotationLayer'] = Field(alias='__typename', default='AnnotationLayer', exclude=True)

class GetLayerQueryLayerBaseFixtureLayer(LayerFixtureLayer, GetLayerQueryLayerBase, BaseModel):
    typename: Literal['FixtureLayer'] = Field(alias='__typename', default='FixtureLayer', exclude=True)

class GetLayerQueryLayerBaseImageLayer(LayerImageLayer, GetLayerQueryLayerBase, BaseModel):
    typename: Literal['ImageLayer'] = Field(alias='__typename', default='ImageLayer', exclude=True)

class GetLayerQueryLayerBaseIntensityLayer(LayerIntensityLayer, GetLayerQueryLayerBase, BaseModel):
    typename: Literal['IntensityLayer'] = Field(alias='__typename', default='IntensityLayer', exclude=True)

class GetLayerQueryLayerBaseLabelLayer(LayerLabelLayer, GetLayerQueryLayerBase, BaseModel):
    typename: Literal['LabelLayer'] = Field(alias='__typename', default='LabelLayer', exclude=True)

class GetLayerQueryLayerBaseMeshLayer(LayerMeshLayer, GetLayerQueryLayerBase, BaseModel):
    typename: Literal['MeshLayer'] = Field(alias='__typename', default='MeshLayer', exclude=True)

class GetLayerQueryLayerBaseNetworkLayer(LayerNetworkLayer, GetLayerQueryLayerBase, BaseModel):
    typename: Literal['NetworkLayer'] = Field(alias='__typename', default='NetworkLayer', exclude=True)

class GetLayerQueryLayerBasePhasorLayer(LayerPhasorLayer, GetLayerQueryLayerBase, BaseModel):
    typename: Literal['PhasorLayer'] = Field(alias='__typename', default='PhasorLayer', exclude=True)

class GetLayerQueryLayerBasePointLayer(LayerPointLayer, GetLayerQueryLayerBase, BaseModel):
    typename: Literal['PointLayer'] = Field(alias='__typename', default='PointLayer', exclude=True)

class GetLayerQueryLayerBaseRgbLayer(LayerRgbLayer, GetLayerQueryLayerBase, BaseModel):
    typename: Literal['RgbLayer'] = Field(alias='__typename', default='RgbLayer', exclude=True)

class GetLayerQueryLayerBaseTrackLayer(LayerTrackLayer, GetLayerQueryLayerBase, BaseModel):
    typename: Literal['TrackLayer'] = Field(alias='__typename', default='TrackLayer', exclude=True)

class GetLayerQueryLayerBaseVectorLayer(LayerVectorLayer, GetLayerQueryLayerBase, BaseModel):
    typename: Literal['VectorLayer'] = Field(alias='__typename', default='VectorLayer', exclude=True)

class GetLayerQueryLayerBaseCatchAll(LayerCatch, GetLayerQueryLayerBase, BaseModel):
    """Catch all class for GetLayerQueryLayerBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GetLayerQuery(BaseModel):
    """ Read a layer back. The server has had `layer` and `layers` all along; no document ever
 asked for them, so the only way to see a layer's current picker from Python was to fire
 `updateLabelLayer` with an empty payload and read the mutation's return value -- a write
 used as a read, which `sparse_live.py` did precisely because this file was missing."""
    layer: Annotated[GetLayerQueryLayerBaseAnnotationLayer | GetLayerQueryLayerBaseFixtureLayer | GetLayerQueryLayerBaseImageLayer | GetLayerQueryLayerBaseIntensityLayer | GetLayerQueryLayerBaseLabelLayer | GetLayerQueryLayerBaseMeshLayer | GetLayerQueryLayerBaseNetworkLayer | GetLayerQueryLayerBasePhasorLayer | GetLayerQueryLayerBasePointLayer | GetLayerQueryLayerBaseRgbLayer | GetLayerQueryLayerBaseTrackLayer | GetLayerQueryLayerBaseVectorLayer, Field(discriminator='typename')] | GetLayerQueryLayerBaseCatchAll
    'Get a single layer by ID'

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Layer, 'query GetLayer($id: ID!) {\n  layer(id: $id) {\n    ...Layer\n    __typename\n  }\n}'))
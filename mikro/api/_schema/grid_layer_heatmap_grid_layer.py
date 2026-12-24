from mikro.traits import Lensable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import _DeferredModel
from .grid_layer_base import GridLayerBase

class GridLayerHeatmapLensBase(_DeferredModel):
    id: ID
    name: str | None = Field(default=None)
    "What this selection is called, or null when nothing names it: the labels at the positions it pins (a person's `setPositionLabel` over a LABEL fact over an anchor's channel label) and the name of the annotation it was cut to, e.g. 'GFP · nucleus 3'. Derived and kept by the server, never set: naming channel 1 names every lens through channel 1. No part of the lens' identity, which is its container and its selection. `nameAnchors` says where it comes from"
    model_config = ConfigDict(frozen=True)

class GridLayerHeatmapLensBaseAnnotationLens(GridLayerHeatmapLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/annotationlens']] = '@mikro/annotationlens'
    typename: Literal['AnnotationLens'] = Field(alias='__typename', default='AnnotationLens', exclude=True)

class GridLayerHeatmapLensBaseArrayLens(GridLayerHeatmapLensBase, Lensable, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraylens']] = '@mikro/arraylens'
    typename: Literal['ArrayLens'] = Field(alias='__typename', default='ArrayLens', exclude=True)

class GridLayerHeatmapLensBaseFixtureLens(GridLayerHeatmapLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/fixturelens']] = '@mikro/fixturelens'
    typename: Literal['FixtureLens'] = Field(alias='__typename', default='FixtureLens', exclude=True)

class GridLayerHeatmapLensBaseMeshLens(GridLayerHeatmapLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/meshlens']] = '@mikro/meshlens'
    typename: Literal['MeshLens'] = Field(alias='__typename', default='MeshLens', exclude=True)

class GridLayerHeatmapLensBaseNetworkLens(GridLayerHeatmapLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/networklens']] = '@mikro/networklens'
    typename: Literal['NetworkLens'] = Field(alias='__typename', default='NetworkLens', exclude=True)

class GridLayerHeatmapLensBaseSparseLens(GridLayerHeatmapLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/sparselens']] = '@mikro/sparselens'
    typename: Literal['SparseLens'] = Field(alias='__typename', default='SparseLens', exclude=True)

class GridLayerHeatmapLensBaseTableLens(GridLayerHeatmapLensBase, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/tablelens']] = '@mikro/tablelens'
    typename: Literal['TableLens'] = Field(alias='__typename', default='TableLens', exclude=True)

class GridLayerHeatmapLensBaseCatchAll(GridLayerHeatmapLensBase, _DeferredModel):
    """Catch all class for GridLayerHeatmapLensBase"""
    typename: str = Field(alias='__typename', exclude=True)

class GridLayerHeatmapGridLayer(GridLayerBase, _DeferredModel):
    """A layer that draws an array or a sparse matrix as a heatmap: its lens leaves free exactly the grid's axes, and each position is a cell coloured by the value there. Example: a sparse matrix of genes against cells, read through its whole lens"""
    typename: Literal['HeatmapGridLayer'] = Field(alias='__typename', default='HeatmapGridLayer', exclude=True)
    heatmap_lens: Annotated[GridLayerHeatmapLensBaseAnnotationLens | GridLayerHeatmapLensBaseArrayLens | GridLayerHeatmapLensBaseFixtureLens | GridLayerHeatmapLensBaseMeshLens | GridLayerHeatmapLensBaseNetworkLens | GridLayerHeatmapLensBaseSparseLens | GridLayerHeatmapLensBaseTableLens, Field(discriminator='typename')] | GridLayerHeatmapLensBaseCatchAll = Field(alias='heatmapLens')
    'The array or sparse lens whose values are drawn'
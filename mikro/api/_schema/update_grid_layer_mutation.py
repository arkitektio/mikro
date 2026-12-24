from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, Literal
from .base import _DeferredModel, _signature_only
from .documents import _fragment_GridLayer
from .enums import ColorMap
from .grid_layer_catch import GridLayerCatch
from .grid_layer_cells_grid_layer import GridLayerCellsGridLayer
from .grid_layer_heatmap_grid_layer import GridLayerHeatmapGridLayer

class UpdateGridLayerInput(_DeferredModel):
    """Input for restyling a grid layer. View state only: what it reads is fixed at creation, and where it sits is the graph's"""
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None
    colormap: ColorMap | None = None
    min: float | None = None
    max: float | None = None
    id: ID

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None, colormap: 'ColorMap | None'=None, min: 'float | None'=None, max: 'float | None'=None, id: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateGridLayerMutationUpdateGridLayerBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class UpdateGridLayerMutationUpdateGridLayerBaseCellsGridLayer(GridLayerCellsGridLayer, UpdateGridLayerMutationUpdateGridLayerBase, _DeferredModel):
    typename: Literal['CellsGridLayer'] = Field(alias='__typename', default='CellsGridLayer', exclude=True)

class UpdateGridLayerMutationUpdateGridLayerBaseHeatmapGridLayer(GridLayerHeatmapGridLayer, UpdateGridLayerMutationUpdateGridLayerBase, _DeferredModel):
    typename: Literal['HeatmapGridLayer'] = Field(alias='__typename', default='HeatmapGridLayer', exclude=True)

class UpdateGridLayerMutationUpdateGridLayerBaseCatchAll(GridLayerCatch, UpdateGridLayerMutationUpdateGridLayerBase, _DeferredModel):
    """Catch all class for UpdateGridLayerMutationUpdateGridLayerBase"""
    typename: str = Field(alias='__typename', exclude=True)

class UpdateGridLayerMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_grid_layer: Annotated[UpdateGridLayerMutationUpdateGridLayerBaseCellsGridLayer | UpdateGridLayerMutationUpdateGridLayerBaseHeatmapGridLayer, Field(discriminator='typename')] | UpdateGridLayerMutationUpdateGridLayerBaseCatchAll = Field(alias='updateGridLayer')
    'Restyle a grid layer. View state only'

    class Arguments(_DeferredModel):
        input: UpdateGridLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_GridLayer, 'mutation UpdateGridLayer($input: UpdateGridLayerInput!) {\n  updateGridLayer(input: $input) {\n    ...GridLayer\n    __typename\n  }\n}'))
from mikro.traits import ChartTrait, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, Any, ClassVar, Literal
from .axis import Axis
from .base import _DeferredModel
from .chart_layer_annotation_chart_layer import ChartLayerAnnotationChartLayer
from .chart_layer_catch import ChartLayerCatch
from .chart_layer_distribution_chart_layer import ChartLayerDistributionChartLayer
from .chart_layer_points_chart_layer import ChartLayerPointsChartLayer
from .chart_layer_series_chart_layer import ChartLayerSeriesChartLayer
from .chart_layer_trace_chart_layer import ChartLayerTraceChartLayer
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Axis, _fragment_Chart, _fragment_ChartLayer, _fragment_CoordinateSystem
from .enums import ChartLayout

class ChartLayersBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class ChartLayersBaseAnnotationChartLayer(ChartLayerAnnotationChartLayer, ChartLayersBase, _DeferredModel):
    typename: Literal['AnnotationChartLayer'] = Field(alias='__typename', default='AnnotationChartLayer', exclude=True)

class ChartLayersBaseDistributionChartLayer(ChartLayerDistributionChartLayer, ChartLayersBase, _DeferredModel):
    typename: Literal['DistributionChartLayer'] = Field(alias='__typename', default='DistributionChartLayer', exclude=True)

class ChartLayersBasePointsChartLayer(ChartLayerPointsChartLayer, ChartLayersBase, _DeferredModel):
    typename: Literal['PointsChartLayer'] = Field(alias='__typename', default='PointsChartLayer', exclude=True)

class ChartLayersBaseSeriesChartLayer(ChartLayerSeriesChartLayer, ChartLayersBase, _DeferredModel):
    typename: Literal['SeriesChartLayer'] = Field(alias='__typename', default='SeriesChartLayer', exclude=True)

class ChartLayersBaseTraceChartLayer(ChartLayerTraceChartLayer, ChartLayersBase, _DeferredModel):
    typename: Literal['TraceChartLayer'] = Field(alias='__typename', default='TraceChartLayer', exclude=True)

class ChartLayersBaseCatchAll(ChartLayerCatch, ChartLayersBase, _DeferredModel):
    """Catch all class for ChartLayersBase"""
    typename: str = Field(alias='__typename', exclude=True)

class Chart(ChartTrait, MikroFetchable, _DeferredModel):
    """A composition that shows **how much**: values drawn as position. The counterpart of a scene, which shows **where**: in a scene every screen axis is a world axis, data is placed by the graph's edges and values are drawn as appearance (a colour, a size); in a chart at most one axis is drawn from the world and every other position is a value. Every chart has a world -- the domain its layers' rows live in -- and every layer is placed into it. An **AXIS** chart draws its world, one metric axis with a unit, and lays TRACE, SERIES and ANNOTATION layers along it: a timelapse's intensity against `t`. A **VALUES** chart does not draw its world, which says whose rows -- a table's space, usually its INDEX axis -- and its POINTS and DISTRIBUTION layers draw those rows at the values of the columns they name: nuclei at `area` against `volume`, a histogram of `area` per `condition`. Two layers in one VALUES world are about the same rows (a table and the PCA derived from it). The same table lens may be drawn as a scene, at its `(y, x)` coloured by `area`, and as a chart at `(area, volume)`. A chart names data through lenses and owns none of it; if rotating its view would mix units, it is a chart, and if it would not, a scene"""
    __identifier__: ClassVar[Literal['@mikro/chart']] = '@mikro/chart'
    typename: Literal['Chart'] = Field(alias='__typename', default='Chart', exclude=True)
    descriptors: Any
    "This object's descriptors, a flat mapping of key to value: the facts about it that an action's port can `require` and a trigger can test (e.g. `@mikro/n_channels`). The keys are the ones mikro declares for this structure, and the values are the ones a signal about the object carries. Empty for a structure that declares none"
    id: ID
    name: str
    description: str | None = Field(default=None)
    layout: ChartLayout
    'How the layers share the screen, remembered with the chart: STACKED (one row or panel each), SHARED (overlaid where they read their axes alike) or OVERLAY (every along-axis layer in one plot)'
    axis: Axis | None = Field(default=None)
    "The one measured axis this chart's along-axis layers (TRACE, SERIES, ANNOTATION) are laid along: its name, its type and its unit -- the world's only axis, repeated so a client need not unwrap a list of one. Null when the world is not one measured axis, and then only value layers can be drawn here. A renderer reads it to know whether an axis panel exists before any layer does"
    world_coordinate_system: CoordinateSystem = Field(alias='worldCoordinateSystem')
    "The domain this chart's layers live in: one measured axis its along-axis layers are laid along (`axis`), the space whose rows its value layers draw (a table's), or both at once (a table framed by `t`). Never owned by the chart: several charts can share it, it outlives each of them, and deleting a chart never deletes it. Ask it for `placedSystems` to learn what could be drawn here"
    layers: tuple[Annotated[ChartLayersBaseAnnotationChartLayer | ChartLayersBaseDistributionChartLayer | ChartLayersBasePointsChartLayer | ChartLayersBaseSeriesChartLayer | ChartLayersBaseTraceChartLayer, Field(discriminator='typename')] | ChartLayersBaseCatchAll, ...]
    'The layers drawn in this chart, back to front (a heterogeneous list of layer kinds)'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_ChartLayer, _fragment_CoordinateSystem, _fragment_Chart))
        name = 'Chart'
        type = 'Chart'
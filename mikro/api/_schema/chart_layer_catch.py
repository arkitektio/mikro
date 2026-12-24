from pydantic import Field
from rath.scalars import ID
from .chart_layer_as_affine import ChartLayerAsAffine
from .chart_layer_base import ChartLayerBase
from .chart_layer_chart import ChartLayerChart
from .enums import ChartLayerKind, PlacementState, PlacementValidity

class ChartLayerCatch(ChartLayerBase):
    """Catch all class for ChartLayerBase"""
    typename: str = Field(alias='__typename', exclude=True)
    "A layer drawn in a chart. It carries view state only. A placed layer's position along the chart's axis -- `pathToWorld`, `asAffine`, `alongAxis`, `placement`, `placementValidity`, `placementInvariance` -- is derived from the graph on read and stored nowhere, so refining one registration moves every layer that looks through it. A value layer is placed the same way -- its rows into the chart's world, which says they are the same rows as the others' -- and drawn at the values of the columns it names. The concrete kind says what the layer reads: TraceChartLayer an array, SeriesChartLayer a table's value column, AnnotationChartLayer drawn marks -- along the chart's axis -- and PointsChartLayer and DistributionChartLayer a table's columns, by their values -- the kind says which, and one chart may hold both"
    id: ID
    kind: ChartLayerKind
    name: str | None = Field(default=None)
    chart: ChartLayerChart
    visible: bool
    order: int
    opacity: float
    color: tuple[float, ...] | None = Field(default=None)
    'The colour the layer is drawn in, as RGBA. Null lets the viewer choose'
    along_axis: str | None = Field(default=None, alias='alongAxis')
    "The name of the source axis that runs along the chart's axis: for a trace, the axis of its lens the values are read along; for a series, the table's coordinate column; for an annotation layer, the axis of the drawing space that is the chart's own. **Not a setting.** It is the one source axis the composed placement reads the chart's axis from, so it follows the registration: re-register the data by another axis and this changes with no write to the layer. Null when the layer is no longer placed, or is placed by a map that reads the chart's axis from several source axes"
    placement: PlacementState
    "Whether this layer has a place along its chart's axis, and if not, why not. UNREGISTERED is a gap to close; UNMAPPABLE is a fact to badge; CONDITIONAL is a placement to ask again for with `at`. Derived, never stored"
    placement_validity: PlacementValidity = Field(alias='placementValidity')
    "How much this layer's placement is actually known: the weakest edge on its path to the chart's world. Derived, never stored"
    as_affine: ChartLayerAsAffine | None = Field(default=None, alias='asAffine')
    "This layer's whole `pathToWorld` composed into one affine map: a single row, because the chart's world has a single axis. The coefficient on `alongAxis` is the scale from a step along the data to a step along the chart's axis, in the axis's unit, and the last entry is the offset. Derived on read. Null when `pathToWorld` is null; an error when a path exists but does not condense"
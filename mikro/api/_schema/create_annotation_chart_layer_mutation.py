from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .chart_layer_annotation_chart_layer import ChartLayerAnnotationChartLayer
from .documents import _fragment_ChartLayer

class CreateAnnotationChartLayerInput(_DeferredModel):
    """Input for drawing an annotation collection's marks in a chart. Name an existing collection that is registered into the chart's world, or omit it to have a new drawing surface made for the chart: a collection whose space has the chart's axis and a VALUE axis, registered into the chart's world along the chart's axis. Marks are then drawn into it with `createAnnotation(collection:)`, at a position along the axis and a height along `value`"""
    chart: ID
    lens: ID | None = None
    name: str | None = None
    visible: bool | None = None
    order: int | None = None
    opacity: float | None = None

    @_signature_only
    def __init__(self, *, chart: 'IDCoercible', lens: 'IDCoercible | None'=None, name: 'str | None'=None, visible: 'bool | None'=None, order: 'int | None'=None, opacity: 'float | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateAnnotationChartLayerMutation(_DeferredModel):
    """ With no `annotationCollection` this makes the drawing surface: a collection whose space
 is the chart's axis plus a VALUE axis. Marks then go in with `createAnnotation`."""
    create_annotation_chart_layer: ChartLayerAnnotationChartLayer = Field(alias='createAnnotationChartLayer')
    "Draw an annotation collection's marks in a chart, or make a new drawing surface for the chart when no collection is named"

    class Arguments(_DeferredModel):
        input: CreateAnnotationChartLayerInput

    class Meta:
        document = '\n\n'.join((_fragment_ChartLayer, 'mutation CreateAnnotationChartLayer($input: CreateAnnotationChartLayerInput!) {\n  createAnnotationChartLayer(input: $input) {\n    ...ChartLayer\n    __typename\n  }\n}'))
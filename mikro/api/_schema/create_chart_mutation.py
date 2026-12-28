from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .chart import Chart
from .documents import _fragment_Axis, _fragment_Chart, _fragment_ChartLayer, _fragment_CoordinateSystem
from .enums import ChartLayout
from .physical_axis_input import PhysicalAxisInput

class CreateChartInput(_DeferredModel):
    """Input type for creating a chart over a world: an existing coordinate system adopted as it is, or one created from `axis`. The world is the domain the layers live in. TRACE, SERIES and ANNOTATION layers are laid along its one measured axis by the graph (intensity against `t`), so they need a world of exactly one; POINTS and DISTRIBUTION layers have their rows placed in it -- a table's space -- and are drawn at the values of the columns they name (`area` against `volume`). One chart may hold both. It starts with no layers"""
    name: str
    description: str | None = None
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None)
    axis: 'PhysicalAxisInput | None' = None
    layout: Annotated[ChartLayout | None, GraphQLDefault('SHARED'), BeforeValidator(_not_null)] = None
    'Default: SHARED'

    @_signature_only
    def __init__(self, *, name: 'str', description: 'str | None'=None, coordinate_system: 'IDCoercible | None'=None, axis: 'PhysicalAxisInput | None'=None, layout: 'ChartLayout'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateChartMutation(_DeferredModel):
    """ A chart adopts a world with exactly one metric, unit-carrying axis -- an existing
 `coordinateSystem`, or one made from a single `axis` -- and is then filled with layers,
 one mutation per kind, or all at once with `createChartFromCoordinateSystem`. None of
 them writes an edge: the data must already be registered into the chart's world."""
    create_chart: Chart = Field(alias='createChart')
    'Create a chart over a world: values drawn as position. The world is an existing space or one created from `axis`; along-axis layers (traces, series, marks) are laid along its one metric, unit-carrying axis, value layers (scatters, histograms) draw the rows placed in it at the values of their columns. One chart may hold both'

    class Arguments(_DeferredModel):
        input: CreateChartInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_ChartLayer, _fragment_CoordinateSystem, _fragment_Chart, 'mutation CreateChart($input: CreateChartInput!) {\n  createChart(input: $input) {\n    ...Chart\n    __typename\n  }\n}'))
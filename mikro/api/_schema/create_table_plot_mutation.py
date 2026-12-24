from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .chart import Chart
from .documents import _fragment_Axis, _fragment_Chart, _fragment_ChartLayer, _fragment_CoordinateSystem
from .enums import ChartLayerKind, ChartMark

class CreateTablePlotInput(_DeferredModel):
    """Input for plotting a table's columns in one call: a chart over the table's space (whose rows) and one POINTS or DISTRIBUTION layer through the table's whole lens or a window of it, in one transaction, so a refused layer makes nothing. `area` against `volume` is `{kind: POINTS, xColumn: "area", yColumn: "volume"}`; a histogram of `area` per `condition` is `{kind: DISTRIBUTION, xColumn: "area", groupColumn: "condition"}`"""
    table: ID
    lens: ID | None = None
    kind: ChartLayerKind
    x_column: str = Field(validation_alias=AliasChoices('x_column', 'xColumn'), serialization_alias='xColumn')
    y_column: str | None = Field(validation_alias=AliasChoices('y_column', 'yColumn'), serialization_alias='yColumn', default=None)
    z_column: str | None = Field(validation_alias=AliasChoices('z_column', 'zColumn'), serialization_alias='zColumn', default=None)
    mark: ChartMark | None = None
    group_column: str | None = Field(validation_alias=AliasChoices('group_column', 'groupColumn'), serialization_alias='groupColumn', default=None)
    bins: int | None = None
    name: str | None = None

    @_signature_only
    def __init__(self, *, table: 'IDCoercible', lens: 'IDCoercible | None'=None, kind: 'ChartLayerKind', x_column: 'str', y_column: 'str | None'=None, z_column: 'str | None'=None, mark: 'ChartMark | None'=None, group_column: 'str | None'=None, bins: 'int | None'=None, name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateTablePlotMutation(_DeferredModel):
    """ The "Create plot" button: a chart of values and its one layer, in one transaction."""
    create_table_plot: Chart = Field(alias='createTablePlot')
    "Plot a table's columns in one call: a chart over the table's space and one POINTS or DISTRIBUTION layer drawing its rows at the values of the named columns. One transaction"

    class Arguments(_DeferredModel):
        input: CreateTablePlotInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_ChartLayer, _fragment_CoordinateSystem, _fragment_Chart, 'mutation CreateTablePlot($input: CreateTablePlotInput!) {\n  createTablePlot(input: $input) {\n    ...Chart\n    __typename\n  }\n}'))
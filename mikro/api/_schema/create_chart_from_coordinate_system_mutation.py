from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .chart import Chart
from .documents import _fragment_Axis, _fragment_Chart, _fragment_ChartLayer, _fragment_CoordinateSystem

class ChartPolicyInput(_DeferredModel):
    """How a chart is drawn from what is already placed in a space"""
    nchildren: Annotated[int | None, GraphQLDefault('32'), BeforeValidator(_not_null)] = None
    'Default: 32'

    @_signature_only
    def __init__(self, *, nchildren: 'int'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateChartFromCoordinateSystemInput(_DeferredModel):
    """Bootstrap a chart over an existing coordinate system, drawing what is already laid along its axis: each array placed in it that is a trace, each table that is a series, each annotation collection. Authors no edges -- what places each layer is the registration already in the graph -- and leaves out anything placed in the space that no layer kind reads. Rerunning makes another chart over the same space"""
    coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem')
    name: str | None = None
    policy: Annotated[ChartPolicyInput | None, GraphQLDefault("{'nchildren': 32}"), BeforeValidator(_not_null)] = None
    "Default: {'nchildren': 32}"

    @_signature_only
    def __init__(self, *, coordinate_system: 'IDCoercible', name: 'str | None'=None, policy: 'ChartPolicyInput'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateChartFromCoordinateSystemMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_chart_from_coordinate_system: Chart = Field(alias='createChartFromCoordinateSystem')
    'Bootstrap a chart over an existing coordinate system, drawing every array, table and annotation collection already laid along its axis. Authors no edges'

    class Arguments(_DeferredModel):
        input: CreateChartFromCoordinateSystemInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_ChartLayer, _fragment_CoordinateSystem, _fragment_Chart, 'mutation CreateChartFromCoordinateSystem($input: CreateChartFromCoordinateSystemInput!) {\n  createChartFromCoordinateSystem(input: $input) {\n    ...Chart\n    __typename\n  }\n}'))
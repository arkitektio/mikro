from mikro.traits import ChartTrait, GridTrait, SceneTrait
from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated, ClassVar, Literal
from .base import _DeferredModel, _signature_only
from .chart import Chart
from .documents import _fragment_Axis, _fragment_Chart, _fragment_ChartLayer, _fragment_CoordinateSystem, _fragment_Grid, _fragment_GridLayer, _fragment_Scene
from .grid import Grid
from .scene import Scene

class AutoVisualizeInput(_DeferredModel):
    """Show a coordinate system, or one lens, without choosing how. A space with exactly one metric, unit-carrying axis becomes a chart; a space of two enumerating axes (genes against cells, objects against channels) a grid; any other space with a time or space axis a scene; a table lens whose rows have no place a chart of its measurements' values. Over a `coordinateSystem`, either is bootstrapped from what already resides in the space; over a `lens`, it shows that lens' selection and nothing else of its container, in the space `world` names or the one its axes call for (its own, or one it is registered into, see `visualizationOptions`). Both use that kind's default policy and register nothing into any space. Provide exactly one of the two. For a say in the kind or the policy, use `createChartFromCoordinateSystem`, `createSceneFromCoordinateSystem` or `createSceneFromLens`"""
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None)
    lens: ID | None = None
    world: ID | None = None
    name: str | None = None

    @_signature_only
    def __init__(self, *, coordinate_system: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, world: 'IDCoercible | None'=None, name: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class AutoVisualizeMutationAutoVisualizeBase(_DeferredModel):
    model_config = ConfigDict(frozen=True)

class AutoVisualizeMutationAutoVisualizeBaseChart(Chart, AutoVisualizeMutationAutoVisualizeBase, ChartTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/chart']] = '@mikro/chart'
    typename: Literal['Chart'] = Field(alias='__typename', default='Chart', exclude=True)

class AutoVisualizeMutationAutoVisualizeBaseGrid(Grid, AutoVisualizeMutationAutoVisualizeBase, GridTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/grid']] = '@mikro/grid'
    typename: Literal['Grid'] = Field(alias='__typename', default='Grid', exclude=True)

class AutoVisualizeMutationAutoVisualizeBaseScene(Scene, AutoVisualizeMutationAutoVisualizeBase, SceneTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/scene']] = '@mikro/scene'
    typename: Literal['Scene'] = Field(alias='__typename', default='Scene', exclude=True)

class AutoVisualizeMutationAutoVisualizeBaseCatchAll(AutoVisualizeMutationAutoVisualizeBase, _DeferredModel):
    """Catch all class for AutoVisualizeMutationAutoVisualizeBase"""
    typename: str = Field(alias='__typename', exclude=True)

class AutoVisualizeMutation(_DeferredModel):
    """ Shows a space as whichever composition fits it: a chart over exactly one metric,
 unit-carrying axis, a grid over two enumerating axes, a scene otherwise."""
    auto_visualize: Annotated[AutoVisualizeMutationAutoVisualizeBaseChart | AutoVisualizeMutationAutoVisualizeBaseGrid | AutoVisualizeMutationAutoVisualizeBaseScene, Field(discriminator='typename')] | AutoVisualizeMutationAutoVisualizeBaseCatchAll = Field(alias='autoVisualize')
    'Show a coordinate system or a lens as whichever composition fits it: a chart over a space with exactly one metric, unit-carrying axis, a grid over two enumerating axes, a scene over any other space with a time or space axis. Bootstrapped from what already resides in the space; authors no edges'

    class Arguments(_DeferredModel):
        input: AutoVisualizeInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_ChartLayer, _fragment_CoordinateSystem, _fragment_GridLayer, _fragment_Chart, _fragment_Grid, _fragment_Scene, 'mutation AutoVisualize($input: AutoVisualizeInput!) {\n  autoVisualize(input: $input) {\n    ... on Scene {\n      ...Scene\n    }\n    ... on Chart {\n      ...Chart\n    }\n    ... on Grid {\n      ...Grid\n    }\n    __typename\n  }\n}'))
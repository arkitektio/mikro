from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Grid, _fragment_GridLayer
from .grid import Grid

class CreateGridFromCoordinateSystemInput(_DeferredModel):
    """Bootstrap a grid over an existing space, drawing what already covers its axes: each sparse matrix and array as a heatmap, each table as cells coloured by its one numeric column. Authors no edges, and leaves out whatever its kind refuses"""
    coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem')
    name: str | None = None
    policy: Annotated['GridPolicyInput | None', GraphQLDefault("{'nchildren': 32}"), BeforeValidator(_not_null)] = None
    "Default: {'nchildren': 32}"

    @_signature_only
    def __init__(self, *, coordinate_system: 'IDCoercible', name: 'str | None'=None, policy: 'GridPolicyInput'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GridPolicyInput(_DeferredModel):
    """How a grid is drawn from what is already placed in a space"""
    nchildren: Annotated[int | None, GraphQLDefault('32'), BeforeValidator(_not_null)] = None
    'Default: 32'

    @_signature_only
    def __init__(self, *, nchildren: 'int'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateGridFromCoordinateSystemMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_grid_from_coordinate_system: Grid = Field(alias='createGridFromCoordinateSystem')
    'Bootstrap a grid over an existing space, drawing each sparse matrix and array covering its axes as a heatmap and each table as cells. Authors no edges'

    class Arguments(_DeferredModel):
        input: CreateGridFromCoordinateSystemInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_GridLayer, _fragment_Grid, 'mutation CreateGridFromCoordinateSystem($input: CreateGridFromCoordinateSystemInput!) {\n  createGridFromCoordinateSystem(input: $input) {\n    ...Grid\n    __typename\n  }\n}'))
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Grid, _fragment_GridLayer
from .grid import Grid

class CreateGridFromCoordinateSystemInput(BaseModel):
    """Bootstrap a grid over an existing space, drawing what already covers its axes: each sparse matrix and array as a heatmap, each table as cells coloured by its one numeric column. Authors no edges, and leaves out whatever its kind refuses"""
    coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem')
    name: str | None = None
    policy: Annotated['GridPolicyInput | None', GraphQLDefault("{'nchildren': 32}")] = None
    "Default: {'nchildren': 32}"

    @_signature_only
    def __init__(self, *, coordinate_system: 'IDCoercible', name: 'str | None'=None, policy: 'GridPolicyInput | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class GridPolicyInput(BaseModel):
    """How a grid is drawn from what is already placed in a space"""
    nchildren: Annotated[int | None, GraphQLDefault('32')] = None
    'Default: 32'
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateGridFromCoordinateSystemMutation(BaseModel):
    """No documentation found for this operation."""
    create_grid_from_coordinate_system: Grid = Field(alias='createGridFromCoordinateSystem')
    'Bootstrap a grid over an existing space, drawing each sparse matrix and array covering its axes as a heatmap and each table as cells. Authors no edges'

    class Arguments(BaseModel):
        input: CreateGridFromCoordinateSystemInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_GridLayer, _fragment_Grid, 'mutation CreateGridFromCoordinateSystem($input: CreateGridFromCoordinateSystemInput!) {\n  createGridFromCoordinateSystem(input: $input) {\n    ...Grid\n    __typename\n  }\n}'))
CreateGridFromCoordinateSystemInput.model_rebuild()
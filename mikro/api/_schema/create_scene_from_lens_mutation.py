from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene
from .enums import BootstrapLayerKind
from .scene import Scene

class CreateSceneFromLensInput(_DeferredModel):
    """Bootstrap a renderable scene showing one lens: its selection and nothing else of its dataset, one layer per channel exactly as createSceneFromCoordinateSystem draws a whole dataset. This is how a crop is staged -- staging a sliced lens' *space* draws its whole dataset again, because which lens the layers read is not a fact of the space"""
    lens: ID
    name: str | None = None
    kind: BootstrapLayerKind | None = None
    world: ID | None = None
    nominate: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = None
    'Default: True'

    @_signature_only
    def __init__(self, *, lens: 'IDCoercible', name: 'str | None'=None, kind: 'BootstrapLayerKind | None'=None, world: 'IDCoercible | None'=None, nominate: 'bool'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSceneFromLensMutation(_DeferredModel):
    """ Stages one array lens -- a crop, a sub-volume or the whole array -- one layer per
 channel. Staging a sliced lens' *space* instead would draw its whole dataset."""
    create_scene_from_lens: Scene = Field(alias='createSceneFromLens')
    "Bootstrap a renderable scene showing one lens of any kind: a crop, a sub-volume or the whole array as one layer per channel; a window over a table as a point or track layer; a window over a mesh, network or annotation collection as that layer. Composes in the dataset's intrinsic grid, or the container's own space, unless `world` names another space the lens reaches"

    class Arguments(_DeferredModel):
        input: CreateSceneFromLensInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene, 'mutation CreateSceneFromLens($input: CreateSceneFromLensInput!) {\n  createSceneFromLens(input: $input) {\n    ...Scene\n    __typename\n  }\n}'))
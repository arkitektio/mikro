from collections.abc import Iterable
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene
from .enums import BootstrapLayerKind
from .scene import Scene

class CreateSceneFromCoordinateSystemInput(_DeferredModel):
    """Bootstrap a renderable scene over an existing coordinate system. Over an ownerless SHARED space the sources already registered into it become layers, up to the policy's nchildren sources -- each source's path to world is the one registration createCoordinateSystem authored. Over an owned system (a dataset's intrinsic pixels, a physical space, a collection's space) the container's own data becomes the layer: it is in its own space by construction, so no edge exists or is authored. A multi-channel image becomes one layer per channel, each with its own hue, order and visibility, so a viewer can control the channels separately; an RGB photograph stays one layer. Rerunning makes another scene over the same space, which outlives them all"""
    coordinate_system: ID = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem')
    name: str | None = None
    policy: Annotated['ScenePolicyInput | None', GraphQLDefault("{'nchildren': 8, 'transformTables': False, 'includeMeshes': True, 'includeNetworks': True, 'skipUnplaceable': False, 'kind': None}"), BeforeValidator(_not_null)] = None
    "Default: {'nchildren': 8, 'transformTables': False, 'includeMeshes': True, 'includeNetworks': True, 'skipUnplaceable': False, 'kind': None}"
    default_for: tuple[ID, ...] | None = Field(validation_alias=AliasChoices('default_for', 'defaultFor'), serialization_alias='defaultFor', default=None)

    @_signature_only
    def __init__(self, *, coordinate_system: 'IDCoercible', name: 'str | None'=None, policy: 'ScenePolicyInput'=..., default_for: 'Iterable[IDCoercible] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class ScenePolicyInput(_DeferredModel):
    """The policy createSceneFromCoordinateSystem follows: at most `nchildren` sources, materialized from what lives in or is registered into the space, filtered by source kind and drawn by the recipe in `kind`. A source may become several layers -- a multi-channel image becomes one layer per channel"""
    nchildren: Annotated[int | None, GraphQLDefault('8'), BeforeValidator(_not_null)] = None
    'Default: 8'
    transform_tables: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('transform_tables', 'transformTables'), serialization_alias='transformTables', default=None)
    'Default: False'
    include_meshes: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('include_meshes', 'includeMeshes'), serialization_alias='includeMeshes', default=None)
    'Default: True'
    include_networks: Annotated[bool | None, GraphQLDefault('True'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('include_networks', 'includeNetworks'), serialization_alias='includeNetworks', default=None)
    'Default: True'
    skip_unplaceable: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('skip_unplaceable', 'skipUnplaceable'), serialization_alias='skipUnplaceable', default=None)
    'Default: False'
    kind: BootstrapLayerKind | None = None

    @_signature_only
    def __init__(self, *, nchildren: 'int'=..., transform_tables: 'bool'=..., include_meshes: 'bool'=..., include_networks: 'bool'=..., skip_unplaceable: 'bool'=..., kind: 'BootstrapLayerKind | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateSceneFromCoordinateSystemMutation(_DeferredModel):
    """No documentation found for this operation."""
    create_scene_from_coordinate_system: Scene = Field(alias='createSceneFromCoordinateSystem')
    "Bootstrap a renderable scene over an existing coordinate system: a shared space (its registered sources become layers, up to the policy's nchildren) or an owned system such as a dataset's intrinsic grid or a physical space (the container's own data becomes the layer). The scene adopts the system as its world; no edges are authored. This is how a dataset is staged -- pass `intrinsicSystem` to render in pixels, or a physical space it is registered into to render at physical scale"

    class Arguments(_DeferredModel):
        input: CreateSceneFromCoordinateSystemInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, _fragment_Scene, 'mutation CreateSceneFromCoordinateSystem($input: CreateSceneFromCoordinateSystemInput!) {\n  createSceneFromCoordinateSystem(input: $input) {\n    ...Scene\n    __typename\n  }\n}'))
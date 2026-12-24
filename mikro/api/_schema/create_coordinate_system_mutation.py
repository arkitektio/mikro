from collections.abc import Iterable
from datetime import datetime
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _signature_only
from .coordinate_system import CoordinateSystem
from .documents import _fragment_Axis, _fragment_CoordinateSystem
from .enums import PlacementValidity
from .physical_axis_input import PhysicalAxisInput
from .transform_input import TransformInput

class CreateCoordinateSystemInput(BaseModel):
    """Create a SHARED coordinate system -- a reference space with no owner, e.g. a world or an atlas -- and, in the same call, author the edges registering any number of sources (datasets, table datasets, mesh collections, coordinate systems) into it. Every other system is owned by a container and created with it, so a shared space is the only system created directly. createSceneFromCoordinateSystem later builds a scene over it and materializes those sources as layers"""
    name: str
    axes: tuple['PhysicalAxisInput', ...]
    epoch: datetime | None = None
    reference: str | None = None
    registrations: Annotated[tuple['RegistrationPathInput', ...] | None, GraphQLDefault('[]')] = None
    'Default: []'

    @_signature_only
    def __init__(self, *, name: 'str', axes: 'Iterable[PhysicalAxisInput]', epoch: 'datetime | None'=None, reference: 'str | None'=None, registrations: 'Iterable[RegistrationPathInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class RegistrationPathInput(BaseModel):
    """A source (dataset, table dataset, mesh collection, or coordinate system) to register into a shared space, plus the edge that places it. The edge points from the source's own coordinate system to the shared space; the transform is validated exactly as createTransformation validates one"""
    dataset: ID | None = None
    table_dataset: ID | None = Field(validation_alias=AliasChoices('table_dataset', 'tableDataset'), serialization_alias='tableDataset', default=None)
    mesh_collection: ID | None = Field(validation_alias=AliasChoices('mesh_collection', 'meshCollection'), serialization_alias='meshCollection', default=None)
    annotation_collection: ID | None = Field(validation_alias=AliasChoices('annotation_collection', 'annotationCollection'), serialization_alias='annotationCollection', default=None)
    coordinate_system: ID | None = Field(validation_alias=AliasChoices('coordinate_system', 'coordinateSystem'), serialization_alias='coordinateSystem', default=None)
    transform: 'TransformInput | None' = None
    name: str | None = None
    validity: PlacementValidity | None = None

    @_signature_only
    def __init__(self, *, dataset: 'IDCoercible | None'=None, table_dataset: 'IDCoercible | None'=None, mesh_collection: 'IDCoercible | None'=None, annotation_collection: 'IDCoercible | None'=None, coordinate_system: 'IDCoercible | None'=None, transform: 'TransformInput | None'=None, name: 'str | None'=None, validity: 'PlacementValidity | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateCoordinateSystemMutation(BaseModel):
    """No documentation found for this operation."""
    create_coordinate_system: CoordinateSystem = Field(alias='createCoordinateSystem')
    'Create a SHARED coordinate system (an ownerless space) and, in one call, author the edges registering any number of sources (datasets, table datasets, mesh collections, coordinate systems) into it'

    class Arguments(BaseModel):
        input: CreateCoordinateSystemInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_CoordinateSystem, 'mutation CreateCoordinateSystem($input: CreateCoordinateSystemInput!) {\n  createCoordinateSystem(input: $input) {\n    ...CoordinateSystem\n    __typename\n  }\n}'))
CreateCoordinateSystemInput.model_rebuild()
RegistrationPathInput.model_rebuild()
from collections.abc import Iterable
from mikro.scalars import AxisName, FabriksCoercible, FabriksLike
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Any
from .axis_input import AxisInput
from .base import _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_FabriksStore, _fragment_MeshCollection, _fragment_Transformation, _fragment_TransformationPart
from .mesh_collection import MeshCollection
from .source_file_input import SourceFileInput

class CreateMeshCollectionInput(BaseModel):
    """Input for registering an immutable mesh collection. The collection gets a coordinate system of its own, and an edge relates it to the space the meshes were extracted from"""
    name: str | None = None
    store: FabriksLike
    axes: tuple[AxisInput, ...]
    folder: ID | None = None
    source_files: tuple['SourceFileInput', ...] | None = Field(validation_alias=AliasChoices('source_files', 'sourceFiles'), serialization_alias='sourceFiles', default=None)
    provenance_metadata: Any | None = Field(validation_alias=AliasChoices('provenance_metadata', 'provenanceMetadata'), serialization_alias='provenanceMetadata', default=None)

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, store: 'FabriksCoercible', axes: 'Iterable[AxisInput | AxisName]', folder: 'IDCoercible | None'=None, source_files: 'Iterable[SourceFileInput] | None'=None, provenance_metadata: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateMeshCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    create_mesh_collection: MeshCollection = Field(alias='createMeshCollection')
    'Register an immutable mesh collection against a coordinate system'

    class Arguments(BaseModel):
        input: CreateMeshCollectionInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_FabriksStore, _fragment_Transformation, _fragment_MeshCollection, 'mutation CreateMeshCollection($input: CreateMeshCollectionInput!) {\n  createMeshCollection(input: $input) {\n    ...MeshCollection\n    __typename\n  }\n}'))
CreateMeshCollectionInput.model_rebuild()
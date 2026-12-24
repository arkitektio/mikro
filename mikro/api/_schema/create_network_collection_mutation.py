from collections.abc import Iterable
from mikro.scalars import AxisName, KonnektionCoercible, KonnektionLike
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Any
from .axis_input import AxisInput
from .base import _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_KonnektionStore, _fragment_NetworkCollection, _fragment_Transformation, _fragment_TransformationPart
from .network_collection import NetworkCollection
from .source_file_input import SourceFileInput

class CreateNetworkCollectionInput(BaseModel):
    """Input for registering an immutable network collection. The collection gets a coordinate system of its own, and an edge relates it to the space the network was traced in"""
    name: str | None = None
    store: KonnektionLike
    axes: tuple[AxisInput, ...]
    folder: ID | None = None
    source_files: tuple['SourceFileInput', ...] | None = Field(validation_alias=AliasChoices('source_files', 'sourceFiles'), serialization_alias='sourceFiles', default=None)
    provenance_metadata: Any | None = Field(validation_alias=AliasChoices('provenance_metadata', 'provenanceMetadata'), serialization_alias='provenanceMetadata', default=None)

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, store: 'KonnektionCoercible', axes: 'Iterable[AxisInput | AxisName]', folder: 'IDCoercible | None'=None, source_files: 'Iterable[SourceFileInput] | None'=None, provenance_metadata: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateNetworkCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    create_network_collection: NetworkCollection = Field(alias='createNetworkCollection')
    'Register an immutable network collection from an uploaded konnektion store, in a coordinate system of its own'

    class Arguments(BaseModel):
        input: CreateNetworkCollectionInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_KonnektionStore, _fragment_Transformation, _fragment_NetworkCollection, 'mutation CreateNetworkCollection($input: CreateNetworkCollectionInput!) {\n  createNetworkCollection(input: $input) {\n    ...NetworkCollection\n    __typename\n  }\n}'))
CreateNetworkCollectionInput.model_rebuild()
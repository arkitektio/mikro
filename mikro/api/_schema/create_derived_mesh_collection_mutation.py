from collections.abc import Iterable
from mikro.scalars import AxisName, DerivationKey, FabriksCoercible, FabriksLike
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from typing import Annotated, Any
from .axis_input import AxisInput
from .base import GraphQLDefault, _signature_only
from .derived_from_input import DerivedFromInput
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_FabriksStore, _fragment_MeshCollection, _fragment_Transformation, _fragment_TransformationPart
from .mesh_collection import MeshCollection

class CreateDerivedMeshCollectionInput(BaseModel):
    """Input for creating a mesh collection computed from other data: named `<primary source> › <key>` and filed with its primary source. Otherwise as `CreateMeshCollectionInput`"""
    derived_from: Annotated[tuple['DerivedFromInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    'Default: []'
    judged_from: tuple['DerivedFromInput', ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    key: DerivationKey
    store: FabriksLike
    axes: tuple[AxisInput, ...]
    provenance_metadata: Any | None = Field(validation_alias=AliasChoices('provenance_metadata', 'provenanceMetadata'), serialization_alias='provenanceMetadata', default=None)

    @_signature_only
    def __init__(self, *, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None, key: 'DerivationKey', store: 'FabriksCoercible', axes: 'Iterable[AxisInput | AxisName]', provenance_metadata: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDerivedMeshCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    create_derived_mesh_collection: MeshCollection = Field(alias='createDerivedMeshCollection')
    "Create a mesh collection computed from other data: named by its primary source and `key`, filed with that source, placed through its derivation edges. The only way to make a derived mesh collection; `createMeshCollection` makes roots. A person's version (a mask corrected by hand) passes `judgedFrom` instead of `derivedFrom`; that needs `mikro_judge`"

    class Arguments(BaseModel):
        input: CreateDerivedMeshCollectionInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_FabriksStore, _fragment_Transformation, _fragment_MeshCollection, 'mutation CreateDerivedMeshCollection($input: CreateDerivedMeshCollectionInput!) {\n  createDerivedMeshCollection(input: $input) {\n    ...MeshCollection\n    __typename\n  }\n}'))
CreateDerivedMeshCollectionInput.model_rebuild()
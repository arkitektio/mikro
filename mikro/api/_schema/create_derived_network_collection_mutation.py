from collections.abc import Iterable
from mikro.scalars import AxisName, DerivationKey, KonnektionCoercible, KonnektionLike
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from typing import Annotated, Any
from .axis_input import AxisInput
from .base import GraphQLDefault, _signature_only
from .derived_from_input import DerivedFromInput
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_KonnektionStore, _fragment_NetworkCollection, _fragment_Transformation, _fragment_TransformationPart
from .network_collection import NetworkCollection

class CreateDerivedNetworkCollectionInput(BaseModel):
    """Input for creating a network collection computed from other data: named `<primary source> › <key>` and filed with its primary source. Otherwise as `CreateNetworkCollectionInput`"""
    derived_from: Annotated[tuple['DerivedFromInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    'Default: []'
    judged_from: tuple['DerivedFromInput', ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    key: DerivationKey
    store: KonnektionLike
    axes: tuple[AxisInput, ...]
    provenance_metadata: Any | None = Field(validation_alias=AliasChoices('provenance_metadata', 'provenanceMetadata'), serialization_alias='provenanceMetadata', default=None)

    @_signature_only
    def __init__(self, *, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None, key: 'DerivationKey', store: 'KonnektionCoercible', axes: 'Iterable[AxisInput | AxisName]', provenance_metadata: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDerivedNetworkCollectionMutation(BaseModel):
    """No documentation found for this operation."""
    create_derived_network_collection: NetworkCollection = Field(alias='createDerivedNetworkCollection')
    "Create a network collection computed from other data: named by its primary source and `key`, filed with that source, placed through its derivation edges. The only way to make a derived network collection; `createNetworkCollection` makes roots. A person's version (a mask corrected by hand) passes `judgedFrom` instead of `derivedFrom`; that needs `mikro_judge`"

    class Arguments(BaseModel):
        input: CreateDerivedNetworkCollectionInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_KonnektionStore, _fragment_Transformation, _fragment_NetworkCollection, 'mutation CreateDerivedNetworkCollection($input: CreateDerivedNetworkCollectionInput!) {\n  createDerivedNetworkCollection(input: $input) {\n    ...NetworkCollection\n    __typename\n  }\n}'))
CreateDerivedNetworkCollectionInput.model_rebuild()
from collections.abc import Iterable
from mikro.scalars import DerivationKey, KulisseCoercible, KulisseLike
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from typing import Annotated, Any
from .base import GraphQLDefault, _signature_only
from .derived_from_input import DerivedFromInput
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Fixture, _fragment_FixtureLens, _fragment_KulisseStore, _fragment_Transformation, _fragment_TransformationPart, _fragment_Window
from .fixture import Fixture
from .physical_axis_input import PhysicalAxisInput

class CreateDerivedFixtureInput(BaseModel):
    """Input for creating a fixture computed from other data: named `<primary source> › <key>` and filed with its primary source. Otherwise as `CreateFixtureInput`"""
    derived_from: Annotated[tuple['DerivedFromInput', ...] | None, GraphQLDefault('[]')] = Field(validation_alias=AliasChoices('derived_from', 'derivedFrom'), serialization_alias='derivedFrom', default=None)
    'Default: []'
    judged_from: tuple['DerivedFromInput', ...] | None = Field(validation_alias=AliasChoices('judged_from', 'judgedFrom'), serialization_alias='judgedFrom', default=None)
    key: DerivationKey
    store: KulisseLike
    axes: tuple['PhysicalAxisInput', ...]
    provenance_metadata: Any | None = Field(validation_alias=AliasChoices('provenance_metadata', 'provenanceMetadata'), serialization_alias='provenanceMetadata', default=None)

    @_signature_only
    def __init__(self, *, derived_from: 'Iterable[DerivedFromInput] | None'=None, judged_from: 'Iterable[DerivedFromInput] | None'=None, key: 'DerivationKey', store: 'KulisseCoercible', axes: 'Iterable[PhysicalAxisInput]', provenance_metadata: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateDerivedFixtureMutation(BaseModel):
    """No documentation found for this operation."""
    create_derived_fixture: Fixture = Field(alias='createDerivedFixture')
    "Create a fixture computed from other data: named by its primary source and `key`, filed with that source, placed through its derivation edges. The only way to make a derived fixture; `createFixture` makes roots. A person's version (a mask corrected by hand) passes `judgedFrom` instead of `derivedFrom`; that needs `mikro_judge`"

    class Arguments(BaseModel):
        input: CreateDerivedFixtureInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_Window, _fragment_CoordinateSystem, _fragment_FixtureLens, _fragment_KulisseStore, _fragment_Transformation, _fragment_Fixture, 'mutation CreateDerivedFixture($input: CreateDerivedFixtureInput!) {\n  createDerivedFixture(input: $input) {\n    ...Fixture\n    __typename\n  }\n}'))
CreateDerivedFixtureInput.model_rebuild()
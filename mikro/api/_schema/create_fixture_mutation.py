from collections.abc import Iterable
from mikro.scalars import KulisseCoercible, KulisseLike
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Any
from .base import _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_Fixture, _fragment_FixtureLens, _fragment_KulisseStore, _fragment_Transformation, _fragment_TransformationPart, _fragment_Window
from .fixture import Fixture
from .physical_axis_input import PhysicalAxisInput

class CreateFixtureInput(BaseModel):
    """Input for registering a fixture: one binary glTF, in a unit-carrying coordinate system of its own"""
    name: str | None = None
    store: KulisseLike
    axes: tuple['PhysicalAxisInput', ...]
    folder: ID | None = None
    provenance_metadata: Any | None = Field(validation_alias=AliasChoices('provenance_metadata', 'provenanceMetadata'), serialization_alias='provenanceMetadata', default=None)

    @_signature_only
    def __init__(self, *, name: 'str | None'=None, store: 'KulisseCoercible', axes: 'Iterable[PhysicalAxisInput]', folder: 'IDCoercible | None'=None, provenance_metadata: 'Any | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateFixtureMutation(BaseModel):
    """ `store` is a KulisseLike: hand it a path, an open `.glb` or its bytes and the upload middleware
 puts it in a kulisse store first, whose finish reads and checks the model."""
    create_fixture: Fixture = Field(alias='createFixture')
    'Register a fixture -- a coverslip, a dish, a holder -- from an uploaded binary glTF, in a unit-carrying coordinate system of its own'

    class Arguments(BaseModel):
        input: CreateFixtureInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_Window, _fragment_CoordinateSystem, _fragment_FixtureLens, _fragment_KulisseStore, _fragment_Transformation, _fragment_Fixture, 'mutation CreateFixture($input: CreateFixtureInput!) {\n  createFixture(input: $input) {\n    ...Fixture\n    __typename\n  }\n}'))
CreateFixtureInput.model_rebuild()
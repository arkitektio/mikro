from collections.abc import Iterable
from kursiv import Descendants, DescendantsCoercible
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from .base import _signature_only
from .documents import _fragment_Parameter, _fragment_Protocol
from .parameter_input import ParameterInput
from .protocol import Protocol
from .role_input import RoleInput
from .setup_need_input import SetupNeedInput
from .thing_slot_input import ThingSlotInput

class CreateProtocolInput(BaseModel):
    """A procedure; change it later with `updateProtocol`"""
    name: str
    description: str | None = None
    document: Descendants | None = None
    roles: tuple['RoleInput', ...] | None = None
    parameters: tuple['ParameterInput', ...] | None = None
    action: str | None = None
    symbol: str | None = None
    setup_need: 'SetupNeedInput | None' = Field(validation_alias=AliasChoices('setup_need', 'setupNeed'), serialization_alias='setupNeed', default=None)
    duration_minutes: float | None = Field(validation_alias=AliasChoices('duration_minutes', 'durationMinutes'), serialization_alias='durationMinutes', default=None)
    thing_slots: tuple['ThingSlotInput', ...] | None = Field(validation_alias=AliasChoices('thing_slots', 'thingSlots'), serialization_alias='thingSlots', default=None)

    @_signature_only
    def __init__(self, *, name: 'str', description: 'str | None'=None, document: 'DescendantsCoercible | None'=None, roles: 'Iterable[RoleInput] | None'=None, parameters: 'Iterable[ParameterInput] | None'=None, action: 'str | None'=None, symbol: 'str | None'=None, setup_need: 'SetupNeedInput | None'=None, duration_minutes: 'float | None'=None, thing_slots: 'Iterable[ThingSlotInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateProtocolMutation(BaseModel):
    """No documentation found for this operation."""
    create_protocol: Protocol = Field(alias='createProtocol')
    'Create a protocol, or a new version of one'

    class Arguments(BaseModel):
        input: CreateProtocolInput

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_Protocol, 'mutation CreateProtocol($input: CreateProtocolInput!) {\n  createProtocol(input: $input) {\n    ...Protocol\n    __typename\n  }\n}'))
CreateProtocolInput.model_rebuild()
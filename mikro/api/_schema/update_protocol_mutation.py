from collections.abc import Iterable
from kursiv import Descendants, DescendantsCoercible
from pydantic import AliasChoices, BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_Parameter, _fragment_Protocol
from .parameter_input import ParameterInput
from .protocol import Protocol
from .role_input import RoleInput
from .setup_need_input import SetupNeedInput
from .thing_slot_input import ThingSlotInput

class UpdateProtocolInput(_DeferredModel):
    """Edit a protocol: the save is its next version; recorded events keep the version they followed"""
    id: ID
    name: str | None = None
    description: str | None = None
    document: Descendants | None = None
    roles: tuple[RoleInput, ...] | None = None
    parameters: tuple[ParameterInput, ...] | None = None
    action: str | None = None
    change: str | None = None
    symbol: str | None = None
    setup_need: SetupNeedInput | None = Field(validation_alias=AliasChoices('setup_need', 'setupNeed'), serialization_alias='setupNeed', default=None)
    needs_no_setup: Annotated[bool | None, GraphQLDefault('False'), BeforeValidator(_not_null)] = Field(validation_alias=AliasChoices('needs_no_setup', 'needsNoSetup'), serialization_alias='needsNoSetup', default=None)
    'Default: False'
    duration_minutes: float | None = Field(validation_alias=AliasChoices('duration_minutes', 'durationMinutes'), serialization_alias='durationMinutes', default=None)
    thing_slots: tuple[ThingSlotInput, ...] | None = Field(validation_alias=AliasChoices('thing_slots', 'thingSlots'), serialization_alias='thingSlots', default=None)

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None, document: 'DescendantsCoercible | None'=None, roles: 'Iterable[RoleInput] | None'=None, parameters: 'Iterable[ParameterInput] | None'=None, action: 'str | None'=None, change: 'str | None'=None, symbol: 'str | None'=None, setup_need: 'SetupNeedInput | None'=None, needs_no_setup: 'bool'=..., duration_minutes: 'float | None'=None, thing_slots: 'Iterable[ThingSlotInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateProtocolMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_protocol: Protocol = Field(alias='updateProtocol')
    'Edit a protocol; the save is its next version, and recorded events keep theirs'

    class Arguments(_DeferredModel):
        input: UpdateProtocolInput

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_Protocol, 'mutation UpdateProtocol($input: UpdateProtocolInput!) {\n  updateProtocol(input: $input) {\n    ...Protocol\n    __typename\n  }\n}'))
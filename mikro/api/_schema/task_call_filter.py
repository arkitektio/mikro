from collections.abc import Iterable
from pydantic import AliasChoices, ConfigDict, Field
from typing import Any
from .base import _DeferredModel, _signature_only

class TaskArgFilter(_DeferredModel):
    """A condition on one arg of a task. Give a value, a range, or both ends of one; everything given must hold."""
    key: str = Field(description="The key of the arg's port.")
    equals: Any | None = Field(default=None, description='The arg is exactly this value. Null asks for tasks that ran with the arg left empty.')
    min: float | None = Field(default=None, description='The arg is a number and at least this.')
    max: float | None = Field(default=None, description='The arg is a number and at most this.')
    model_config = ConfigDict(frozen=True, extra='forbid')

class TaskCallFilter(_DeferredModel):
    """Which task it was: the action that ran and the args it ran with. Args are only known for tasks whose token carried them, so a condition on an arg never matches the others."""
    action: str | None = Field(default=None, description='The name of the action that ran.')
    action_hash: str | None = Field(validation_alias=AliasChoices('action_hash', 'actionHash'), serialization_alias='actionHash', default=None, description='The hash of the action that ran: the same function on any rekuest, whatever it was called.')
    args: tuple[TaskArgFilter, ...] | None = Field(default=None, description='Conditions on its args; all must hold.')

    @_signature_only
    def __init__(self, *, action: 'str | None'=None, action_hash: 'str | None'=None, args: 'Iterable[TaskArgFilter] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
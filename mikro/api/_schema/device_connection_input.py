from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _signature_only

class DeviceConnectionInput(_DeferredModel):
    """A wire between two components, e.g. headstage to amplifier channel 1"""
    id: Annotated[ID | None, GraphQLDefault('')] = None
    'Default: '
    source: ID
    target: ID
    source_port: str | None = Field(validation_alias=AliasChoices('source_port', 'sourcePort'), serialization_alias='sourcePort', default=None)
    target_port: str | None = Field(validation_alias=AliasChoices('target_port', 'targetPort'), serialization_alias='targetPort', default=None)

    @_signature_only
    def __init__(self, *, id: 'IDCoercible | None'=None, source: 'IDCoercible', target: 'IDCoercible', source_port: 'str | None'=None, target_port: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')
from collections.abc import Iterable
from pydantic import AliasChoices, BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_NetworkLens, _fragment_Window
from .network_lens import NetworkLens
from .window_input import WindowInput

class CreateNetworkLensInput(BaseModel):
    """Input for the lens making a selection over a network collection, by windows in its own space"""
    network_collection: ID | None = Field(validation_alias=AliasChoices('network_collection', 'networkCollection'), serialization_alias='networkCollection', default=None, description='The network collection to select over. Exactly one of this and `lens`')
    lens: ID | None = Field(default=None, description="A lens over the network collection to select within, in place of the container: the windows then intersect with its own, and the result is the network collection's lens for what that keeps")
    windows: tuple['WindowInput', ...] | None = Field(default=None, description="Windows, one per axis to restrict, each keeping the positions whose value lies between its min and its max (an omitted side is open). Omit for everything: the network collection's whole lens, or the lens cut from")

    @_signature_only
    def __init__(self, *, network_collection: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, windows: 'Iterable[WindowInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateNetworkLensMutation(BaseModel):
    """No documentation found for this operation."""
    create_network_lens: NetworkLens = Field(alias='createNetworkLens')
    "The lens keeping these windows of a network collection's own space: the one that exists, or a new one"

    class Arguments(BaseModel):
        input: CreateNetworkLensInput

    class Meta:
        document = '\n\n'.join((_fragment_Window, _fragment_NetworkLens, 'mutation CreateNetworkLens($input: CreateNetworkLensInput!) {\n  createNetworkLens(input: $input) {\n    ...NetworkLens\n    __typename\n  }\n}'))
CreateNetworkLensInput.model_rebuild()
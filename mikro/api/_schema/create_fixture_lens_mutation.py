from collections.abc import Iterable
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _signature_only
from .documents import _fragment_FixtureLens, _fragment_Window
from .fixture_lens import FixtureLens
from .window_input import WindowInput

class CreateFixtureLensInput(BaseModel):
    """Input for the lens making a selection over a fixture, by windows in its own space: a clip box"""
    fixture: ID | None = Field(default=None, description='The fixture to select over. Exactly one of this and `lens`')
    lens: ID | None = Field(default=None, description="A lens over the fixture to select within, in place of the container: the windows then intersect with its own, and the result is the model's lens for what that keeps")
    windows: tuple['WindowInput', ...] | None = Field(default=None, description="Windows, one per axis to restrict, in the model's own axes and unit: a clip box. Omit for everything: the model's whole lens, or the lens cut from")

    @_signature_only
    def __init__(self, *, fixture: 'IDCoercible | None'=None, lens: 'IDCoercible | None'=None, windows: 'Iterable[WindowInput] | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateFixtureLensMutation(BaseModel):
    """ A clip box, in the model's own axes and unit."""
    create_fixture_lens: FixtureLens = Field(alias='createFixtureLens')
    "The lens keeping these windows of a fixture's own space -- a clip box: the one that exists, or a new one"

    class Arguments(BaseModel):
        input: CreateFixtureLensInput

    class Meta:
        document = '\n\n'.join((_fragment_Window, _fragment_FixtureLens, 'mutation CreateFixtureLens($input: CreateFixtureLensInput!) {\n  createFixtureLens(input: $input) {\n    ...FixtureLens\n    __typename\n  }\n}'))
CreateFixtureLensInput.model_rebuild()
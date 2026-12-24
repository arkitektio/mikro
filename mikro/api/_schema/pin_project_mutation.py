from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import ClassVar, Literal
from .base import _DeferredModel, _signature_only

class PinProjectInput(_DeferredModel):
    """Pin a project to your home, or unpin it"""
    id: ID
    pin: bool = Field(description='True to pin, false to unpin')

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', pin: 'bool') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class PinProjectMutationPinProject(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/project']] = '@mikro/project'
    typename: Literal['Project'] = Field(alias='__typename', default='Project', exclude=True)
    id: ID
    pinned: bool
    'Whether you pinned it to your home'
    model_config = ConfigDict(frozen=True)

class PinProjectMutation(_DeferredModel):
    """No documentation found for this operation."""
    pin_project: PinProjectMutationPinProject = Field(alias='pinProject')
    'Pin a project to your home, or unpin it'

    class Arguments(_DeferredModel):
        input: PinProjectInput

    class Meta:
        document = 'mutation PinProject($input: PinProjectInput!) {\n  pinProject(input: $input) {\n    id\n    pinned\n    __typename\n  }\n}'
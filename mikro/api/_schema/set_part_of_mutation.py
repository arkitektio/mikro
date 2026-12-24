from pydantic import AliasChoices, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Entity, _fragment_EntityKind, _fragment_Parameter
from .entity import Entity

class SetPartOfInput(_DeferredModel):
    """Say what a thing that is part of nothing is in: a structure marked before anyone said which sample it lies in"""
    entity: ID
    part_of: ID = Field(validation_alias=AliasChoices('part_of', 'partOf'), serialization_alias='partOf', description='The one thing it is part of from now on')

    @_signature_only
    def __init__(self, *, entity: 'IDCoercible', part_of: 'IDCoercible') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetPartOfMutation(_DeferredModel):
    """ What a thing that is part of nothing is in: set once, never moved."""
    set_part_of: Entity = Field(alias='setPartOf')
    'Say what a thing that is part of nothing is in; it and its parts go below it. Said once: a thing already in something is never moved, and a thing cannot be in its own part'

    class Arguments(_DeferredModel):
        input: SetPartOfInput

    class Meta:
        document = '\n\n'.join((_fragment_Parameter, _fragment_EntityKind, _fragment_Entity, 'mutation SetPartOf($input: SetPartOfInput!) {\n  setPartOf(input: $input) {\n    ...Entity\n    __typename\n  }\n}'))
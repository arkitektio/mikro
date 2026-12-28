from collections.abc import Iterable
from pydantic import BeforeValidator, ConfigDict, Field
from rath.scalars import ID, IDCoercible
from typing import Annotated
from .base import GraphQLDefault, _DeferredModel, _not_null, _signature_only
from .documents import _fragment_KindFeature, _fragment_KindShape
from .enums import RuleMode
from .kind_shape import KindShape

class SetKindContainsInput(_DeferredModel):
    """What a kind's things may hold, and whether that suggests or rules"""
    kind: ID
    contains: tuple[ID, ...] = Field(description='Structure kinds; walked through them, so a Hippocampus listed here brings what it holds')
    mode: Annotated[RuleMode | None, GraphQLDefault('SUGGESTION'), BeforeValidator(_not_null)] = Field(default=None, description='SUGGESTION: their features are offered first. RULE: nothing else may be part of its things')
    'SUGGESTION: their features are offered first. RULE: nothing else may be part of its things\nDefault: SUGGESTION'

    @_signature_only
    def __init__(self, *, kind: 'IDCoercible', contains: 'Iterable[IDCoercible]', mode: 'RuleMode'=...) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class SetKindContainsMutation(_DeferredModel):
    """No documentation found for this operation."""
    set_kind_contains: KindShape = Field(alias='setKindContains')
    "Declare which structure kinds a kind's things may hold (curators), as a suggestion (offered first) or a rule (nothing else may be part of them)"

    class Arguments(_DeferredModel):
        input: SetKindContainsInput

    class Meta:
        document = '\n\n'.join((_fragment_KindFeature, _fragment_KindShape, 'mutation SetKindContains($input: SetKindContainsInput!) {\n  setKindContains(input: $input) {\n    ...KindShape\n    __typename\n  }\n}'))
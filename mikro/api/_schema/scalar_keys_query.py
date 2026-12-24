from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .enums import ScalarKeyTier

class ScalarKeysQueryScalarKeys(_DeferredModel):
    """One scalar key in use: a key with its unit (quantities) or as a code, how often, by whom, and how near the asking shape"""
    typename: Literal['ScalarKeyOption'] = Field(alias='__typename', default='ScalarKeyOption', exclude=True)
    key: str
    unit: str | None = Field(default=None)
    '(quantity) Its unit, as pint reads it'
    code: bool
    'Whether its values are codes, not quantities'
    count: int
    'How many scalars in the organization use it'
    judged: int
    'How many of them a person judged'
    apps: tuple[str, ...]
    'The apps that recorded it'
    codes: tuple[str, ...]
    '(code) The codes recorded, at most 50'
    tier: ScalarKeyTier
    model_config = ConfigDict(frozen=True)

class ScalarKeysQuery(_DeferredModel):
    """ The keys in use: one option per key, unit and quantity-or-code, near `annotation` first."""
    scalar_keys: tuple[ScalarKeysQueryScalarKeys, ...] = Field(alias='scalarKeys')
    "The scalar keys in use in the organization, one option per key, unit and quantity-or-code, with how often, how often judged, which apps and which codes. Near `annotation` first (on it, on shapes that are the same kind's feature, in its collection), then most used. What a person picks a key from"

    class Arguments(_DeferredModel):
        annotation: ID | None = Field(default=None)
        search: str | None = Field(default=None)
        limit: int | None = Field(default=None)

    class Meta:
        document = 'query ScalarKeys($annotation: ID, $search: String, $limit: Int) {\n  scalarKeys(annotation: $annotation, search: $search, limit: $limit) {\n    key\n    unit\n    code\n    count\n    judged\n    apps\n    codes\n    tier\n    __typename\n  }\n}'
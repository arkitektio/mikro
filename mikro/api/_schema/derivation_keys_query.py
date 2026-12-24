from mikro.scalars import DerivationKey
from pydantic import ConfigDict, Field
from typing import Literal
from .base import _DeferredModel

class DerivationKeysQueryDerivationKeys(_DeferredModel):
    """A key an app release has created derived data with: one word of its vocabulary"""
    typename: Literal['DerivationKeyUse'] = Field(alias='__typename', default='DerivationKeyUse', exclude=True)
    app: str | None = Field(default=None)
    "The app's identifier; null for data made through no known client"
    release: str | None = Field(default=None)
    "The app's release"
    key: DerivationKey
    'The key'
    kinds: tuple[str, ...]
    'What it made under this key, by type name (`ArrayDataset`)'
    actions: tuple[str, ...]
    'The actions whose tasks made it, by name; empty when made without a task'
    count: int
    'How many it made'
    model_config = ConfigDict(frozen=True)

class DerivationKeysQuery(_DeferredModel):
    """No documentation found for this operation."""
    derivation_keys: tuple[DerivationKeysQueryDerivationKeys, ...] = Field(alias='derivationKeys')
    "The keys apps created derived data with, per app release, with the kinds and actions behind each: the vocabulary a filter's or a lineage step's `key` names. Computed from the data on every read"

    class Arguments(_DeferredModel):
        app: str | None = Field(default=None)
        release: str | None = Field(default=None)

    class Meta:
        document = 'query DerivationKeys($app: String, $release: String) {\n  derivationKeys(app: $app, release: $release) {\n    app\n    release\n    key\n    kinds\n    actions\n    count\n    __typename\n  }\n}'
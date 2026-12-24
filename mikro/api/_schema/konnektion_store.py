from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_KonnektionStore

class KonnektionStore(MikroFetchable, _DeferredModel):
    """A konnektion collection stored as a prefix of Parquet files behind the S3 datalayer. Its grid and encoding are read from its own manifest, never declared by a caller."""
    __identifier__: ClassVar[Literal['@mikro/konnektionstore']] = '@mikro/konnektionstore'
    typename: Literal['KonnektionStore'] = Field(alias='__typename', default='KonnektionStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    spec_version: str | None = Field(default=None, alias='specVersion')
    grid: Any | None = Field(default=None)
    encoding: Any | None = Field(default=None)
    axes: tuple[str, ...] | None = Field(default=None)
    counts: Any | None = Field(default=None)
    files: Any | None = Field(default=None)
    attributes: Any | None = Field(default=None)
    "The per-node value columns the manifest declares, each {name, encoding, semantics} -- the vocabulary a network layer's GRAPH picker entries are validated against, `radius` joining off `encoding.radii`. Null on a store filled before attributes existed, which reads the same as declaring none"
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_KonnektionStore
        name = 'KonnektionStore'
        type = 'KonnektionStore'
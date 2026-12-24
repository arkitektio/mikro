from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Any, ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_FabriksStore

class FabriksStore(MikroFetchable, _DeferredModel):
    """A fabriks collection stored as a prefix of Parquet files behind the S3 datalayer. Its grid and encoding are read from its own manifest, never declared by a caller."""
    __identifier__: ClassVar[Literal['@mikro/fabriksstore']] = '@mikro/fabriksstore'
    typename: Literal['FabriksStore'] = Field(alias='__typename', default='FabriksStore', exclude=True)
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
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_FabriksStore
        name = 'FabriksStore'
        type = 'FabriksStore'
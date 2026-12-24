from mikro.traits import HasDownloadAccessor, MikroFetchable
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .documents import _fragment_BigFileStore

class BigFileStore(HasDownloadAccessor, MikroFetchable, BaseModel):
    """A BigFileStore represents a large object stored behind the S3 datalayer."""
    __identifier__: ClassVar[Literal['@mikro/bigfilestore']] = '@mikro/bigfilestore'
    typename: Literal['BigFileStore'] = Field(alias='__typename', default='BigFileStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_BigFileStore
        name = 'BigFileStore'
        type = 'BigFileStore'
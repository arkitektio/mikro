from mikro.traits import HasMediaDownloadAccessor, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_MediaStore

class MediaStore(HasMediaDownloadAccessor, MikroFetchable, _DeferredModel):
    """No documentation"""
    __identifier__: ClassVar[Literal['@mikro/mediastore']] = '@mikro/mediastore'
    typename: Literal['MediaStore'] = Field(alias='__typename', default='MediaStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_MediaStore
        name = 'MediaStore'
        type = 'MediaStore'
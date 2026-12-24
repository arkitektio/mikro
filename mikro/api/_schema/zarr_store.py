from mikro.traits import HasZarrStoreAccessor, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_ZarrStore

class ZarrStore(HasZarrStoreAccessor, MikroFetchable, _DeferredModel):
    """No documentation"""
    __identifier__: ClassVar[Literal['@mikro/zarrstore']] = '@mikro/zarrstore'
    typename: Literal['ZarrStore'] = Field(alias='__typename', default='ZarrStore', exclude=True)
    id: ID
    key: str
    bucket: str
    path: str
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ZarrStore
        name = 'ZarrStore'
        type = 'ZarrStore'
from mikro.traits import HasZarrStoreAccessor, MikroFetchable
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .documents import _fragment_ZarrStore

class ZarrStore(HasZarrStoreAccessor, MikroFetchable, BaseModel):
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
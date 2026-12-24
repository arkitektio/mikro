from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_Part

class PartStandsFor(_DeferredModel):
    typename: Literal['Part'] = Field(alias='__typename', default='Part', exclude=True)
    id: ID
    key: str
    'Its identity, namespaced by who issued the identifier'
    model_config = ConfigDict(frozen=True)

class Part(MikroFetchable, _DeferredModel):
    """What one piece of hardware is -- a lens type, one detector, a laser, a microscope stand -- by the key the app that saw it gave it. The same `app`, `scope` and `key` in any instrument is the same part. It holds what is true wherever it is used; where it sat and how it was set is a light path's. Parts found to be one are merged, keys and instruments untouched"""
    typename: Literal['Part'] = Field(alias='__typename', default='Part', exclude=True)
    id: ID
    key: str
    'Its identity, namespaced by who issued the identifier'
    kind: str
    'The element kind it is, e.g. OBJECTIVE; BODY or SCHEMATIC for a whole microscope'
    label: str
    'The label of the element it was first seen as'
    manufacturer: str | None = Field(default=None)
    'As first seen'
    model: str | None = Field(default=None)
    'As first seen'
    serial_number: str | None = Field(default=None, alias='serialNumber')
    'As first seen'
    created_at: datetime = Field(alias='createdAt')
    'When it was first seen'
    stands_for: PartStandsFor = Field(alias='standsFor')
    'The part it stands for: the one it was merged into, else itself'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_Part
        name = 'Part'
        type = 'Part'
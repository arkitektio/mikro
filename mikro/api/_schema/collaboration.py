from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_Collaboration

class Collaboration(MikroFetchable, _DeferredModel):
    """What a guest granted it sees of the organization: the objects put in it, and what is part of them."""
    typename: Literal['Collaboration'] = Field(alias='__typename', default='Collaboration', exclude=True)
    id: ID
    key: ID
    "The collaboration's key across the hub: what lok grants, and what names it in every service"
    name: str
    description: str | None = Field(default=None)
    created_at: datetime = Field(alias='createdAt')
    item_count: int = Field(alias='itemCount')
    'How many objects are in the collaboration: all of them, or (`brought`) only those put in by hand (false) or only those that came along with one (true)'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_Collaboration
        name = 'Collaboration'
        type = 'Collaboration'
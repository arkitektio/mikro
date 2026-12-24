from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_RootNode
from .enums import LineageNodeKind

class RootNode(MikroFetchable, _DeferredModel):
    """A piece of parentless data: nothing it was made from is recorded, so it is where a lineage starts"""
    typename: Literal['RootNode'] = Field(alias='__typename', default='RootNode', exclude=True)
    key: ID
    '`<kind>:<id>`, the same key `lineage` gives it'
    kind: LineageNodeKind
    'What it is'
    id: ID
    'Its ID, as its own query takes it'
    name: str
    "Its name; a mesh or network collection without one is named by its store's key"
    created_at: datetime | None = Field(default=None, alias='createdAt')
    'When it was created'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_RootNode
        name = 'RootNode'
        type = 'RootNode'
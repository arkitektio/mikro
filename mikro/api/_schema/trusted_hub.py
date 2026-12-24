from datetime import datetime
from mikro.traits import MikroFetchable
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import Any, Literal
from .documents import _fragment_TrustedHub

class TrustedHub(MikroFetchable, BaseModel):
    """A hub whose instances this organization believes, with the keys an admin pinned for it"""
    typename: Literal['TrustedHub'] = Field(alias='__typename', default='TrustedHub', exclude=True)
    id: ID
    hub: str
    "The hub's id, as its exports name it"
    name: str
    'What the organization calls it'
    keys: Any
    'Its keys, as a JWKS'
    created_at: datetime = Field(alias='createdAt')
    'When it was pinned'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_TrustedHub
        name = 'TrustedHub'
        type = 'TrustedHub'
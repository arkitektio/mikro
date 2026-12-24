from datetime import datetime
from kursiv import Descendants
from mikro.traits import MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .base import _DeferredModel
from .documents import _fragment_Comment

class Comment(MikroFetchable, _DeferredModel):
    """A remark on an object; a thread is the comments on one object, replies under what they answer."""
    typename: Literal['Comment'] = Field(alias='__typename', default='Comment', exclude=True)
    id: ID
    identifier: str | None = Field(default=None)
    'The structure of the object it is on: @mikro/entity'
    object: ID
    'The id of the object it is on'
    descendants: Descendants
    'The body: paragraphs and quotes of text, links and mentions'
    text: str
    'The body as plain text'
    author: str | None = Field(default=None)
    'The subject of who wrote it'
    mentions: tuple[str, ...]
    'The subjects of whom it mentions'
    parent: ID | None = Field(default=None)
    'The comment it answers'
    created_at: datetime = Field(alias='createdAt')
    edited_at: datetime | None = Field(default=None, alias='editedAt')
    resolved_at: datetime | None = Field(default=None, alias='resolvedAt')
    'When it was resolved; null while it is open'
    resolved_by: str | None = Field(default=None, alias='resolvedBy')
    'The subject of who resolved it'
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_Comment
        name = 'Comment'
        type = 'Comment'
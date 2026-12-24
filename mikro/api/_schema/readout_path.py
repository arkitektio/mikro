from mikro.traits import MikroFetchable
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import Literal
from .documents import _fragment_ReadoutPath
from .enums import LineageNodeKind, ReadoutPick

class ReadoutPathSteps(BaseModel):
    """One step of a readout's row path: what a node further down must be (the lineage page's steps)"""
    typename: Literal['ReadoutPathStep'] = Field(alias='__typename', default='ReadoutPathStep', exclude=True)
    app: str | None = Field(default=None)
    action: str | None = Field(default=None)
    "An action's hash"
    kinds: tuple[LineageNodeKind, ...] | None = Field(default=None)
    direct: bool
    'The very next hop only'
    model_config = ConfigDict(frozen=True)

class ReadoutPath(MikroFetchable, BaseModel):
    """A readout's rows as a path: from the data measuring each member's feature, down its lineage, to the table its TABLE columns read"""
    typename: Literal['ReadoutPath'] = Field(alias='__typename', default='ReadoutPath', exclude=True)
    feature: str
    protocol: ID | None = Field(default=None)
    steps: tuple[ReadoutPathSteps, ...]
    pick: ReadoutPick
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_ReadoutPath
        name = 'ReadoutPath'
        type = 'ReadoutPath'
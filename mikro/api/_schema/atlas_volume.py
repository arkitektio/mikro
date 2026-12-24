from mikro.traits import DatasetTrait, MikroFetchable
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .documents import _fragment_AtlasVolume
from .enums import VolumeRole

class AtlasVolumeDataset(DatasetTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AtlasVolume(MikroFetchable, BaseModel):
    """A dataset of an atlas: a template, or an annotation volume keying its structure table"""
    typename: Literal['AtlasVolume'] = Field(alias='__typename', default='AtlasVolume', exclude=True)
    id: ID
    role: VolumeRole
    resolution: float | None = Field(default=None)
    dataset: AtlasVolumeDataset
    model_config = ConfigDict(frozen=True)

    class Meta:
        document = _fragment_AtlasVolume
        name = 'AtlasVolume'
        type = 'AtlasVolume'
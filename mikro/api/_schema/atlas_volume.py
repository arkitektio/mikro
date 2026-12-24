from mikro.traits import DatasetTrait, MikroFetchable
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel
from .documents import _fragment_AtlasVolume
from .enums import VolumeRole

class AtlasVolumeDataset(DatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AtlasVolume(MikroFetchable, _DeferredModel):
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
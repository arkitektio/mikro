from mikro.traits import DatasetTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel

class AtlasClaimedDatasetsQueryAtlasClaimedDatasets(DatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    name: str
    model_config = ConfigDict(frozen=True)

class AtlasClaimedDatasetsQueryAtlas(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/atlas']] = '@mikro/atlas'
    typename: Literal['Atlas'] = Field(alias='__typename', default='Atlas', exclude=True)
    id: ID
    claimed_datasets: tuple[AtlasClaimedDatasetsQueryAtlasClaimedDatasets, ...] = Field(alias='claimedDatasets')
    'Datasets claimed within any of these structure indices. For one structure or below, pass its subtree'
    model_config = ConfigDict(frozen=True)

class AtlasClaimedDatasetsQuery(_DeferredModel):
    """ Datasets claimed within any of these indices: pass a subtree for "or below"."""
    atlas: AtlasClaimedDatasetsQueryAtlas
    'Get an atlas by ID'

    class Arguments(_DeferredModel):
        id: ID
        indices: list[int]

    class Meta:
        document = 'query AtlasClaimedDatasets($id: ID!, $indices: [Int!]!) {\n  atlas(id: $id) {\n    id\n    claimedDatasets(indices: $indices) {\n      id\n      name\n      __typename\n    }\n    __typename\n  }\n}'
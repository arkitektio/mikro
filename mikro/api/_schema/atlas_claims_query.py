from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel

class AtlasClaimsQueryAtlas(_DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/atlas']] = '@mikro/atlas'
    typename: Literal['Atlas'] = Field(alias='__typename', default='Atlas', exclude=True)
    id: ID
    claims: tuple[int, ...]
    'The structure indices a dataset is claimed within'
    model_config = ConfigDict(frozen=True)

class AtlasClaimsQuery(_DeferredModel):
    """ The structure indices a dataset is claimed within."""
    atlas: AtlasClaimsQueryAtlas
    'Get an atlas by ID'

    class Arguments(_DeferredModel):
        id: ID
        dataset: ID

    class Meta:
        document = 'query AtlasClaims($id: ID!, $dataset: ID!) {\n  atlas(id: $id) {\n    id\n    claims(dataset: $dataset)\n    __typename\n  }\n}'
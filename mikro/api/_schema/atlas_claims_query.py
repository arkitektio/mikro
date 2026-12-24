from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal

class AtlasClaimsQueryAtlas(BaseModel):
    __identifier__: ClassVar[Literal['@mikro/atlas']] = '@mikro/atlas'
    typename: Literal['Atlas'] = Field(alias='__typename', default='Atlas', exclude=True)
    id: ID
    claims: tuple[int, ...]
    'The structure indices a dataset is claimed within'
    model_config = ConfigDict(frozen=True)

class AtlasClaimsQuery(BaseModel):
    """ The structure indices a dataset is claimed within."""
    atlas: AtlasClaimsQueryAtlas
    'Get an atlas by ID'

    class Arguments(BaseModel):
        id: ID
        dataset: ID

    class Meta:
        document = 'query AtlasClaims($id: ID!, $dataset: ID!) {\n  atlas(id: $id) {\n    id\n    claims(dataset: $dataset)\n    __typename\n  }\n}'
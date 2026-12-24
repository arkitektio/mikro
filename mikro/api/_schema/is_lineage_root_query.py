from mikro.traits import DatasetTrait
from pydantic import ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal
from .base import _DeferredModel

class IsLineageRootQueryArrayDataset(DatasetTrait, _DeferredModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    id: ID
    is_lineage_root: bool = Field(alias='isLineageRoot')
    'Whether its lineage starts here: no derivation edge from another container above it. A file it was converted out of does not count -- the file is the bytes the lineage came in as, and its series are the roots. Where `derivedLineage` asks from'
    model_config = ConfigDict(frozen=True)

class IsLineageRootQuery(_DeferredModel):
    """ Whether an array dataset is where a lineage starts."""
    array_dataset: IsLineageRootQueryArrayDataset = Field(alias='arrayDataset')
    'Get a single array dataset by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = 'query IsLineageRoot($id: ID!) {\n  arrayDataset(id: $id) {\n    id\n    isLineageRoot\n    __typename\n  }\n}'
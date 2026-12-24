from mikro.traits import SparseDatasetTrait
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import ClassVar, Literal

class SearchSparseDatasetsQueryOptions(SparseDatasetTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/sparsedataset']] = '@mikro/sparsedataset'
    typename: Literal['SparseDataset'] = Field(alias='__typename', default='SparseDataset', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchSparseDatasetsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchSparseDatasetsQueryOptions, ...]
    'List sparse datasets (matrices over two enumerated axes, stored as anndata-spelled zarr groups)'

    class Arguments(BaseModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)

    class Meta:
        document = 'query SearchSparseDatasets($search: String, $values: [ID!]) {\n  options: sparseDatasets(\n    filters: { search: $search, ids: $values }\n    pagination: { limit: 10 }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
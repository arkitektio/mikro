from mikro.traits import DatasetTrait
from pydantic import BaseModel, ConfigDict, Field
from rath.scalars import ID
from typing import Annotated, ClassVar, Literal
from .base import GraphQLDefault
from .fits_constraint_input import FitsConstraintInput

class SearchArrayDatasetsQueryOptions(DatasetTrait, BaseModel):
    __identifier__: ClassVar[Literal['@mikro/arraydataset']] = '@mikro/arraydataset'
    typename: Literal['ArrayDataset'] = Field(alias='__typename', default='ArrayDataset', exclude=True)
    value: ID
    label: str
    model_config = ConfigDict(frozen=True)

class SearchArrayDatasetsQuery(BaseModel):
    """No documentation found for this operation."""
    options: tuple[SearchArrayDatasetsQueryOptions, ...]
    'List array datasets (N-dimensional arrays with named dimensions and anchored metadata)'

    class Arguments(BaseModel):
        search: str | None = Field(default=None)
        values: list[ID] | None = Field(default=None)
        fits: list[FitsConstraintInput] | None = Field(default=None)
        limit: int | None = Field(default=None)
        offset: Annotated[int | None, GraphQLDefault('0')] = Field(default=None)

    class Meta:
        document = 'query SearchArrayDatasets($search: String, $values: [ID!], $fits: [FitsConstraintInput!], $limit: Int, $offset: Int = 0) {\n  options: arrayDatasets(\n    filters: { search: $search, ids: $values, fits: $fits }\n    pagination: { limit: $limit, offset: $offset }\n  ) {\n    value: id\n    label: name\n    __typename\n  }\n}'
from collections.abc import Iterable
from pydantic import BaseModel, ConfigDict, Field
from .base import _signature_only
from .documents import _fragment_ScalarDataset
from .scalar_dataset import ScalarDataset
from .scalar_input import ScalarInput

class CreateScalarDatasetsInput(BaseModel):
    """Many scalars in one transaction, at most 1000"""
    scalars: tuple['ScalarInput', ...]

    @_signature_only
    def __init__(self, *, scalars: 'Iterable[ScalarInput]') -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class CreateScalarDatasetsMutation(BaseModel):
    """No documentation found for this operation."""
    create_scalar_datasets: tuple[ScalarDataset, ...] = Field(alias='createScalarDatasets')
    'Record many scalars in one transaction'

    class Arguments(BaseModel):
        input: CreateScalarDatasetsInput

    class Meta:
        document = '\n\n'.join((_fragment_ScalarDataset, 'mutation CreateScalarDatasets($input: CreateScalarDatasetsInput!) {\n  createScalarDatasets(input: $input) {\n    ...ScalarDataset\n    __typename\n  }\n}'))
CreateScalarDatasetsInput.model_rebuild()
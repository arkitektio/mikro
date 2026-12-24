from pydantic import ConfigDict, Field
from rath.scalars import ID, IDCoercible
from .base import _DeferredModel, _signature_only
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_SparseArray, _fragment_SparseAxisReference, _fragment_SparseDataset, _fragment_SparseStore
from .sparse_dataset import SparseDataset

class UpdateSparseDatasetInput(_DeferredModel):
    """Input for renaming or redescribing a sparse dataset"""
    id: ID
    name: str | None = None
    description: str | None = None

    @_signature_only
    def __init__(self, *, id: 'IDCoercible', name: 'str | None'=None, description: 'str | None'=None) -> None:
        ...
    model_config = ConfigDict(frozen=True, extra='forbid')

class UpdateSparseDatasetMutation(_DeferredModel):
    """No documentation found for this operation."""
    update_sparse_dataset: SparseDataset = Field(alias='updateSparseDataset')
    'Rename a sparse dataset or redescribe it -- the whole of what is editable. Its stores, axes and coordinate system are fixed at creation; a recomputation is a new dataset'

    class Arguments(_DeferredModel):
        input: UpdateSparseDatasetInput

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_SparseStore, _fragment_CoordinateSystem, _fragment_SparseArray, _fragment_SparseAxisReference, _fragment_SparseDataset, 'mutation UpdateSparseDataset($input: UpdateSparseDatasetInput!) {\n  updateSparseDataset(input: $input) {\n    ...SparseDataset\n    __typename\n  }\n}'))
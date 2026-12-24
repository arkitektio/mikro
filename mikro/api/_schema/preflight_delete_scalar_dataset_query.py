from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel
from .delete_preflight import DeletePreflight
from .documents import _fragment_DeletePreflight

class PreflightDeleteScalarDatasetQuery(_DeferredModel):
    """No documentation found for this operation."""
    preflight_delete_scalar_dataset: DeletePreflight = Field(alias='preflightDeleteScalarDataset')
    'What deleting this scalar would cost, without deleting it: what was made from it, what stops the delete, and what else goes with it'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_DeletePreflight, 'query PreflightDeleteScalarDataset($id: ID!) {\n  preflightDeleteScalarDataset(id: $id) {\n    ...DeletePreflight\n    __typename\n  }\n}'))
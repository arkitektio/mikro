from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel
from .delete_preflight import DeletePreflight
from .documents import _fragment_DeletePreflight

class PreflightDeleteAnnotationCollectionQuery(_DeferredModel):
    """No documentation found for this operation."""
    preflight_delete_annotation_collection: DeletePreflight = Field(alias='preflightDeleteAnnotationCollection')
    'What deleting this annotation collection (its shapes, and whatever was made from them elsewhere, count) would cost, without deleting it: everything made from it (a plain delete is refused over it; `cascade: true` takes it along), what stops the delete, and what else goes with it'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_DeletePreflight, 'query PreflightDeleteAnnotationCollection($id: ID!) {\n  preflightDeleteAnnotationCollection(id: $id) {\n    ...DeletePreflight\n    __typename\n  }\n}'))
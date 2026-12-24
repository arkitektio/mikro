from pydantic import BaseModel, Field
from rath.scalars import ID
from .delete_preflight import DeletePreflight
from .documents import _fragment_DeletePreflight

class PreflightDeleteMeshCollectionQuery(BaseModel):
    """No documentation found for this operation."""
    preflight_delete_mesh_collection: DeletePreflight = Field(alias='preflightDeleteMeshCollection')
    'What deleting this mesh collection would cost, without deleting it: everything made from it (a plain delete is refused over it; `cascade: true` takes it along), what stops the delete, and what else goes with it'

    class Arguments(BaseModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_DeletePreflight, 'query PreflightDeleteMeshCollection($id: ID!) {\n  preflightDeleteMeshCollection(id: $id) {\n    ...DeletePreflight\n    __typename\n  }\n}'))
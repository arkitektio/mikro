from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_FabriksStore, _fragment_MeshCollection, _fragment_Transformation, _fragment_TransformationPart
from .mesh_collection import MeshCollection

class GetMeshCollectionQuery(_DeferredModel):
    """No documentation found for this operation."""
    mesh_collection: MeshCollection = Field(alias='meshCollection')
    'Get a single mesh collection by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_FabriksStore, _fragment_Transformation, _fragment_MeshCollection, 'query GetMeshCollection($id: ID!) {\n  meshCollection(id: $id) {\n    ...MeshCollection\n    __typename\n  }\n}'))
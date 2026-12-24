from pydantic import Field
from rath.scalars import ID
from .base import _DeferredModel
from .documents import _fragment_Axis, _fragment_CoordinateSystem, _fragment_KonnektionStore, _fragment_NetworkCollection, _fragment_Transformation, _fragment_TransformationPart
from .network_collection import NetworkCollection

class GetNetworkCollectionQuery(_DeferredModel):
    """No documentation found for this operation."""
    network_collection: NetworkCollection = Field(alias='networkCollection')
    'Get a single network collection by ID'

    class Arguments(_DeferredModel):
        id: ID

    class Meta:
        document = '\n\n'.join((_fragment_Axis, _fragment_TransformationPart, _fragment_CoordinateSystem, _fragment_KonnektionStore, _fragment_Transformation, _fragment_NetworkCollection, 'query GetNetworkCollection($id: ID!) {\n  networkCollection(id: $id) {\n    ...NetworkCollection\n    __typename\n  }\n}'))